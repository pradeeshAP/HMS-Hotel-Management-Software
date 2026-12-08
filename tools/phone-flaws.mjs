// tools/phone-flaws.mjs – finds layout flaws on phones (headless Chrome, Node 22+, no packages).
// Per page (and per pop-up / off-canvas opened through its #id, and with every <details> opened) it lists:
//   labelwrap card label wider than its cell; btnoverflow button text running out of the button
//   wordsplit one word broken over two lines in the middle
//   narrow    text squeezed into a column of fewer than 8 letters per line
//   stacked   text broken into one or two letters per line (a box far too narrow for its words)
//   clipped   text cut off inside a box (overflow hidden) – buttons, chips, labels, headings
//   offscreen a visible box that runs past the right / left edge of the screen
//   tiny      a text field / select narrower than 96 px
//   overlap   two buttons / links / fields that sit on top of each other
//   gap       a heading / card row that leaves a tall empty block (> 140 px with nothing in it)
// usage: serve the project (python -m http.server 5501), then
//   node tools/phone-flaws.mjs http://127.0.0.1:5501 390x844 8 [prefix] > docs/checks/phone-flaws.json
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const [base, sizeArg = '390x844', conc = '8', prefix = ''] = process.argv.slice(2);
const [W, H] = sizeArg.split('x').map(Number);
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SKIP = new Set(['docs', 'PMS_Claude_Code_Build_Prompts', 'tools', 'dev-tools', 'node_modules', '.git', 'assets', 'css', 'js']);

function pages(dir, rel = '') {
  const out = [];
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    if (!rel && SKIP.has(e.name)) continue;
    const r = rel + '/' + e.name;
    if (e.isDirectory()) out.push(...pages(path.join(dir, e.name), r));
    else if (e.name.endsWith('.html')) out.push(r.endsWith('/index.html') ? r.slice(0, -10) : r);
  }
  return out;
}
const paths = pages(ROOT).filter(p => p.startsWith(prefix) && p !== '/' && !p.startsWith('/common/cm-01') && !p.startsWith('/common/cm-02') && !p.startsWith('/setup/rss-01'));

const PORT = 9335 + Math.floor(Math.random() * 50);
const profile = (process.env.TEMP || '/tmp') + '/aviv-phone-flaws-profile' + PORT;
const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', [
  '--headless=new', '--disable-gpu', `--remote-debugging-port=${PORT}`, '--user-data-dir=' + profile, '--no-first-run', 'about:blank'
], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let ver;
for (let i = 0; i < 50; i++) {
  try { ver = await (await fetch(`http://127.0.0.1:${PORT}/json/version`)).json(); break; } catch { await sleep(200); }
}
const ws = new WebSocket(ver.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r));
let id = 0; const pending = new Map(); const listeners = [];
ws.addEventListener('message', e => {
  const m = JSON.parse(e.data);
  if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); }
  else listeners.forEach(l => l(m));
});
const send = (method, params = {}, sessionId) => new Promise(res => {
  const i = ++id; pending.set(i, res);
  ws.send(JSON.stringify({ id: i, method, params, sessionId }));
});

// runs inside the page; returns a list of flaws for what is on screen right now
const MEASURE = `(() => {
  const vw = document.documentElement.clientWidth;
  const out = [];
  const seen = new Set();
  const name = el => {
    let s = el.tagName.toLowerCase();
    const c = typeof el.className === 'string' ? el.className.trim().split(/\\s+/).filter(x => x && !/^(is-|js-)/.test(x)).slice(0, 2) : [];
    if (c.length) s += '.' + c.join('.');
    const p = el.parentElement;
    if (p && p !== document.body) {
      const pc = typeof p.className === 'string' ? p.className.trim().split(/\\s+/).filter(Boolean)[0] : '';
      s = (pc ? '.' + pc : p.tagName.toLowerCase()) + ' > ' + s;
    }
    return s;
  };
  const add = (k, el, d, t) => {
    const key = k + '|' + name(el);
    if (seen.has(key)) return;
    seen.add(key);
    out.push({ k, s: name(el), t: (t ?? el.textContent ?? '').trim().replace(/\\s+/g, ' ').slice(0, 40), d });
  };
  const vis = el => {
    const r = el.getBoundingClientRect();
    if (r.width < 1 || r.height < 1) return false;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || cs.opacity === '0') return false;
    if (el.closest('.sr-only, [class*="zt-"], .fd-spacer, #zt-root, [data-zt]')) return false;
    for (let p = el.parentElement; p; p = p.parentElement) {
      const c = getComputedStyle(p);
      if (c.display === 'none' || c.visibility === 'hidden') return false;
    }
    return true;
  };
  const inScroller = el => {
    for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) {
      const c = getComputedStyle(p);
      if (/(auto|scroll)/.test(c.overflowX) && p.scrollWidth > p.clientWidth + 2) return true;
    }
    return false;
  };
  const all = document.querySelectorAll('body *');
  // 1 stacked text – walk the text nodes
  const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n; let guard = 0;
  while ((n = tw.nextNode()) && guard++ < 6000) {
    const txt = n.nodeValue.replace(/\\s+/g, ' ').trim();
    if (txt.length < 6) continue;
    const el = n.parentElement;
    if (!el || /^(SCRIPT|STYLE|OPTION|NOSCRIPT|TITLE)$/.test(el.tagName) || !vis(el)) continue;
    const rg = document.createRange(); rg.selectNodeContents(n);
    const rects = [...rg.getClientRects()].filter(r => r.width > 0);
    if (rects.length < 4) continue;
    const tops = new Set(rects.map(r => Math.round(r.top / 4)));
    if (tops.size >= 4 && txt.length / tops.size < 3.2) add('stacked', el, tops.size + ' lines for ' + txt.length + ' chars', txt);
    else if (tops.size >= 4 && txt.length >= 18 && txt.length / tops.size < 8.5) add('narrow', el, tops.size + ' lines for ' + txt.length + ' chars', txt);
    // a single word cut in two lines ("DEPARTME / NT")
    else if (tops.size >= 2 && !/^(CODE|PRE|TEXTAREA)$/.test(el.tagName)) {
      const re = /[A-Za-zÀ-ɏ]{6,}/g; let m; let k = 0;
      while ((m = re.exec(n.nodeValue)) && k++ < 40) {
        const r2 = document.createRange(); r2.setStart(n, m.index); r2.setEnd(n, m.index + m[0].length);
        const t2 = new Set([...r2.getClientRects()].filter(r => r.width > 0).map(r => Math.round(r.top / 4)));
        if (t2.size >= 2) { add('wordsplit', el, m[0], txt); break; }
      }
    }
  }
  for (const el of all) {
    if (!vis(el)) continue;
    const cs = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    const tag = el.tagName;
    // 2 clipped text
    if (/(hidden|clip)/.test(cs.overflowX + cs.overflowY) && el.children.length < 6 && (el.textContent || '').trim().length > 1 && !/^(svg|path|use|IMG|VIDEO|CANVAS)$/i.test(tag)) {
      const ow = el.scrollWidth - el.clientWidth, oh = el.scrollHeight - el.clientHeight;
      if ((ow > 3 || oh > 3) && el.clientWidth > 0 && el.clientHeight > 0 && !el.matches('html,body,.app,.app__content,.app__main,textarea,select')) add('clipped', el, (ow > 3 ? 'w+' + ow : '') + ' ' + (oh > 3 ? 'h+' + oh : ''));
    }
    // 3 off screen
    if ((r.right > vw + 2 || r.left < -2) && cs.position !== 'fixed' && !inScroller(el) && !/^(svg|path|use|g|circle|rect|line|polyline|polygon)$/i.test(tag) && el.closest('svg') === null && r.width < vw * 3) add('offscreen', el, Math.round(r.left) + '..' + Math.round(r.right));
    // 4 tiny field: the text inside is cut (a select / date / text field whose value does not fit)
    if (/^(INPUT|SELECT)$/.test(tag) && !/(checkbox|radio|hidden|range|color|file|submit|button)/.test(el.type) && !el.closest('.hsearch') && cs.position !== 'absolute') {
      const val = tag === 'SELECT' ? (el.options[el.selectedIndex]?.text || '') : (el.value || '');
      if (val) {
        const cv0 = (window.__cv ||= document.createElement('canvas').getContext('2d'));
        cv0.font = cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily;
        const need = cv0.measureText(val).width + parseFloat(cs.paddingLeft) + parseFloat(cs.paddingRight) + (tag === 'SELECT' ? 4 : (el.type === 'date' || el.type === 'datetime-local' || el.type === 'time' ? 30 : 2));
        if (need > r.width + 2) add('tiny', el, Math.round(r.width) + 'px for ' + Math.round(need) + 'px', val);
      }
    }
  }
  // 4b card labels (generated from data-label) wider than their cell, and buttons whose words run out of the button
  const cv = document.createElement('canvas').getContext('2d');
  for (const el of document.querySelectorAll('[data-label]')) {
    if (!vis(el)) continue;
    const r = el.getBoundingClientRect();
    cv.font = '650 10.5px Inter, Arial, sans-serif';
    // the longest single word of the label must fit the cell (a label may use two lines)
    const words = el.getAttribute('data-label').toUpperCase().split(/\\s+/);
    const w = Math.max(...words.map(x => cv.measureText(x).width + x.length * 0.42));
    if (w > r.width + 1) add('labelwrap', el, Math.round(w) + 'px word in ' + Math.round(r.width) + 'px cell', el.getAttribute('data-label'));
  }
  for (const el of document.querySelectorAll('.btn, button, a.btn, label.btn')) {
    if (!vis(el) || el.closest('.hsearch')) continue;
    if (el.scrollWidth > el.clientWidth + 3 && el.clientWidth > 0) add('btnoverflow', el, 'w+' + (el.scrollWidth - el.clientWidth));
  }
  // 5 overlap of interactive siblings
  const act = [...document.querySelectorAll('a[href],button,input:not([type=hidden]):not([type=checkbox]):not([type=radio]),select,textarea,summary,label.btn')].filter(e => vis(e) && !e.closest('.sr-only') && getComputedStyle(e).position !== 'fixed');
  const byParent = new Map();
  for (const e of act) { const p = e.parentElement; if (!byParent.has(p)) byParent.set(p, []); byParent.get(p).push(e); }
  for (const [p, list] of byParent) {
    if (list.length < 2 || list.length > 40) continue;
    for (let i = 0; i < list.length; i++) for (let j = i + 1; j < list.length; j++) {
      const a = list[i].getBoundingClientRect(), b = list[j].getBoundingClientRect();
      const ox = Math.min(a.right, b.right) - Math.max(a.left, b.left), oy = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
      if (ox > 6 && oy > 6 && !list[i].contains(list[j]) && !list[j].contains(list[i])) add('overlap', list[i], Math.round(ox) + 'x' + Math.round(oy) + ' with ' + name(list[j]));
    }
  }
  // 6 tall empty gaps between direct children of the content column
  const main = document.querySelector('.app__content');
  if (main) {
    const kids = [...main.querySelectorAll(':scope > *, :scope > * > *')].filter(vis);
    kids.sort((a, b) => a.getBoundingClientRect().top - b.getBoundingClientRect().top);
    for (let i = 1; i < kids.length; i++) {
      const a = kids[i - 1].getBoundingClientRect(), b = kids[i].getBoundingClientRect();
      if (b.top - a.bottom > 140 && a.width > 100) add('gap', kids[i], Math.round(b.top - a.bottom) + 'px above');
    }
  }
  return { vw, sw: document.documentElement.scrollWidth, flaws: out };
})()`;

const results = [];
async function check(p) {
  const { result: { targetId } } = await send('Target.createTarget', { url: 'about:blank' });
  const { result: { sessionId } } = await send('Target.attachToTarget', { targetId, flatten: true });
  await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: true }, sessionId);
  await send('Page.enable', {}, sessionId);
  await send('Network.enable', {}, sessionId);
  const loaded = new Promise(r => { const l = m => { if (m.sessionId === sessionId && m.method === 'Page.loadEventFired') { listeners.splice(listeners.indexOf(l), 1); r(); } }; listeners.push(l); setTimeout(r, 10000); });
  await send('Page.navigate', { url: base + encodeURI(p) }, sessionId);
  await loaded; await sleep(200);
  const ev = async expr => (await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true }, sessionId)).result?.result?.value;
  const flaws = [];
  const take = async state => {
    const v = await ev(MEASURE);
    if (!v) return;
    if (v.sw > v.vw + 1) flaws.push({ state, k: 'pagewidth', s: 'html', t: '', d: v.sw + ' > ' + v.vw });
    for (const f of v.flaws) flaws.push({ state, ...f });
  };
  await take('page');
  // open every <details> and the first few panels of the page
  await ev(`document.querySelectorAll('details').forEach(d => d.open = true); 1`);
  await sleep(60);
  await take('details-open');
  await ev(`document.querySelectorAll('details').forEach(d => d.open = false); 1`);
  // pop-ups / off-canvas opened through #id
  const ids = await ev(`[...new Set([...document.querySelectorAll('.modal[id], .drawer[id], .offcanvas[id], dialog[id], [class*="modal"][id], [class*="drawer"][id]')].map(e => e.id))].slice(0, 8)`) || [];
  for (const mid of ids) {
    await ev(`location.hash = ${JSON.stringify(mid)}; 1`);
    await sleep(120);
    await take('#' + mid);
  }
  await send('Target.closeTarget', { targetId });
  if (flaws.length) results.push({ page: p, flaws });
}

let next = 0, done = 0;
await Promise.all(Array.from({ length: Number(conc) }, async () => {
  while (next < paths.length) {
    const p = paths[next++];
    try { await check(p); } catch (e) { results.push({ page: p, err: String(e) }); }
    if (++done % 100 === 0) console.error('done', done, '/', paths.length);
  }
}));
console.log(JSON.stringify({ size: sizeArg, pages: paths.length, problems: results.length, results }, null, 1));
chrome.kill(); process.exit(0);
