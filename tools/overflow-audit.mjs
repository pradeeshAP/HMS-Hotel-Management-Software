// tools/overflow-audit.mjs – finds text or boxes that stick out past the right edge of the screen (headless Chrome, Node 22+, no packages).
// usage: start a static server (python -m http.server 5530), then
//   node tools/overflow-audit.mjs http://127.0.0.1:5530 pages.txt 360x740,768x1024,1366x768,1920x1080 6
// pages.txt = one URL path per line (e.g. /purchase/pr-06-purchase-orders/); the last number is how many pages load at once.
// Text inside a real scroll box (overflow auto / scroll, or a narrow overflow:hidden card) is fine; anything else beyond the edge is listed.
import { spawn } from 'node:child_process';
import fs from 'node:fs';

const [base, listFile, sizesArg, conc = '6'] = process.argv.slice(2);
const sizes = sizesArg.split(',').map(s => s.split('x').map(Number));
const paths = fs.readFileSync(listFile, 'utf8').split(/\r?\n/).filter(Boolean);
const PORT = 9333;
const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', [
  '--headless=new', '--disable-gpu', `--remote-debugging-port=${PORT}`, '--user-data-dir=' + process.env.TEMP + '/aviv-audit-profile', '--no-first-run', 'about:blank'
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

const MEASURE = `(() => {
  const vw = document.documentElement.clientWidth; const out = [];
  const isScroller = el => { const cs = getComputedStyle(el); return /(auto|scroll)/.test(cs.overflowX) || (/(hidden|clip)/.test(cs.overflowX) && el.getBoundingClientRect().width < vw - 120); };
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n;
  while ((n = walker.nextNode())) {
    if (!n.nodeValue.trim()) continue;
    const el = n.parentElement;
    if (!el || ['SCRIPT','STYLE','OPTION'].includes(el.tagName)) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || cs.position === 'fixed') continue;
    const range = document.createRange(); range.selectNodeContents(n);
    const r = range.getBoundingClientRect();
    if (r.width === 0 || (r.right <= vw + 1 && r.left >= -1)) continue;
    let p = el, skip = false;
    while (p && p !== document.body) {
      const pcs = getComputedStyle(p);
      if (pcs.visibility === 'hidden' || pcs.display === 'none' || pcs.position === 'fixed' || pcs.clipPath !== 'none' || p.classList.contains('sr-only') || p.hasAttribute('popover')) { skip = true; break; }
      if (p !== el && isScroller(p)) { skip = true; break; }
      p = p.parentElement;
    }
    if (skip) continue;
    out.push(el.tagName.toLowerCase() + '.' + String(el.className).slice(0, 30) + ' "' + n.nodeValue.trim().slice(0, 24) + '" ' + Math.round(r.left) + '..' + Math.round(r.right));
    if (out.length >= 3) break;
  }
  return { vw, sw: document.documentElement.scrollWidth, out };
})()`;

const results = [];
async function check(path, [w, h]) {
  const { result: { targetId } } = await send('Target.createTarget', { url: 'about:blank' });
  const { result: { sessionId } } = await send('Target.attachToTarget', { targetId, flatten: true });
  await send('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: 1, mobile: w < 768 }, sessionId);
  await send('Page.enable', {}, sessionId);
  await send('Network.enable', {}, sessionId);
  await send('Network.setCacheDisabled', { cacheDisabled: true }, sessionId);
  const loaded = new Promise(r => { const l = m => { if (m.sessionId === sessionId && m.method === 'Page.loadEventFired') { listeners.splice(listeners.indexOf(l), 1); r(); } }; listeners.push(l); setTimeout(r, 8000); });
  await send('Page.navigate', { url: base + path }, sessionId);
  await loaded; await sleep(150);
  const r = await send('Runtime.evaluate', { expression: MEASURE, returnByValue: true }, sessionId);
  await send('Target.closeTarget', { targetId });
  const v = r.result?.result?.value;
  if (!v) { results.push({ path, w, err: 'no result' }); return; }
  if (v.out.length || v.sw > v.vw + 1) results.push({ path, w, vw: v.vw, sw: v.sw, out: v.out });
}

const jobs = [];
for (const s of sizes) for (const p of paths) jobs.push([p, s]);
let next = 0, done = 0;
await Promise.all(Array.from({ length: Number(conc) }, async () => {
  while (next < jobs.length) {
    const j = jobs[next++];
    try { await check(...j); } catch (e) { results.push({ path: j[0], w: j[1][0], err: String(e) }); }
    if (++done % 200 === 0) console.error('done', done, '/', jobs.length);
  }
}));
console.log(JSON.stringify(results, null, 1));
console.log('PAGES*SIZES', jobs.length, 'PROBLEMS', results.length);
chrome.kill(); process.exit(0);
