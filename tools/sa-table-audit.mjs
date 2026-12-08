// tools/sa-table-audit.mjs – looks for edge / corner / scroll faults on every table of the Super Admin and Property Administration pages.
// usage: node tools/fast-serve.mjs 5533   then   node tools/sa-table-audit.mjs http://127.0.0.1:5533 1440x900,1024x800,780x900,390x844 [out.json] [pathPrefix] [shotDir]
//   vscroll   a table or its wrapper has a vertical scrollbar of its own (phantom 1-4 px overflow or a real inner scroll)
//   nested    two scroll boxes inside each other that both scroll sideways
//   clipped   the table is wider than a box that hides the overflow instead of scrolling it
//   gap       empty band between the last row and the bottom of its card (> 14 px)
//   short     the table is narrower than the box around it (blank band at the right edge)
//   corner    the header / last row paints outside the rounded corner of its card
//   hbar      a scrollbar is drawn over the last row (horizontal scrollbar takes room from the table)
// shotDir: when given, saves one PNG per page+width of every table card (for eyeballing).
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const [base, sizes = '1440x900,780x900,390x844', outFile = 'sa-table-audit.json', prefix = '', shotDir = ''] = process.argv.slice(2);
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
function pages(dir, rel) {
  const out = [];
  for (const e of fs.readdirSync(path.join(ROOT, dir), { withFileTypes: true })) {
    const r = rel + '/' + e.name;
    if (e.isDirectory()) out.push(...pages(dir + '/' + e.name, r));
    else if (e.name.endsWith('.html')) out.push(r.endsWith('/index.html') ? r.slice(0, -10) + '/' : r);
  }
  return out;
}
let paths = [...pages('super-admin', '/super-admin'), ...pages('property-administration', '/property-administration')].filter(p => !prefix || p.startsWith(prefix));
// one sample per family of pages that share a template (u-*.html, p-*.html, q-*.html, t-*.html …)
const seenFam = new Set();
paths = paths.filter(p => { const m = p.match(/^(.*\/)([^/]+)\.html$/); if (!m || /^(index)$/.test(m[2])) return true; const fam = m[1] + m[2].replace(/[0-9a-f-]+$/i, '').replace(/^(.).*$/, '$1'); if (seenFam.has(fam)) return false; seenFam.add(fam); return true; });

const PORT = 9600 + Math.floor(Math.random() * 90);
const profile = (process.env.TEMP || '/tmp') + '/aviv-sa-audit-' + PORT;
const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', ['--headless=new', '--disable-gpu', `--remote-debugging-port=${PORT}`, '--user-data-dir=' + profile, '--no-first-run', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let ver;
for (let i = 0; i < 50; i++) { try { ver = await (await fetch(`http://127.0.0.1:${PORT}/json/version`)).json(); break; } catch { await sleep(200); } }
const ws = new WebSocket(ver.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r));
let id = 0; const pending = new Map();
ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } });
const send = (method, params = {}, sessionId) => new Promise(res => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({ id: i, method, params, sessionId })); });

const MEASURE = String.raw`(() => {
  const res = [];
  const cls = el => el.tagName.toLowerCase() + '.' + (el.getAttribute('class') || '').trim().split(/\s+/).filter(Boolean).slice(0, 2).join('.');
  const vis = el => { const r = el.getBoundingClientRect(); const cs = getComputedStyle(el); return r.width > 20 && r.height > 20 && cs.visibility !== 'hidden' && !el.closest('[hidden]'); };
  for (const t of document.querySelectorAll('table')) {
    if (!vis(t) || t.closest('.sr-only')) continue;
    const tr = t.getBoundingClientRect();
    const chain = [];
    for (let p = t; p && p !== document.body; p = p.parentElement) chain.push(p);
    const scrollers = chain.filter(p => { const c = getComputedStyle(p); return /auto|scroll/.test(c.overflowX) || /auto|scroll/.test(c.overflowY); });
    const add = (check, detail, el) => res.push({ check, table: (t.dataset.code || t.getAttribute('aria-label') || t.querySelector('caption')?.textContent || cls(t)).slice(0, 40), at: cls(el || t), detail });
    // vertical scrollbars
    for (const s of scrollers) {
      const c = getComputedStyle(s);
      if (/auto|scroll/.test(c.overflowY)) {
        const d = s.scrollHeight - s.clientHeight;
        const bar = s.offsetWidth - s.clientWidth - parseFloat(c.borderLeftWidth) - parseFloat(c.borderRightWidth);
        if (d > 0 && bar > 4 && c.maxHeight === 'none') add('vscroll', 'overflow-y by ' + d + 'px with a ' + Math.round(bar) + 'px scrollbar, no max-height', s);
        else if (d > 0 && bar > 4) add('vscroll-max', 'inner scroll (max-height ' + c.maxHeight + ')', s);
      }
    }
    // nested horizontal scrollers
    const hs = scrollers.filter(p => /auto|scroll/.test(getComputedStyle(p).overflowX));
    if (hs.length > 1 && hs.filter(p => p.scrollWidth > p.clientWidth + 1).length >= 1) add('nested', hs.map(cls).join(' > '), hs[0]);
    // clipped
    const needW = Math.max(t.scrollWidth, tr.width);
    for (const p of chain.slice(1)) {
      const c = getComputedStyle(p);
      if (/auto|scroll/.test(c.overflowX)) break;
      if (/hidden|clip/.test(c.overflowX) && needW > p.clientWidth + 2) { add('clipped', 'table ' + Math.round(needW) + ' wide in ' + cls(p) + ' ' + p.clientWidth, p); break; }
    }
    // outer box = card around the table
    const box = chain.slice(1).find(p => { const c = getComputedStyle(p); return parseFloat(c.borderTopLeftRadius) >= 8 && (parseFloat(c.borderTopWidth) > 0 || c.boxShadow !== 'none' || c.backgroundColor !== 'rgba(0, 0, 0, 0)'); });
    const wrap = t.closest('.s-scroll') || t.parentElement;
    const wr = wrap.getBoundingClientRect();
    if (tr.right < wr.right - 3 && !t.matches('[data-mc]') ) add('short', 'table ends ' + Math.round(wr.right - tr.right) + 'px before its box', wrap);
    // sideways scroll (reported so that laptop widths can be tuned until the table fits)
    if (!t.matches('[data-mc]') || innerWidth > 760) { const sx = wrap.scrollWidth - wrap.clientWidth; if (sx > 1) add('hscroll', 'scrolls sideways by ' + sx + 'px (box ' + wrap.clientWidth + ')', wrap); }
    // last row gap to the card
    const rows = [...t.querySelectorAll('tbody > tr')].filter(r => r.getBoundingClientRect().height > 0);
    if (rows.length && box && !box.querySelector('.sa-pager, [class*="pager"], .pg-bar')) {
      const lr = rows[rows.length - 1].getBoundingClientRect(), br = box.getBoundingClientRect();
      const bp = parseFloat(getComputedStyle(box).paddingBottom) + parseFloat(getComputedStyle(box).borderBottomWidth);
      const gapBelow = br.bottom - lr.bottom - bp;
      if (gapBelow > 14) add('gap', Math.round(gapBelow) + 'px blank below the last row in ' + cls(box), box);
    }
    // corner: the first header cell / last row cell must not paint square corners outside a rounded card that does not clip
    if (box) {
      const bc = getComputedStyle(box), rad = parseFloat(bc.borderBottomLeftRadius), clips = /hidden|clip/.test(bc.overflow) || /hidden|clip/.test(bc.overflowX);
      const br = box.getBoundingClientRect();
      const lastCell = rows.length ? rows[rows.length - 1].querySelector('td,th') : null;
      if (lastCell && !clips) {
        const lc = lastCell.getBoundingClientRect(), bg = getComputedStyle(lastCell).backgroundColor;
        const lcR = parseFloat(getComputedStyle(lastCell).borderBottomLeftRadius);
        const wrapR = parseFloat(getComputedStyle(wrap).borderBottomLeftRadius);
        const filled = bg && !/rgba\(\d+, \d+, \d+, 0\)|transparent/.test(bg) && bg !== 'rgb(255, 255, 255)';
        if (filled && lc.left <= br.left + rad && lc.bottom >= br.bottom - rad - 2 && lcR < rad - 1 && wrapR < rad - 1) add('corner', 'last row bg ' + bg + ' square in a ' + rad + 'px card corner', lastCell);
      }
      const th = t.querySelector('thead th');
      if (th && !clips) {
        const thr = th.getBoundingClientRect(), bg = getComputedStyle(th).backgroundColor, thR = parseFloat(getComputedStyle(th).borderTopLeftRadius);
        const topRad = parseFloat(bc.borderTopLeftRadius), filled = bg && !/rgba\(\d+, \d+, \d+, 0\)|transparent/.test(bg);
        if (filled && thr.left <= br.left + topRad && thr.top <= br.top + topRad + 14 && thR < topRad - 1 && parseFloat(getComputedStyle(wrap).borderTopLeftRadius) < topRad - 1 && wr.top - br.top < 3) add('corner', 'header bg square in a ' + topRad + 'px card corner', th);
      }
    }
  }
  return res;
})()`;

const results = [];
const { result: { sessionId: _ } = {} } = {};
const { targetId } = (await send('Target.createTarget', { url: 'about:blank' })).result;
const sessionId = (await send('Target.attachToTarget', { targetId, flatten: true })).result.sessionId;
await send('Page.enable', {}, sessionId); await send('Runtime.enable', {}, sessionId);
const ev = async (expr) => { const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true }, sessionId); return r.result?.result?.value; };
if (shotDir) fs.mkdirSync(shotDir, { recursive: true });

for (const size of sizes.split(',')) {
  const [W, H] = size.split('x').map(Number);
  await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: W < 700 }, sessionId);
  let n = 0;
  for (const p of paths) {
    await send('Page.navigate', { url: base + p }, sessionId);
    await sleep(450);
    for (let i = 0; i < 20 && (await ev('document.readyState')) !== 'complete'; i++) await sleep(100);
    const nTabs = await ev(`document.querySelectorAll('.sa-tabs > input[type=radio], .stabs > input[type=radio]').length`) || 0;
    const states = nTabs ? [...Array(nTabs).keys()] : [-1];
    for (const s of states) {
      if (s >= 0) await ev(`(() => { const r = document.querySelectorAll('.sa-tabs > input[type=radio], .stabs > input[type=radio]')[${s}]; r.checked = true; r.dispatchEvent(new Event('change', {bubbles:true})); })()`);
      const found = await ev(MEASURE) || [];
      for (const f of found) results.push({ page: p, size, tab: s, ...f });
      if (shotDir) {
        const rect = await ev(`(() => { const t = [...document.querySelectorAll('table')].find(t => t.getBoundingClientRect().width > 20 && !t.closest('.sr-only')); if (!t) return null; const b = t.closest('.sa-card, .card, .pgw') || t; b.scrollIntoView({block:'start'}); const r = b.getBoundingClientRect(); return {x: Math.max(0, r.left - 8), y: Math.max(0, r.top - 8), w: Math.min(innerWidth, r.width + 16), h: Math.min(innerHeight - Math.max(0, r.top - 8), r.height + 16)}; })()`);
        if (rect && rect.h > 10) {
          const shot = await send('Page.captureScreenshot', { format: 'png', clip: { x: rect.x, y: rect.y, width: rect.w, height: rect.h, scale: 1 } }, sessionId);
          fs.writeFileSync(path.join(shotDir, (p.replace(/[\/.]+/g, '_') + '_' + size + '_t' + s + '.png').replace(/^_/, '')), Buffer.from(shot.result.data, 'base64'));
        }
      }
    }
    n++;
  }
  console.log(size, 'pages', n);
}
// group
const groups = new Map();
for (const r of results) {
  const k = r.check + ' | ' + r.at;
  if (!groups.has(k)) groups.set(k, { check: r.check, at: r.at, count: 0, samples: [] });
  const g = groups.get(k); g.count++;
  if (g.samples.length < 4) g.samples.push(r.page + ' @' + r.size + ' tab' + r.tab + ' [' + r.table + '] ' + r.detail);
}
const out = [...groups.values()].sort((a, b) => b.count - a.count);
fs.writeFileSync(outFile, JSON.stringify({ total: results.length, groups: out, all: results }, null, 1));
for (const g of out) console.log(String(g.count).padStart(4), g.check.padEnd(11), g.at, '\n       ', g.samples.join('\n        '));
console.log('total', results.length);
chrome.kill();
process.exit(0);
