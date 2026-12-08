// tools/phone-round4-audit.mjs – every page at phone width (headless Chrome, Node 22+, no packages). Lists:
//   header    header search / filter / buttons that take more than one line, or run off the screen
//   bigbtn    a card footer button wider than 60 % of the card while "More details" is in that card
//   moreline  "More details" on a lower line than the footer buttons
//   options   an option group of 2 or 3 choices that does not share one row
//   emptytab  a tab grid with an empty place at the end of its last row
//   grid      a visible element with a repeating line background (background-size in px on 1px lines)
// usage: serve the project, then
//   node tools/phone-round4-audit.mjs http://127.0.0.1:5510 390x844 8 [prefix] > docs/checks/phone-round4.json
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

const CHECK = `(() => {
  const out = { header: [], bigbtn: [], moreline: [], options: [], emptytab: [], grid: [] };
  const vis = e => e && e.offsetParent !== null && e.getBoundingClientRect().width > 0;
  const vw = document.documentElement.clientWidth;
  const row = document.querySelector('.page-header__row');
  if (row) {
    const items = [...row.querySelectorAll('.hsearch, .hfilter__btn, .page-header__actions > *')].filter(vis);
    const mids = items.map(e => { const b = e.getBoundingClientRect(); return (b.top + b.bottom) / 2; }).sort((x, y) => x - y);
    const tops = new Set(); let cur = -999; for (const m of mids) { if (m - cur > 14) { tops.add(m); cur = m; } }
    const off = items.filter(e => e.getBoundingClientRect().right > vw + 1);
    if (tops.size > 1 || off.length) out.header.push({ lines: tops.size, off: off.length, items: items.map(e => (e.textContent.trim() || e.className).slice(0, 18)) });
  }
  let seen = 0;
  for (const tr of document.querySelectorAll('table[data-mc] > tbody > tr')) {
    if (!vis(tr) || seen > 40) continue;
    seen++;
    const more = tr.querySelector('.mc-more');
    const foot = tr.querySelector(':scope > [data-a]');
    if (more && foot && vis(foot)) {
      const b = [...foot.querySelectorAll('.btn, button')].filter(vis);
      const w = tr.getBoundingClientRect().width;
      for (const x of b) if (x.getBoundingClientRect().width > w * 0.6 && b.length === 1) { out.bigbtn.push(x.textContent.trim().slice(0, 20)); break; }
      if (b.length && more.getBoundingClientRect().top > b[b.length - 1].getBoundingClientRect().bottom - 2) out.moreline.push(b[0].textContent.trim().slice(0, 20));
    }
  }
  for (const g of document.querySelectorAll('.fd-multi')) {
    const c = [...g.children].filter(e => e.classList.contains('check') && vis(e));
    if (c.length >= 2 && c.length <= 3 && new Set(c.map(e => Math.round(e.getBoundingClientRect().top / 8))).size > 1) out.options.push(c.map(e => e.textContent.trim().slice(0, 14)).join('/'));
  }
  for (const l of document.querySelectorAll('.ltabs__list, .stabs__list, .hv')) {
    if (!vis(l) || l.closest('.ltabs--steps, .stabs--steps, .ltabs--audit')) continue;
    const c = [...l.children].filter(vis);
    if (c.length < 2) continue;
    const last = c[c.length - 1].getBoundingClientRect(), box = l.getBoundingClientRect();
    if (box.right - last.right > 40) out.emptytab.push(c.length + ' tabs');
  }
  for (const e of document.querySelectorAll('main *, body > *')) {
    const s = getComputedStyle(e);
    if (s.backgroundImage.includes('1px') && /\\d+px \\d+px/.test(s.backgroundSize)) { out.grid.push(e.className.toString().slice(0, 40)); break; }
  }
  for (const k of Object.keys(out)) { if (!out[k].length) delete out[k]; else out[k] = [...new Set(out[k].map(x => typeof x === 'string' ? x : JSON.stringify(x)))].slice(0, 3); }
  return out;
})()`;

const PORT = 9400 + Math.floor(Math.random() * 50);
const profile = (process.env.TEMP || '/tmp') + '/aviv-round4-profile' + PORT;
const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', ['--headless=new', '--disable-gpu', `--remote-debugging-port=${PORT}`, '--user-data-dir=' + profile, '--no-first-run', 'about:blank'], { stdio: 'ignore' });
let ws;
for (let i = 0; i < 60 && !ws; i++) {
  await new Promise(r => setTimeout(r, 500));
  try { ws = (await (await fetch(`http://127.0.0.1:${PORT}/json/version`)).json()).webSocketDebuggerUrl; } catch { /* still starting */ }
}
const sock = new WebSocket(ws);
await new Promise(r => { sock.onopen = r; });
let id = 0;
const wait = new Map();
const hooks = new Map();
sock.onmessage = m => {
  const d = JSON.parse(m.data);
  if (d.id && wait.has(d.id)) { wait.get(d.id)(d.result); wait.delete(d.id); }
  else if (d.method === 'Page.loadEventFired' && hooks.has(d.sessionId)) { hooks.get(d.sessionId)(); hooks.delete(d.sessionId); }
};
const send = (method, params = {}, sessionId) => new Promise(r => { const n = ++id; wait.set(n, r); sock.send(JSON.stringify({ id: n, method, params, sessionId })); });

const results = [];
const queue = [...paths];
let done = 0;
async function worker() {
  const { targetId } = await send('Target.createTarget', { url: 'about:blank' });
  const { sessionId } = await send('Target.attachToTarget', { targetId, flatten: true });
  await send('Page.enable', {}, sessionId);
  await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false }, sessionId);
  while (queue.length) {
    const p = queue.shift();
    const loaded = new Promise(r => { hooks.set(sessionId, r); setTimeout(r, 15000); });
    await send('Page.navigate', { url: base + p }, sessionId);
    await loaded;
    const r = await send('Runtime.evaluate', { expression: CHECK, returnByValue: true }, sessionId);
    const v = r?.result?.value;
    if (v && Object.keys(v).length) results.push({ page: p, ...v });
    if (++done % 200 === 0) console.error('done', done, '/', paths.length);
  }
}
await Promise.all(Array.from({ length: Number(conc) }, worker));
const counts = {};
for (const r of results) for (const k of Object.keys(r)) if (k !== 'page') counts[k] = (counts[k] || 0) + 1;
console.log(JSON.stringify({ size: sizeArg, pages: paths.length, counts, results }, null, 1));
chrome.kill();
process.exit(0);
