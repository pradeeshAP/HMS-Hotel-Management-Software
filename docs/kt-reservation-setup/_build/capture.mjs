// KT document, step 2: opens every job's screen in headless Chrome, finds the value, rings it in red and saves a crop.
//   node docs/kt-reservation-setup/_build/capture.mjs [--conc 4] [--only <id-prefix>] [--force]
// Reads _build/jobs.json, writes ../img/<job>.jpg and _build/results.json (resumable).
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(HERE, '../../..');
const IMG = path.resolve(HERE, '../img');
const argv = process.argv.slice(2);
const opt = (n, d) => { const i = argv.indexOf('--' + n); return i < 0 ? d : (argv[i + 1] && !argv[i + 1].startsWith('--') ? argv[i + 1] : true); };
const CONC = Number(opt('conc', 4));
const ONLY = opt('only', '');
const KIND = opt('kind', '');
const FORCE = !!opt('force', false);
const W = 1440, H = 900;
fs.mkdirSync(IMG, { recursive: true });

const { jobs } = JSON.parse(fs.readFileSync(path.join(HERE, 'jobs.json'), 'utf8'));
const RES = path.join(HERE, 'results.json');
const results = fs.existsSync(RES) && !FORCE ? JSON.parse(fs.readFileSync(RES, 'utf8')) : {};
const todo = jobs.filter(j => (!ONLY || j.id.startsWith(ONLY)) && (!KIND || j.kind === KIND) && (FORCE || !results[j.id] || (argv.includes('--retry') && !results[j.id].ok)));
console.log(todo.length, 'jobs to do');

// ---------- in-page finder ----------
function finder(job) {
  const R = new RegExp(job.rx, 'i');
  const SHELL = '.sidebar, .topbar, .tb, header.top, .helpbox, .hnav, body [class^="zt"], body [class*=" zt"], .nav, .crumbs, .breadcrumb, script, style, noscript, template, title, .sr-only, .visually-hidden, [aria-hidden="true"] svg';
  const inShell = e => !!e.closest(SHELL);
  const vis = e => { if (!e || !e.checkVisibility || !e.checkVisibility({ checkVisibilityCSS: true })) return false; const r = e.getBoundingClientRect(); return r.width > 2 && r.height > 2; };
  const STOP = new Set(['and', 'or', 'the', 'of', 'a', 'to', 'in', 'on', 'by', 'for', 'with', 'per', 'up', 'is', 'at', 'be', 'it', 'if', 'from', 'can']);
  const toks = s => s.toLowerCase().replace(/[^a-z0-9 ]+/g, ' ').split(/\s+/).filter(w => w && !STOP.has(w));
  const norm = s => (s || '').replace(/\s+/g, ' ').trim();

  // candidates: {el, range?, kind, text}
  const cands = [];
  if (job.kind === 'src') {
    const ft = toks(job.label.replace(/\(.*?\)/g, ''));
    const sel = 'label, th, legend, dt, h2, h3, h4, h5, summary, .fl__l, .lbl, .label, strong, b, span, p, div';
    for (const e of document.body.querySelectorAll(sel)) {
      if (inShell(e)) continue;
      const own = [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join(' ');
      const t = norm(e.matches('label, th, legend, dt, summary, h2, h3, h4, h5') ? e.textContent : own);
      if (!t || t.length > 70) continue;
      const lt = toks(t);
      if (!lt.length) continue;
      const hit = ft.filter(w => lt.some(x => x === w || (w.length > 4 && x.startsWith(w.slice(0, 5))))).length;
      const score = hit / ft.length - Math.max(0, lt.length - ft.length) * 0.04;
      if (hit && score >= 0.5) cands.push({ el: e, kind: 'label', text: t, score: score + (e.tagName === 'LABEL' ? 0.05 : 0) });
    }
    cands.sort((a, b) => b.score - a.score);
  }
  const valueCands = [];
  // text matches, tight range around the matched words
  const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  for (let n; (n = tw.nextNode());) {
    const p = n.parentElement;
    if (!p || inShell(p) || p.closest('option, select, textarea')) continue;
    const m = R.exec(n.textContent);
    if (!m || !m[0].trim()) continue;
    const rg = document.createRange();
    rg.setStart(n, m.index); rg.setEnd(n, m.index + m[0].length);
    valueCands.push({ el: p, range: rg, kind: 'text', text: norm(m[0]) });
  }
  // form controls: value, chosen option, any option, placeholder
  for (const c of document.body.querySelectorAll('input, select, textarea')) {
    if (inShell(c) || c.type === 'hidden' || c.type === 'radio' && !c.closest('label')) continue;
    let t = '', kind = 'control';
    if (c.tagName === 'SELECT') {
      const o = c.selectedOptions[0];
      if (o && R.test(o.textContent)) t = o.textContent;
      else { const any = [...c.options].find(o => R.test(o.textContent)); if (any) { t = any.textContent; kind = 'option'; } }
    } else if (R.test(c.value || '')) t = c.value;
    else if (R.test(c.placeholder || '')) t = c.placeholder;
    if (t) valueCands.push({ el: c.type === 'checkbox' || c.type === 'radio' ? (c.closest('label') || c) : c, kind, text: norm(t) });
  }
  // a chosen option is better than a list of options; visible text before hidden
  const kindRank = { text: 0, control: 0, option: 1 };
  const pen = c => kindRank[c.kind] + (c.el.closest('h1, .page-header__title, .page-header h1, .breadcrumb') ? 2 : 0);
  valueCands.sort((a, b) => pen(a) - pen(b));
  if (job.kind === 'src') {
    const strong = cands.filter(c => c.score >= 0.75), weak = cands.filter(c => c.score < 0.75);
    const ctl = valueCands.filter(c => c.kind !== 'text'), txt = valueCands.filter(c => c.kind === 'text');
    cands.length = 0; cands.push(...strong, ...ctl, ...weak, ...txt);
  } else cands.push(...valueCands);
  const isv = e => e.checkVisibility() && e.getBoundingClientRect().height > 2;
  const h1 = c => c.el.closest('h1, .page-header__title, .breadcrumb') ? 1 : 0;
  if (job.kind !== 'src') cands.sort((a, b) => (h1(a) - h1(b)) || ((isv(b.el) ? 1 : 0) - (isv(a.el) ? 1 : 0)));
  window.__kt = { cands };
  return cands.length;
}

function revealAndMark(i) {
  const { cands } = window.__kt;
  const c = cands[i];
  if (!c) return { ok: false };
  const vis = e => { if (!e || !e.checkVisibility || !e.checkVisibility({ checkVisibilityCSS: true })) return false; const r = e.getBoundingClientRect(); return r.width > 2 && r.height > 2; };
  const steps = [];
  const label = r => (r.getAttribute('aria-label') || (r.id && document.querySelector('label[for="' + CSS.escape(r.id) + '"]')?.textContent) || '').replace(/\s+/g, ' ').trim();
  if (!vis(c.el)) {
    for (let e = c.el; e; e = e.parentElement) if (e.tagName === 'DETAILS' && !e.open && !e.classList.contains('helpbox')) { e.open = true; const s = e.querySelector(':scope > summary'); steps.push({ t: 'expand', l: s ? s.textContent.replace(/\s+/g, ' ').trim().slice(0, 60) : '' }); }
  }
  if (!vis(c.el)) {
    // record view: .variants > .variant.v-<id>, shown when #<id> is the target
    const v = c.el.closest('.variant');
    const m = v && /(?:^| )v-(\S+)/.exec(v.className);
    if (m) { location.hash = m[1]; steps.push({ t: 'record', l: m[1] }); }
  }
  if (!vis(c.el)) {
    // pop-up or record view opened by #id
    for (let e = c.el; e && e !== document.body; e = e.parentElement) {
      if (!e.id || e.id === 'main' || e.id === 'top' || e.tagName === 'MAIN') continue;
      if (document.querySelector('a[href="#' + CSS.escape(e.id) + '"]') || e.matches('.modal, dialog, [role="dialog"], .va, .sheet, .drawer')) {
        location.hash = e.id;
        if (e.tagName === 'DIALOG' && !e.open) { try { e.showModal(); } catch { /* */ } }
        const h = e.querySelector('h1, h2, h3, .modal__title');
        steps.push({ t: 'popup', id: e.id, l: h ? h.textContent.replace(/\s+/g, ' ').trim().slice(0, 70) : e.id });
        break;
      }
    }
  }
  // radio tabs (also nested): only groups whose radios share an ancestor with the value, outermost first
  if (!vis(c.el)) {
    const groups = new Map();
    for (const r of document.querySelectorAll('input[type="radio"]')) { if (r.name) { if (!groups.has(r.name)) groups.set(r.name, []); groups.get(r.name).push(r); } }
    const rel = [];
    for (const [, rs] of groups) {
      if (rs.length < 2) continue;
      let anc = rs[0].parentElement;
      while (anc && !rs.every(r => anc.contains(r))) anc = anc.parentElement;
      if (anc && anc.contains(c.el)) { let d = 0; for (let e = anc; e; e = e.parentElement) d++; rel.push({ rs, d }); }
    }
    rel.sort((x, y) => x.d - y.d);
    const dist = () => { let k = 0; for (let e = c.el; e; e = e.parentElement, k++) if (vis(e)) return k; return 999; };
    for (const { rs } of rel.slice(0, 6)) {
      if (vis(c.el)) break;
      const orig = rs.find(r => r.checked);
      let best = orig, bd = dist();
      for (const r of rs.slice(0, 30)) { r.checked = true; const d = dist(); if (d < bd) { bd = d; best = r; } if (d === 0) break; }
      if (best) best.checked = true; else rs.forEach(r => (r.checked = false));
      if (best && best !== orig) steps.push({ t: 'tab', l: label(best) });
    }
  }
  // checkbox panels (Add / Filter / More)
  if (!vis(c.el)) {
    for (const cb of document.querySelectorAll('input[type="checkbox"][id]')) {
      if (cb.id === 'nav-toggle') continue;
      const l = document.querySelector('label[for="' + CSS.escape(cb.id) + '"]');
      if (!l) continue;
      cb.checked = !cb.checked;
      if (vis(c.el)) { steps.push({ t: 'panel', l: l.textContent.replace(/\s+/g, ' ').trim().slice(0, 50) }); break; }
      cb.checked = !cb.checked;
    }
  }
  if (!vis(c.el)) return { ok: false };
  if (c.kind === 'option' && c.el.tagName === 'SELECT') { const o = [...c.el.options].find(o => o.textContent.replace(/\s+/g, ' ').trim() === c.text); if (o) { c.el.value = o.value; steps.push({ t: 'option' }); } }
  window.__kt.cur = { c, steps };
  return { ok: true, steps };
}

function markCur() {
  const { c, steps } = window.__kt.cur;
  const vis = e => e && e.checkVisibility({ checkVisibilityCSS: true }) && e.getBoundingClientRect().height > 2;
  // what to ring
  let tgt = c.el;
  if (c.kind === 'label') {
    const f = c.el.closest('.fl, .field, .fg, .form-field, .frow, .f, .sw, .check, tr, li');
    if (f && f.getBoundingClientRect().height < 220 && f.getBoundingClientRect().width < 1100) tgt = f;
    else if (c.el.htmlFor) { const ctl = document.getElementById(c.el.htmlFor); if (ctl && vis(ctl)) tgt = [c.el, ctl]; }
  }
  const one = Array.isArray(tgt) ? tgt[0] : tgt;
  // already scrolled into view before this call
  const rects = c.range ? [c.range.getBoundingClientRect()] : (Array.isArray(tgt) ? tgt : [tgt]).map(e => e.getBoundingClientRect());
  let x1 = Math.min(...rects.map(r => r.left)), y1 = Math.min(...rects.map(r => r.top)), x2 = Math.max(...rects.map(r => r.right)), y2 = Math.max(...rects.map(r => r.bottom));
  if (x2 - x1 < 2 || y2 - y1 < 2) return { ok: false };
  const pad = 5;
  const ring = document.createElement('div');
  ring.id = '__ktring';
  Object.assign(ring.style, { position: 'fixed', left: (x1 - pad) + 'px', top: (y1 - pad) + 'px', width: (x2 - x1 + pad * 2) + 'px', height: (y2 - y1 + pad * 2) + 'px', border: '3px solid #E5484D', borderRadius: '9px', boxShadow: '0 0 0 5px rgba(229,72,77,.16)', zIndex: 2147483647, pointerEvents: 'none', boxSizing: 'border-box' });
  document.body.appendChild(ring);
  // section heading near the value (helps the reader find it)
  let where = '';
  for (let e = (c.range ? c.range.startContainer.parentElement : one); e && e !== document.body && !where; e = e.parentElement) {
    const h = e.querySelector(':scope > h2, :scope > h3, :scope > header h2, :scope > header h3, :scope > .card__title, :scope > legend');
    if (h && h.checkVisibility()) where = h.textContent.replace(/\s+/g, ' ').trim().slice(0, 70);
  }
  const vv = window.visualViewport;
  return { ok: true, box: { x1: x1 - pad, y1: y1 - pad, x2: x2 + pad, y2: y2 + pad }, sx: vv.pageLeft, sy: vv.pageTop, vw: innerWidth, vh: innerHeight, steps, where, kind: c.kind, text: c.text.slice(0, 120), title: document.title.split(' · ')[0] };
}

// ---------- Chrome + server ----------
const sleep = ms => new Promise(r => setTimeout(r, ms));
const CHROME = process.env.CHROME_PATH || 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const PORT = 9800 + Math.floor(Math.random() * 90);
const SPORT = 5600 + Math.floor(Math.random() * 40);
const server = spawn(process.execPath, [path.join(ROOT, 'tools/fast-serve.mjs'), String(SPORT)], { stdio: 'ignore' });
const prof = path.join(HERE, '.chrome-profile-' + PORT);
const chrome = spawn(CHROME, ['--headless=new', `--remote-debugging-port=${PORT}`, `--user-data-dir=${prof}`, '--no-first-run', '--hide-scrollbars', '--disable-gpu', '--force-device-scale-factor=1', 'about:blank'], { stdio: 'ignore' });
let ws, id = 0; const pending = new Map(); const listeners = [];
const send = (method, params = {}, sessionId, timeout = 60000) => new Promise((res, rej) => {
  const i = ++id;
  const t = setTimeout(() => { pending.delete(i); rej(new Error('timeout ' + method)); }, timeout);
  pending.set(i, m => { clearTimeout(t); m.error ? rej(new Error(method + ': ' + m.error.message)) : res(m.result); });
  ws.send(JSON.stringify({ id: i, method, params, sessionId }));
});
async function connect() {
  for (let k = 0; k < 60; k++) {
    try { const v = await (await fetch(`http://127.0.0.1:${PORT}/json/version`)).json(); ws = new WebSocket(v.webSocketDebuggerUrl); break; } catch { await sleep(250); }
  }
  await new Promise(r => ws.addEventListener('open', r));
  ws.addEventListener('message', ev => { const m = JSON.parse(ev.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } else listeners.slice().forEach(l => l(m)); });
}
class Tab {
  async open() {
    const { targetId } = await send('Target.createTarget', { url: 'about:blank' });
    this.targetId = targetId;
    this.sid = (await send('Target.attachToTarget', { targetId, flatten: true })).sessionId;
    await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false }, this.sid);
    await send('Page.enable', {}, this.sid);
    await send('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-reduced-motion', value: 'reduce' }] }, this.sid);
  }
  async goto(url) {
    const loaded = new Promise(r => { const l = m => { if (m.sessionId === this.sid && m.method === 'Page.loadEventFired') { listeners.splice(listeners.indexOf(l), 1); r(); } }; listeners.push(l); setTimeout(r, 40000); });
    await send('Page.navigate', { url: 'about:blank' }, this.sid); await sleep(50);
    await send('Page.navigate', { url }, this.sid);
    await loaded; for (let q = 0; q < 40; q++) { try { if (await this.ev("document.readyState === 'complete' && !!document.body")) break; } catch { /* */ } await sleep(250); } await sleep(500);
  }
  async ev(expr) {
    let r;
    try { r = await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true }, this.sid, 70000); }
    catch (e) { try { await send('Runtime.terminateExecution', {}, this.sid, 5000); } catch { /* */ } throw e; }
    if (r.exceptionDetails) throw new Error('eval: ' + (r.exceptionDetails.exception?.description || r.exceptionDetails.text));
    return r.result?.value;
  }
  async close() { try { await send('Target.closeTarget', { targetId: this.targetId }); } catch { /* */ } }
}

async function doJob(tab, job) {
  const base = `http://127.0.0.1:${SPORT}`;
  for (const u of job.urls) {
    await tab.goto(base + u);
    const n = await tab.ev(`(${finder})(${JSON.stringify(job)})`);
    for (let i = 0; i < Math.min(n, 14); i++) {
      if (i) { await tab.goto(base + u); await tab.ev(`(${finder})(${JSON.stringify(job)})`); }
      const r0 = await tab.ev(`(${revealAndMark})(${i})`);
      if (!r0 || !r0.ok) continue;
      await sleep(r0.steps.length ? 800 : 150);
      await tab.ev(`(() => { const { c } = window.__kt.cur; (c.range ? c.range.startContainer.parentElement : c.el).scrollIntoView({ block: 'center', inline: 'center', behavior: 'instant' }); return 1; })()`);
      await sleep(400);
      const r = await tab.ev(`(${markCur})()`);
      if (!r || !r.ok) continue;
      await sleep(120);
      // re-measure after smooth scroll / pop-up animation
      const b = r.box;
      const bw = b.x2 - b.x1, bh = b.y2 - b.y1;
      const cw = Math.min(r.vw, Math.max(bw + 260, 820)), ch = Math.min(r.vh, Math.max(bh + 170, 330));
      let cx = Math.max(0, Math.min(r.vw - cw, (b.x1 + b.x2) / 2 - cw / 2));
      let cy = Math.max(0, Math.min(r.vh - ch, (b.y1 + b.y2) / 2 - ch / 2));
      const shot = await send('Page.captureScreenshot', { format: 'jpeg', quality: 82, clip: { x: cx + r.sx, y: cy + r.sy, width: cw, height: ch, scale: 1 } }, tab.sid);
      const file = path.join(IMG, job.id + '.jpg');
      fs.writeFileSync(file, Buffer.from(shot.data, 'base64'));
      return { ok: true, url: u, img: 'img/' + job.id + '.jpg', w: Math.round(cw), h: Math.round(ch), steps: r.steps, where: r.where, kind: r.kind, text: r.text, title: r.title, cand: i };
    }
  }
  return { ok: false };
}

let saveT = 0;
const save = () => { fs.writeFileSync(RES, JSON.stringify(results, null, 1)); };
await connect();
let k = 0;
async function worker() {
  const tab = new Tab(); await tab.open();
  while (k < todo.length) {
    const job = todo[k++];
    try { results[job.id] = await doJob(tab, job); }
    catch (e) { results[job.id] = { ok: false, err: String(e.message || e).slice(0, 200) }; try { await tab.close(); } catch { /* */ } await tab.open(); }
    const r = results[job.id];
    console.log(String(k).padStart(4), r.ok ? 'ok  ' : 'MISS', job.id, r.ok ? (r.steps || []).map(s => s.t + ':' + (s.l || '')).join(' > ') : (r.err || ''));
    if (Date.now() - saveT > 5000) { save(); saveT = Date.now(); }
  }
  await tab.close();
}
await Promise.all(Array.from({ length: CONC }, worker));
save();
const all = Object.values(results);
console.log('done:', all.filter(r => r.ok).length, 'ok,', all.filter(r => !r.ok).length, 'missed');
try { chrome.kill(); } catch { /* */ }
try { server.kill(); } catch { /* */ }
process.exit(0);
