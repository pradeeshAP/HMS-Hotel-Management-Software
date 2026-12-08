// Second look at the links tools/click-audit.mjs reported as dead: compares the visible text and the look of the
// page before and after, because a master-detail page shows the same number of elements for every choice.
//   node tools/click-recheck.mjs <audit.json> [base]
import { spawn } from 'node:child_process';
import fs from 'node:fs';

const [file, base = 'http://127.0.0.1:5501'] = process.argv.slice(2);
const R = JSON.parse(fs.readFileSync(file, 'utf8'));
const byPage = R.map(r => ({ page: r.page, hrefs: (r.links || []).filter(l => l.s === 'dead').map(l => ({ href: l.href, label: l.labels[0] })) })).filter(r => r.hrefs.length);
const PORT = 9349;
const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', ['--headless=new', '--disable-gpu', `--remote-debugging-port=${PORT}`, '--user-data-dir=' + process.env.TEMP + '/aviv-click-recheck', '--no-first-run', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let ver;
for (let i = 0; i < 50; i++) { try { ver = await (await fetch(`http://127.0.0.1:${PORT}/json/version`)).json(); break; } catch { await sleep(200); } }
const ws = new WebSocket(ver.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r));
let id = 0; const pending = new Map();
ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } });
const send = (method, params = {}, sessionId) => new Promise(res => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({ id: i, method, params, sessionId })); });

const TEST = hrefs => `(() => {
  const main = document.querySelector('main') || document.body;
  const look = () => { let s = main.innerText; for (const e of main.querySelectorAll('a, label, [class*=tab], [class*=chip], tr, li')) { const c = getComputedStyle(e); s += '|' + c.backgroundColor + c.color + c.borderBottomColor + c.fontWeight; } return s; };
  location.hash = '';
  const base = look();
  const out = [];
  for (const { href, label } of ${JSON.stringify(hrefs)}) {
    location.hash = href;
    const after = look();
    const t = document.getElementById(decodeURIComponent(href.slice(1)));
    out.push({ href, label, changed: after !== base, tag: t ? t.tagName + '.' + t.className : 'none', y: t ? Math.round(t.getBoundingClientRect().y) : null });
    location.hash = '';
  }
  return out;
})()`;

const { result: { targetId } } = await send('Target.createTarget', { url: 'about:blank' });
const { result: { sessionId } } = await send('Target.attachToTarget', { targetId, flatten: true });
await send('Page.enable', {}, sessionId);
await send('Network.enable', {}, sessionId);
await send('Network.setCacheDisabled', { cacheDisabled: true }, sessionId);
let same = 0; const real = [];
for (const { page, hrefs } of byPage) {
  await send('Page.navigate', { url: base + encodeURI(page) }, sessionId);
  for (let i = 0; i < 100; i++) { await sleep(100); const c = await send('Runtime.evaluate', { expression: `document.readyState === 'complete' && location.href.startsWith(${JSON.stringify(base)})`, returnByValue: true }, sessionId); if (c.result?.result?.value === true) break; }
  const r = await send('Runtime.evaluate', { expression: TEST(hrefs), returnByValue: true }, sessionId);
  for (const x of r.result?.result?.value || []) { if (x.changed) same++; else real.push({ page, ...x }); }
}
console.log('changed the screen after all:', same, ' still no change:', real.length);
for (const x of real) console.log(x.page, x.href, JSON.stringify(x.label), x.tag);
chrome.kill(); process.exit(0);
