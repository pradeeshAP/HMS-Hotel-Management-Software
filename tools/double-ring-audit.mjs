// tools/double-ring-audit.mjs – finds a bordered, rounded box whose outline sits within 4 px of the outline of the box around it (double outline, mismatched corners)
// usage: node tools/double-ring-audit.mjs http://127.0.0.1:5533 1440x900 8 out.json [pathPrefix]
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


const MEASURE = String.raw`(() => {
  const ring = cs => /0px 0px 0px [1-9]/.test(cs.boxShadow) || ['Top','Left','Right'].every(s => parseFloat(cs['border'+s+'Width']) > 0 && cs['border'+s+'Style'] !== 'none');
  const cls = el => el.tagName.toLowerCase() + '.' + (el.getAttribute('class') || '').trim().split(/\s+/).slice(0, 2).join('.');
  const out = new Map();
  for (const el of document.querySelectorAll('.s-scroll, table, .paper, .card, [class*="-card"], [class*="-box"]')) {
    const cs = getComputedStyle(el), r = el.getBoundingClientRect();
    if (r.width < 60 || r.height < 30 || cs.display === 'none') continue;
    if (!ring(cs) || !(parseFloat(cs.borderTopLeftRadius) > 0)) continue;
    let p = el.parentElement, hops = 0;
    while (p && hops < 3 && p.tagName !== 'BODY') {
      const pc = getComputedStyle(p), pr = p.getBoundingClientRect();
      if (ring(pc) && parseFloat(pc.borderTopLeftRadius) > 0) {
        const dl = r.left - pr.left, dr = pr.right - r.right, dt = r.top - pr.top;
        if (dl >= 0 && dl <= 4 && dr >= 0 && dr <= 4) {
          const sig = cls(el) + ' < ' + cls(p);
          if (!out.has(sig)) out.set(sig, { check: 'dbl', sig, n: 0, detail: 'inset ' + dl + 'px, top ' + Math.round(dt) + 'px, radius ' + cs.borderTopLeftRadius + ' in ' + pc.borderTopLeftRadius });
          out.get(sig).n++;
        }
        break;
      }
      p = p.parentElement; hops++;
    }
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
