// KT document, step 4: prints index.html to an A4 PDF with headless Chrome.
//   node docs/kt-reservation-setup/_build/pdf.mjs
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(HERE, '../../..');
const OUT = path.resolve(HERE, '../Reservation-Setup-Data-Flow-Guide.pdf');
const sleep = ms => new Promise(r => setTimeout(r, ms));
const CHROME = process.env.CHROME_PATH || 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const PORT = 9900 + Math.floor(Math.random() * 50), SPORT = 5650 + Math.floor(Math.random() * 30);
const server = spawn(process.execPath, [path.join(ROOT, 'tools/fast-serve.mjs'), String(SPORT)], { stdio: 'ignore' });
const chrome = spawn(CHROME, ['--headless=new', `--remote-debugging-port=${PORT}`, `--user-data-dir=${path.join(HERE, '.chrome-pdf')}`, '--no-first-run', 'about:blank'], { stdio: 'ignore' });
let ws, id = 0; const pending = new Map();
const send = (method, params = {}, sessionId) => new Promise((res, rej) => { const i = ++id; pending.set(i, m => m.error ? rej(new Error(m.error.message)) : res(m.result)); ws.send(JSON.stringify({ id: i, method, params, sessionId })); });
for (let k = 0; k < 60 && !ws; k++) { try { const v = await (await fetch(`http://127.0.0.1:${PORT}/json/version`)).json(); ws = new WebSocket(v.webSocketDebuggerUrl); } catch { await sleep(250); } }
await new Promise(r => ws.addEventListener('open', r));
ws.addEventListener('message', ev => { const m = JSON.parse(ev.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } });
const { targetId } = await send('Target.createTarget', { url: 'about:blank' });
const { sessionId: sid } = await send('Target.attachToTarget', { targetId, flatten: true });
await send('Page.enable', {}, sid);
await send('Page.navigate', { url: `http://127.0.0.1:${SPORT}/docs/kt-reservation-setup/index.html` }, sid);
await sleep(3000);
const ev = async e => (await send('Runtime.evaluate', { expression: e, returnByValue: true, awaitPromise: true }, sid)).result.value;
await ev(`document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager'); 1`);
for (let k = 0; k < 240; k++) { const left = await ev(`[...document.images].filter(i => !i.complete).length`); if (!left) break; await sleep(500); }
await ev(`document.fonts.ready.then(() => 1)`);
const r = await send('Page.printToPDF', { printBackground: true, preferCSSPageSize: true, displayHeaderFooter: true, headerTemplate: '<span></span>', footerTemplate: '<div style="width:100%;font:9px Manrope,Arial;color:#8A94A3;padding:0 10mm;display:flex;justify-content:space-between"><span>Aviv PMS · Reservation Setup data-flow guide</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>', transferMode: 'ReturnAsStream' }, sid);
const chunks = [];
for (;;) { const c = await send('IO.read', { handle: r.stream, size: 1 << 22 }, sid); chunks.push(Buffer.from(c.data, c.base64Encoded ? 'base64' : 'utf8')); if (c.eof) break; }
fs.writeFileSync(OUT, Buffer.concat(chunks));
console.log('written', OUT, Math.round(fs.statSync(OUT).size / 1048576), 'MB');
chrome.kill(); server.kill(); process.exit(0);
