// tools/box-overflow-audit.mjs – finds text that runs past the edge of the card / pill / tile it sits in (e.g. a long ₹ figure in a KPI card). Same usage as overflow-audit.mjs.
// (older description:) finds text or boxes that stick out past the right edge of the screen (headless Chrome, Node 22+, no packages).
// usage: start a static server (python -m http.server 5530), then
//   node tools/overflow-audit.mjs http://127.0.0.1:5530 pages.txt 360x740,768x1024,1366x768,1920x1080 6
// pages.txt = one URL path per line (e.g. /purchase/pr-06-purchase-orders/); the last number is how many pages load at once.
// Text inside a real scroll box (overflow auto / scroll, or a narrow overflow:hidden card) is fine; anything else beyond the edge is listed.
import { spawn } from 'node:child_process';
import fs from 'node:fs';

const [base, listFile, sizesArg, conc = '6'] = process.argv.slice(2);
const sizes = sizesArg.split(',').map(s => s.split('x').map(Number));
const paths = fs.readFileSync(listFile, 'utf8').split(/\r?\n/).filter(Boolean);
const PORT = 9344;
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
  const out = [];
  const alpha = c => { const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return 0; const p = m[1].split(/[ ,\/]+/).filter(Boolean); return p.length > 3 ? parseFloat(p[3]) : 1; };
  const isBox = (el, cs) => el !== document.body && el !== document.documentElement && (alpha(cs.backgroundColor) > 0.03 || parseFloat(cs.borderRightWidth) > 0 || /inset/.test(cs.boxShadow));
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n; const seen = new Set();
  while ((n = walker.nextNode())) {
    if (!n.nodeValue.trim()) continue;
    const el = n.parentElement;
    if (!el || ['SCRIPT','STYLE','OPTION','NOSCRIPT'].includes(el.tagName)) continue;
    let cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || cs.position === 'fixed' || el.closest('[popover],dialog:not([open]),.sr-only,[hidden]')) continue;
    const range = document.createRange(); range.selectNodeContents(n);
    const r = range.getBoundingClientRect();
    if (r.width === 0) continue;
    let p = el, clipped = false, box = null, scroller = false;
    while (p && p !== document.body) {
      const pcs = getComputedStyle(p);
      if (pcs.display === 'none' || pcs.clipPath !== 'none') { scroller = true; break; }
      if (/(auto|scroll)/.test(pcs.overflowX)) { scroller = true; break; }
      if (isBox(p, pcs) && p.getBoundingClientRect().width > 0) { box = p; break; }
      if (/(hidden|clip)/.test(pcs.overflowX)) clipped = true;
      p = p.parentElement;
    }
    if (scroller || !box) continue;
    const b = box.getBoundingClientRect(), bcs = getComputedStyle(box);
    const bw = parseFloat(bcs.borderRightWidth) || 0;
    const right = b.right - bw, left = b.left + (parseFloat(bcs.borderLeftWidth) || 0);
    const spillR = r.right - right, spillL = left - r.left;
    if (spillR > 1.5 || spillL > 1.5) {
      const key = box.tagName + '.' + String(box.className) + '|' + el.tagName + '.' + String(el.className);
      if (seen.has(key)) continue; seen.add(key);
      out.push({ box: box.tagName.toLowerCase() + '.' + String(box.className).slice(0, 40), el: el.tagName.toLowerCase() + '.' + String(el.className).slice(0, 30), text: n.nodeValue.trim().slice(0, 26), spill: Math.round(Math.max(spillR, spillL)), boxW: Math.round(b.width), clipped });
    }
    if (out.length >= 6) break;
  }
  return { vw: document.documentElement.clientWidth, out };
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
  if (v.out.length) results.push({ path, w, out: v.out });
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
