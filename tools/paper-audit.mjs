// tools/paper-audit.mjs – checks every printable sheet (.paper): does the table fit the sheet, is the sheet wide enough for its columns,
// do header words break letter by letter? (headless Chrome, Node 22+, no packages)
// usage: node tools/paper-audit.mjs http://127.0.0.1:5501 1440x900 6 [out.json]
// pages are found by scanning the project for class="paper"; sheets inside a pop-up are opened through the pop-up's #id.
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const [base, size = '1440x900', conc = '6', outFile] = process.argv.slice(2);
const [W, H] = size.split('x').map(Number);
const ROOT = path.resolve(import.meta.dirname, '..');
const pages = [];
(function walk(d) {
  for (const e of fs.readdirSync(d, { withFileTypes: true })) {
    if (e.name === 'node_modules' || e.name.startsWith('.') || e.name === 'docs') continue;
    const p = path.join(d, e.name);
    if (e.isDirectory()) walk(p);
    else if (e.name.endsWith('.html') && fs.readFileSync(p, 'utf8').includes('class="paper')) pages.push('/' + path.relative(ROOT, p).split(path.sep).join('/').replace(/index\.html$/, ''));
  }
})(ROOT);
if (process.env.ONLY) { const re = new RegExp(process.env.ONLY); for (let i = pages.length - 1; i >= 0; i--) if (!re.test(pages[i])) pages.splice(i, 1); }
const PORT = 9335;
const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', ['--headless=new', '--disable-gpu', `--remote-debugging-port=${PORT}`, '--user-data-dir=' + process.env.TEMP + '/aviv-paper-profile', '--no-first-run', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let ver;
for (let i = 0; i < 50; i++) { try { ver = await (await fetch(`http://127.0.0.1:${PORT}/json/version`)).json(); break; } catch { await sleep(200); } }
const ws = new WebSocket(ver.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r));
let id = 0; const pending = new Map(); const listeners = [];
ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } else listeners.forEach(l => l(m)); });
const send = (method, params = {}, sessionId) => new Promise(res => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({ id: i, method, params, sessionId })); });

const MEASURE = `(async () => {
  const out = [];
  const papers = [...document.querySelectorAll('article.paper, div.paper, section.paper')];
  for (const p of papers) {
    const modal = p.closest('.modal');
    if (modal && modal.id) { location.hash = '#' + modal.id; await new Promise(r => requestAnimationFrame(() => r())); }
    const pr = p.getBoundingClientRect();
    if (pr.width === 0) continue;
    const cs = getComputedStyle(p);
    const inner = pr.width - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
    let cols = 0, tw = 0, wrapped = 0, worst = '';
    for (const t of p.querySelectorAll('table')) {
      const tr = t.getBoundingClientRect();
      const row = [...t.rows].reduce((a, r) => Math.max(a, r.cells.length), 0);
      cols = Math.max(cols, row);
      tw = Math.max(tw, tr.width);
      for (const th of t.querySelectorAll('th')) { const ws = th.textContent.trim(); if (ws && th.getBoundingClientRect().height > 70) { wrapped++; worst = ws.slice(0, 20); } }
    }
    const bodyClip = p.closest('.modal__body, .app__content, main');
    const scrolls = /(auto|scroll)/.test(cs.overflowX);
    const over = scrolls ? 0 : Math.round(Math.max(tw - inner, p.scrollWidth - pr.width));
    out.push({ code: p.dataset.code || p.id || '', cols, paper: Math.round(pr.width), inner: Math.round(inner), table: Math.round(tw), over, wrapped, worst, vscroll: document.documentElement.scrollWidth > innerWidth + 1, paperScroll: !scrolls && p.scrollWidth > pr.width + 1, scrolls });
  }
  return out;
})()`;

const results = [];
async function check(pth) {
  const { result: { targetId } } = await send('Target.createTarget', { url: 'about:blank' });
  const { result: { sessionId } } = await send('Target.attachToTarget', { targetId, flatten: true });
  await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: W < 768 }, sessionId);
  await send('Page.enable', {}, sessionId);
  await send('Network.enable', {}, sessionId);
  await send('Network.setCacheDisabled', { cacheDisabled: true }, sessionId);
  const loaded = new Promise(r => { const l = m => { if (m.sessionId === sessionId && m.method === 'Page.loadEventFired') { listeners.splice(listeners.indexOf(l), 1); r(); } }; listeners.push(l); setTimeout(r, 8000); });
  await send('Page.navigate', { url: base + pth }, sessionId);
  await loaded; await sleep(200);
  const r = await send('Runtime.evaluate', { expression: MEASURE, returnByValue: true, awaitPromise: true }, sessionId);
  await send('Target.closeTarget', { targetId });
  for (const v of r.result?.result?.value || []) results.push({ page: pth, ...v });
}
let next = 0;
await Promise.all(Array.from({ length: Number(conc) }, async () => { while (next < pages.length) { const p = pages[next++]; try { await check(p); } catch (e) { results.push({ page: p, err: String(e) }); } } }));
const bad = results.filter(r => r.err || r.over > 2 || r.paperScroll);
if (outFile) fs.writeFileSync(outFile, JSON.stringify(results, null, 1));
for (const b of bad.sort((a, b) => (b.over || 0) - (a.over || 0))) console.log(`${b.err ? 'ERR' : 'OVER ' + b.over}\tcols ${b.cols}\tpaper ${b.paper}\ttable ${b.table}\tscrolls ${b.scrolls}\t${b.page} ${b.code}${b.err ? ' ' + b.err : ''}`);
console.log('PAGES', pages.length, 'SHEETS', results.length, 'PROBLEMS', bad.length);
chrome.kill(); process.exit(0);
