// tools/phone-shots.mjs – phone screenshots of pages (headless Chrome, Node 22+).
// usage: node tools/phone-shots.mjs http://127.0.0.1:5501 <outdir> <listfile> [height=1500] [y0=0] [width=390]
// listfile: one page per line, "/path/" or "/path/#popup-id" (the #id opens a pop-up through :target); lines "# ..." are ignored.
// Writes <outdir>/NN.png (top <height> px of each page, y0 = start) and <outdir>/list.txt; then
// python tools/montage.py <outdir> 4 builds contact sheets (four pages side by side).
import { spawn } from 'node:child_process';
import fs from 'node:fs';
const [base, outdir, listfile, hArg = '1500', y0Arg = '0', wArg = '390'] = process.argv.slice(2);
const H = Number(hArg), Y0 = Number(y0Arg), W = Number(wArg);
const items = fs.readFileSync(listfile, 'utf8').split(/\r?\n/).map(s => s.trim()).filter(s => s && !s.startsWith('#'));
fs.mkdirSync(outdir, { recursive: true });
const PORT = 9400 + Math.floor(Math.random() * 90);
const profile = (process.env.TEMP || '/tmp') + '/aviv-shots-profile' + PORT;
const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', ['--headless=new', '--disable-gpu', `--remote-debugging-port=${PORT}`, '--user-data-dir=' + profile, '--no-first-run', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let ver; for (let i = 0; i < 50; i++) { try { ver = await (await fetch(`http://127.0.0.1:${PORT}/json/version`)).json(); break; } catch { await sleep(200); } }
const ws = new WebSocket(ver.webSocketDebuggerUrl); await new Promise(r => ws.addEventListener('open', r));
let id = 0; const pending = new Map(); const listeners = [];
ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } else listeners.forEach(l => l(m)); });
const send = (method, params = {}, sessionId) => new Promise(res => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({ id: i, method, params, sessionId })); });
const lines = [];
let n = 0;
for (const it of items) {
  n++;
  const { result: { targetId } } = await send('Target.createTarget', { url: 'about:blank' });
  const { result: { sessionId } } = await send('Target.attachToTarget', { targetId, flatten: true });
  await send('Emulation.setDeviceMetricsOverride', { width: W, height: 844, deviceScaleFactor: 1, mobile: true }, sessionId);
  await send('Page.enable', {}, sessionId);
  const loaded = new Promise(r => { const l = m => { if (m.sessionId === sessionId && m.method === 'Page.loadEventFired') { listeners.splice(listeners.indexOf(l), 1); r(); } }; listeners.push(l); setTimeout(r, 10000); });
  await send('Page.navigate', { url: base + encodeURI(it) }, sessionId);
  await loaded; await sleep(900);
  const ev = async expr => (await send('Runtime.evaluate', { expression: expr, returnByValue: true }, sessionId)).result?.result?.value;
  const hash = it.includes('#') ? it.split('#')[1] : '';
  let total;
  if (hash) {
    // a pop-up is fixed to the screen: capture the viewport only
    total = 844;
  } else {
    total = await ev('Math.max(document.documentElement.scrollHeight, document.body.scrollHeight)');
  }
  const hh = hash ? 844 : Math.min(H, Math.max(100, total - Y0));
  if (!hash) await send('Emulation.setDeviceMetricsOverride', { width: W, height: Math.min(Y0 + hh, 16000), deviceScaleFactor: 1, mobile: true }, sessionId), await sleep(250);
  const shot = await send('Page.captureScreenshot', { format: 'png', clip: { x: 0, y: hash ? 0 : Y0, width: W, height: hh, scale: 1 }, captureBeyondViewport: !hash }, sessionId);
  if (shot.result?.data) fs.writeFileSync(`${outdir}/${String(n).padStart(2, '0')}.png`, Buffer.from(shot.result.data, 'base64'));
  lines.push(`${String(n).padStart(2, '0')} ${it} (h=${total})`);
  await send('Target.closeTarget', { targetId });
}
fs.writeFileSync(`${outdir}/list.txt`, lines.join('\n'));
chrome.kill(); process.exit(0);
