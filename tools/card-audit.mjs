// tools/card-audit.mjs – finds three layout faults on every page (headless Chrome, Node 22+, no packages). Read-only.
//   height / width   a row of 3+ stat cards (or any boxed tiles) whose members differ in height / width
//   wrap             a flex toolbar (tabs, search, selects, buttons) that breaks onto a second line
//   stack            a tab strip with a separate tool row (search / selects) under it
// usage: serve the project (node tools/fast-serve.mjs 5533), then
//   node tools/card-audit.mjs http://127.0.0.1:5533 1440x900 8 out.json [pathPrefix]
// INDEX_ONLY=1 checks only the screen pages (folders), not the one-page-per-record files.
// out.json groups the faults by check + class so that one CSS rule shows up as one line, with sample pages.
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const [base, sizeArg = '1440x900', conc = '8', outFile = 'card-audit.json', prefix = ''] = process.argv.slice(2);
const [W, H] = sizeArg.split('x').map(Number);
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SKIP = new Set(['docs', 'PMS_Claude_Code_Build_Prompts', 'tools', 'dev-tools', 'node_modules', '.git', 'assets', 'css', 'js', '.claude', '.vscode']);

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
const paths = pages(ROOT).filter(p => p !== '/' && !p.startsWith('/common/cm-06') && !p.startsWith('/common/cm-01') && !p.startsWith('/common/cm-02') && (!prefix || p.startsWith(prefix)) && (!process.env.INDEX_ONLY || p.endsWith('/')));

const PORT = 9500 + Math.floor(Math.random() * 90);
const profile = (process.env.TEMP || '/tmp') + '/aviv-card-audit-' + PORT;
const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', [
  '--headless=new', '--disable-gpu', `--remote-debugging-port=${PORT}`, '--user-data-dir=' + profile, '--no-first-run', 'about:blank'
], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let ver;
for (let i = 0; i < 50; i++) { try { ver = await (await fetch(`http://127.0.0.1:${PORT}/json/version`)).json(); break; } catch { await sleep(200); } }
const ws = new WebSocket(ver.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r));
let id = 0; const pending = new Map(); const listeners = [];
ws.addEventListener('message', e => {
  const m = JSON.parse(e.data);
  if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } else listeners.forEach(l => l(m));
});
const send = (method, params = {}, sessionId) => new Promise(res => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({ id: i, method, params, sessionId })); });

// runs inside the page; returns [{check, sig, detail, state}]
const MEASURE = String.raw`(() => {
  const out = new Map();
  const first = el => (el.getAttribute('class') || '').trim().split(/\s+/)[0] || '';
  const cls = el => el.tagName.toLowerCase() + '.' + (el.getAttribute('class') || '').trim().split(/\s+/).filter(Boolean).slice(0, 2).join('.');
  const add = (check, sig, detail) => { const k = check + ' | ' + sig; if (!out.has(k)) out.set(k, { check, sig: k, detail, state: 'page', n: 0 }); out.get(k).n++; };
  const main = document.querySelector('.app__content') || document.body;
  const vis = r => r.width > 0 && r.height > 0;
  const boxed = el => { const cs = getComputedStyle(el); const bw = ['Top','Right','Bottom','Left'].some(s => parseFloat(cs['border'+s+'Width']) > 0 && cs['border'+s+'Style'] !== 'none'); const bg = cs.backgroundColor; const fill = bg && !/rgba\(\d+, \d+, \d+, 0\)|transparent/.test(bg); return (bw || /0px 0px 0px [1-9]/.test(cs.boxShadow) || fill) && parseFloat(cs.borderRadius) >= 6; };
  // the card of a tile: itself, or its only child when the tile is a plain wrapper (li > label.card)
  const card = el => { let c = el; while (c.children.length === 1 && !boxed(c)) c = c.children[0]; return c; };
  for (const p of main.querySelectorAll('ul, ol, div, section')) {
    if (p.closest('table, svg, .modal, dialog, [popover], .sr-only, form, nav')) continue;
    const kids = [...p.children];
    if (kids.length < 3 || kids.length > 14) continue;
    const g = new Map();
    for (const k of kids) { const key = k.tagName + '.' + first(k); if (!g.has(key)) g.set(key, []); g.get(key).push(k); }
    for (const [key, ks] of g) {
      if (ks.length < 3) continue;
      const cards = ks.map(card);
      const rs = cards.map(c => c.getBoundingClientRect());
      if (rs.some(r => !vis(r) || r.height < 40 || r.width < 90 || r.height > 260)) continue;
      if (!boxed(cards[0])) continue;
      const rows = [];
      rs.forEach((r, i) => { const row = rows.find(x => Math.abs(x.y - r.top) < 8); if (row) row.m.push(i); else rows.push({ y: r.top, m: [i] }); });
      for (const row of rows) {
        if (row.m.length < 3) continue;
        const hs = row.m.map(i => rs[i].height), ws = row.m.map(i => rs[i].width);
        const dh = Math.max(...hs) - Math.min(...hs), dw = Math.max(...ws) - Math.min(...ws);
        const sig = cls(p) + ' > ' + key;
        if (dh > 3) add('height', sig, 'heights ' + hs.map(Math.round).join('/'));
        if (dw > 3) add('width', sig, 'widths ' + ws.map(Math.round).join('/'));
      }
    }
  }
  // toolbars that wrap onto a second line
  for (const el of main.querySelectorAll('[class*=tool], [class*=bar], [class*=filter], [class*=tabs], [class*=views], [class*=actions]')) {
    if (el.closest('table, .sr-only, svg, .modal, dialog, [popover]')) continue;
    const kids = [...el.children];
    if (kids.length < 3 || kids.length > 10) continue;
    const cs = getComputedStyle(el);
    if (cs.display !== 'flex' || cs.flexWrap === 'nowrap') continue;
    const rr = kids.map(k => k.getBoundingClientRect()).filter(vis);
    const ys = []; rr.forEach(x => { if (!ys.some(y => Math.abs(y - x.top) < 10)) ys.push(x.top); });
    if (ys.length < 2 || rr.some(x => x.height > 90)) continue;
    add('wrap', cls(el) + ' (' + kids.length + ' items, ' + ys.length + ' rows)', kids.map(cls).join(' ').slice(0, 120));
  }
  // tab strip stacked above a tool row
  for (const el of main.querySelectorAll('[role=radiogroup], [role=tablist], .ltabs, .sa-views')) {
    const nx = el.nextElementSibling; if (!nx) continue;
    const r = nx.getBoundingClientRect();
    if (vis(r) && r.height < 90 && nx.querySelector('input[type=search], select')) add('stack', cls(el) + ' / ' + cls(nx), 'tabs row then tool row');
  }
  return [...out.values()];
})()`;

const results = new Map();
let done = 0;
const worker = async queue => {
  for (;;) {
    const p = queue.shift();
    if (!p) return;
    const { result: { targetId } } = await send('Target.createTarget', { url: 'about:blank' });
    const { result: { sessionId } } = await send('Target.attachToTarget', { targetId, flatten: true });
    await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false }, sessionId);
    await send('Page.enable', {}, sessionId);
    const loaded = new Promise(r => { const l = m => { if (m.sessionId === sessionId && m.method === 'Page.loadEventFired') { listeners.splice(listeners.indexOf(l), 1); r(); } }; listeners.push(l); setTimeout(r, 12000); });
    await send('Page.navigate', { url: base + encodeURI(p) }, sessionId);
    await loaded; await sleep(350);
    // a page whose stylesheets did not arrive gives nonsense: reload it once, then report it
    const styled = async () => (await send('Runtime.evaluate', { expression: "getComputedStyle(document.querySelector('.app__content')||document.body).boxSizing==='border-box' && !!document.querySelector('link[href*=\"aviv.css\"]')?.sheet", returnByValue: true }, sessionId)).result?.result?.value;
    if (!(await styled())) { await send('Page.reload', {}, sessionId); await sleep(4000); if (!(await styled())) { console.error('no styles', p); await send('Target.closeTarget', { targetId }); continue; } }
    const res = await Promise.race([send('Runtime.evaluate', { expression: MEASURE, returnByValue: true }, sessionId), sleep(45000).then(() => null)]);
    const v = res?.result?.result?.value;
    if (!v) console.error('no result', p, JSON.stringify(res?.result?.exceptionDetails?.exception?.description || '').slice(0, 200));
    for (const f of v || []) {
      if (!results.has(f.sig)) results.set(f.sig, { check: f.check, sig: f.sig, pages: 0, n: 0, samples: [] });
      const e = results.get(f.sig); e.pages++; e.n += f.n;
      if (e.samples.length < 4) e.samples.push({ page: p, state: f.state, detail: f.detail });
    }
    await send('Target.closeTarget', { targetId });
    if (++done % 100 === 0) console.error(done + ' / ' + paths.length);
  }
};
const q = paths.slice();
await Promise.all(Array.from({ length: Number(conc) }, () => worker(q)));
const list = [...results.values()].sort((a, b) => a.check.localeCompare(b.check) || b.pages - a.pages);
fs.writeFileSync(outFile, JSON.stringify(list, null, 1));
const tally = {}; for (const x of list) { tally[x.check] = tally[x.check] || { groups: 0, pages: 0 }; tally[x.check].groups++; tally[x.check].pages += x.pages; }
console.log(paths.length + ' pages', JSON.stringify(tally));
chrome.kill(); process.exit(0);
