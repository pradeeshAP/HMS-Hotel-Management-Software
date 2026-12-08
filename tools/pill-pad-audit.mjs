// tools/pill-pad-audit.mjs – finds rounded badges / pills / chips whose text touches their left or right edge
// (padding under 5 px on a side that has no icon). Headless Chrome, Node 22+, read-only.
// usage: node tools/pill-pad-audit.mjs http://127.0.0.1:5501 1440x900 8 out.json [pathPrefix]
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const [base, sizeArg = '1440x900', conc = '8', outFile = 'design-audit.json', prefix = ''] = process.argv.slice(2);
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
const paths = pages(ROOT).filter(p => p !== '/' && !p.startsWith('/common/cm-06') && !p.startsWith('/common/cm-01') && !p.startsWith('/common/cm-02') && (!prefix || p.startsWith(prefix)));

const PORT = 9500 + Math.floor(Math.random() * 90);
const profile = (process.env.TEMP || '/tmp') + '/aviv-design-audit-' + PORT;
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
  // a rounded, filled / outlined badge whose text sits against its left or right edge
  // (computed styles only, so pills inside closed tabs and pop-ups are checked too)
  const out = new Map();
  const cls = el => { const k = (el.getAttribute('class') || '').trim().split(/\s+/).filter(Boolean).slice(0, 3).join('.'); return el.tagName.toLowerCase() + (k ? '.' + k : ''); };
  const iconish = n => n.nodeType === 1 && (/^(svg|img|i)$/i.test(n.tagName) || n.classList.contains('icon') || /dot|ico|av|avatar|medal|num|badge/.test(n.className || ''));
  const meaningful = n => (n.nodeType === 3 && n.textContent.trim()) || (n.nodeType === 1 && getComputedStyle(n).display !== 'none' && (n.textContent.trim() || iconish(n)));
  for (const el of document.querySelectorAll('body *')) {
    if (el.closest('svg') || /^(input|select|textarea|button|img|svg|table|tr|td|th)$/i.test(el.tagName)) continue;
    const cs = getComputedStyle(el);
    if (!/inline-flex|inline-block|inline-grid|^flex$/.test(cs.display)) continue;
    if (!(parseFloat(cs.borderTopLeftRadius) >= 8)) continue;
    const filled = (cs.backgroundColor !== 'rgba(0, 0, 0, 0)') || cs.boxShadow !== 'none' || parseFloat(cs.borderLeftWidth) > 0 || cs.backgroundImage !== 'none';
    if (!filled) continue;
    const h = parseFloat(cs.height); if (h > 40) continue;
    if ((el.textContent || '').trim().length > 60 || !(el.textContent || '').trim()) continue;
    const kids = [...el.childNodes].filter(meaningful); if (!kids.length) continue;
    const first = kids[0], last = kids[kids.length - 1];
    const padL = parseFloat(cs.paddingLeft) + parseFloat(cs.borderLeftWidth), padR = parseFloat(cs.paddingRight) + parseFloat(cs.borderRightWidth);
    const side = [];
    if (padL < 5 && !iconish(first)) side.push('left ' + padL);
    if (padR < 5 && !iconish(last)) side.push('right ' + padR);
    if (!side.length) continue;
    const sig = 'pad | ' + cls(el) + ' | ' + side.join(' ');
    if (!out.has(sig)) out.set(sig, { check: 'pad', sig, detail: el.textContent.trim().slice(0, 40) + ' · padding ' + cs.padding, state: '', n: 0 });
    out.get(sig).n++;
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
