// Every page in a real browser: does each in-page control actually show something?
//   node tools/click-audit.mjs [base] [concurrency] [out.json] [path-prefix]
// A hash link is tried by setting the hash; the number of visible elements before and after is compared.
//   open  something appeared (records the pop-up title and how many fields it has)
//   jump  nothing appeared, but the target is on screen (a jump within the page)
//   dead  nothing appeared and the target cannot be seen
// Also: buttons with no effect, labels styled as buttons with no effect, .btn on a non-clickable element.
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const [base = 'http://127.0.0.1:5501', conc = '8', out = '', prefix = ''] = process.argv.slice(2);
const SKIP = new Set(['docs', 'PMS_Claude_Code_Build_Prompts', 'tools', 'node_modules', '.git', 'assets', 'css', 'js', '.claude', '.vscode', 'dev-tools']);
function pages(dir, rel = '') {
  const o = [];
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    if (!rel && (SKIP.has(e.name) || !e.isDirectory())) continue;
    if (e.name === 'scenes' || e.name === 'coming-next') continue;
    const r = rel + '/' + e.name;
    if (e.isDirectory()) o.push(...pages(path.join(dir, e.name), r));
    else if (e.name.endsWith('.html')) o.push(r.endsWith('/index.html') ? r.slice(0, -10) : r);
  }
  return o;
}
const paths = pages(ROOT).filter(p => !prefix || p.startsWith(prefix));
const PORT = 9347;
const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', ['--headless=new', '--disable-gpu', `--remote-debugging-port=${PORT}`, '--user-data-dir=' + (process.env.TEMP || '/tmp') + '/aviv-click-audit', '--no-first-run', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let ver;
for (let i = 0; i < 50; i++) { try { ver = await (await fetch(`http://127.0.0.1:${PORT}/json/version`)).json(); break; } catch { await sleep(200); } }
const ws = new WebSocket(ver.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r));
let id = 0; const pending = new Map(); const listeners = [];
ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } else listeners.forEach(l => l(m)); });
const send = (method, params = {}, sessionId) => new Promise(res => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({ id: i, method, params, sessionId })); });

const MEASURE = `(async () => {
  const main = document.querySelector('main') || document.body;
  // not requestAnimationFrame: it never fires in a background tab. checkVisibility() forces the style update itself.
  const frame = () => Promise.resolve();
  const sig = () => { let n = 0; for (const e of main.querySelectorAll('*')) if (e.checkVisibility()) n++; return n; };
  const txt = e => (e.textContent || '').replace(/\\s+/g, ' ').trim();
  const out = [];
  const closers = /^(|×|✕|Cancel|Close|Back|OK|Keep.*|No.*|Not now)$/i;
  // hash links
  const byHref = new Map();
  for (const a of main.querySelectorAll('a[href^="#"]')) {
    const h = a.getAttribute('href');
    if (h === '#' || h === '#main' || h.length < 2) continue;
    const t = txt(a);
    if (a.closest('.modal__foot, .modal__head') && closers.test(t)) continue;
    if (a.classList.contains('modal__backdrop') || a.classList.contains('modal__close')) continue;
    if (!byHref.has(h)) byHref.set(h, new Set());
    byHref.get(h).add(t || a.getAttribute('aria-label') || a.title || '(icon)');
  }
  history.replaceState(null, '', location.pathname);
  location.hash = '';
  await frame();
  const before = sig();
  for (const [h, labels] of byHref) {
    const id = decodeURIComponent(h.slice(1));
    const t = document.getElementById(id) || document.getElementsByName(id)[0];
    location.hash = h;
    await frame();
    const r = { href: h, labels: [...labels].slice(0, 6) };
    // quick path for huge pages: the target is itself a pop-up and it is showing
    if (t && t.matches('.modal, [role=dialog], dialog') && t.checkVisibility() && t.getBoundingClientRect().height > 0) {
      const tt = t.querySelector('h2,h3,.modal__title');
      r.s = 'open'; r.title = tt ? txt(tt).slice(0, 70) : '';
      r.fields = t.querySelectorAll('input:not([type=hidden]),select,textarea').length;
      out.push(r);
      location.hash = '';
      await frame();
      continue;
    }
    const after = sig();
    if (!t) { r.s = 'missing'; }
    else {
      const open = [...document.querySelectorAll('.modal, [role=dialog], dialog')].find(m => m.checkVisibility() && m.getBoundingClientRect().height > 0);
      const rect = t.getBoundingClientRect();
      const vis = t.checkVisibility() && rect.width > 0 && rect.height > 0;
      if (after !== before || open) {
        r.s = 'open';
        if (open) {
          const tt = open.querySelector('h2,h3,.modal__title');
          r.title = tt ? txt(tt).slice(0, 70) : '';
          r.fields = open.querySelectorAll('input:not([type=hidden]),select,textarea').length;
        }
      } else r.s = vis ? 'jump' : 'dead';
    }
    out.push(r);
    location.hash = '';
    await frame();
  }
  // labels styled as buttons, and popover buttons
  const res = { links: out, labels: [], fakes: [], buttons: [] };
  for (const l of main.querySelectorAll('label.btn, label[class*="btn"]')) {
    if (!l.htmlFor && !l.querySelector('input')) { res.labels.push(txt(l).slice(0, 50) + ' (no input)'); continue; }
    const inp = l.control;
    if (!inp) { res.labels.push(txt(l).slice(0, 50) + ' (input missing)'); continue; }
  }
  for (const b of main.querySelectorAll('button[popovertarget]')) {
    if (!document.getElementById(b.getAttribute('popovertarget'))) res.buttons.push(txt(b).slice(0, 50) + ' (popover missing)');
  }
  for (const f of main.querySelectorAll('span.btn, div.btn, td.btn, li.btn, p.btn')) {
    const c = getComputedStyle(f);
    res.fakes.push({ t: txt(f).slice(0, 50), cls: f.className.slice(0, 60), aria: f.getAttribute('aria-disabled'), title: (f.getAttribute('title') || '').slice(0, 70), cursor: c.cursor, op: c.opacity, inLabel: !!f.closest('label'), inSummary: !!f.closest('summary, a, button') });
  }
  history.replaceState(null, '', location.pathname);
  return res;
})()`;

const results = [];
async function check(p) {
  const { result: { targetId } } = await send('Target.createTarget', { url: 'about:blank' });
  const { result: { sessionId } } = await send('Target.attachToTarget', { targetId, flatten: true });
  await send('Emulation.setDeviceMetricsOverride', { width: 1366, height: 800, deviceScaleFactor: 1, mobile: false }, sessionId);
  await send('Page.enable', {}, sessionId);
  await send('Network.enable', {}, sessionId);
  await send('Network.setCacheDisabled', { cacheDisabled: true }, sessionId);
  // wait for the real page: a load event from about:blank or a Chrome error page must not count
  let ready = false;
  for (let attempt = 0; attempt < 4 && !ready; attempt++) {
    await send('Page.navigate', { url: base + encodeURI(p) }, sessionId);
    for (let i = 0; i < 100 && !ready; i++) {
      await sleep(100);
      const c = await send('Runtime.evaluate', { expression: `document.readyState === 'complete' && !document.documentElement.hasAttribute('dir') && location.href.startsWith(${JSON.stringify(base)}) && !!document.querySelector('[data-screen], main')`, returnByValue: true }, sessionId);
      ready = c.result?.result?.value === true;
    }
  }
  if (!ready) { await send('Target.closeTarget', { targetId }); results.push({ page: p, err: 'page did not load' }); return; }
  await sleep(100);
  const r = await send('Runtime.evaluate', { expression: MEASURE, returnByValue: true, awaitPromise: true }, sessionId);
  await send('Target.closeTarget', { targetId });
  const v = r.result?.result?.value;
  results.push(v ? { page: p, ...v } : { page: p, err: JSON.stringify(r.result?.exceptionDetails || r.error || '').slice(0, 200) });
}
// resume: pages already in the out file (without an error) are kept and not tried again
if (out && fs.existsSync(out) && process.env.RESUME) {
  const old = JSON.parse(fs.readFileSync(out, 'utf8')).filter(r => !r.err);
  const have = new Set(old.map(r => r.page));
  results.push(...old);
  for (let i = paths.length - 1; i >= 0; i--) if (have.has(paths[i])) paths.splice(i, 1);
  console.log('resuming: kept', old.length, 'to do', paths.length);
}
const PAGE_LIMIT = +(process.env.PAGE_LIMIT || 400000);
let next = 0, done = 0;
await Promise.all(Array.from({ length: +conc }, async () => { while (next < paths.length) { const p = paths[next++]; try { await Promise.race([check(p), sleep(PAGE_LIMIT).then(() => { throw new Error('timed out after ' + PAGE_LIMIT + ' ms'); })]); } catch (e) { results.push({ page: p, err: String(e) }); console.log('ERR', p, String(e)); } if (++done % 100 === 0) { console.log('done', done, '/', paths.length, new Date().toLocaleTimeString()); if (out) fs.writeFileSync(out, JSON.stringify(results)); } } }));
if (out) fs.writeFileSync(out, JSON.stringify(results));
const tally = {};
for (const r of results) for (const l of r.links || []) tally[l.s] = (tally[l.s] || 0) + 1;
console.log('pages', results.length, 'errors', results.filter(r => r.err).length, tally);
console.log('labels', results.reduce((a, r) => a + (r.labels?.length || 0), 0), 'popover', results.reduce((a, r) => a + (r.buttons?.length || 0), 0), 'fake .btn', results.reduce((a, r) => a + (r.fakes?.length || 0), 0));
chrome.kill(); process.exit(0);
