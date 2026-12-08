// tools/theme-audit.mjs – checks the horizontal menu and the Theme Studio in headless Chrome (Node 22+, no packages).
//   node tools/theme-audit.mjs menus http://127.0.0.1:5501 1025x768,1280x720,1440x900
//        opens every mega-menu panel at every size: bar fits, panel inside the window, nothing clipped, links reachable
//   node tools/theme-audit.mjs pages http://127.0.0.1:5501 pages.txt 1280x720,1440x900 [concurrency]
//        loads each page (one URL path per line) with ?menu=horizontal: no sideways scroll, content clear of both bars,
//        sticky parts not hidden under the bars after scrolling
//   node tools/theme-audit.mjs themes http://127.0.0.1:5501 pages.txt 1440x900
//        applies every colour preset on each page (vertical + horizontal): console errors, unreadable button text
import { spawn } from 'node:child_process';
import fs from 'node:fs';

const [mode, base, arg3, arg4, arg5] = process.argv.slice(2); // shot mode: arg5 = output file
const PORT = Number(process.env.AUDIT_PORT || 9341); // use another port to run two audits at the same time
const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', [
  '--headless=new', '--disable-gpu', `--remote-debugging-port=${PORT}`, '--user-data-dir=' + process.env.TEMP + '/aviv-theme-audit-' + PORT, '--no-first-run', 'about:blank'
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

const SESSION = JSON.stringify({ id: 'u-admin', name: 'Anita Mohan', role: 'Administrator', roleId: 'admin', realRoleId: 'admin', permissions: ['*'], propertyId: 'aviv-kochi', signedInAt: new Date().toISOString() });
async function open(url, [w, h]) {
  const { result: { targetId } } = await send('Target.createTarget', { url: 'about:blank' });
  const { result: { sessionId } } = await send('Target.attachToTarget', { targetId, flatten: true });
  await send('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: 1, mobile: false }, sessionId);
  await send('Page.enable', {}, sessionId);
  await send('Page.bringToFront', {}, sessionId);
  await send('Runtime.enable', {}, sessionId);
  await send('Network.enable', {}, sessionId);
  await send('Network.setCacheDisabled', { cacheDisabled: true }, sessionId);
  const errors = [];
  const l = m => {
    if (m.sessionId !== sessionId) return;
    if (m.method === 'Runtime.exceptionThrown') errors.push(m.params.exceptionDetails.exception?.description?.split('\n')[0] || m.params.exceptionDetails.text);
    if (m.method === 'Runtime.consoleAPICalled' && m.params.type === 'error') errors.push('console.error ' + (m.params.args[0]?.value ?? ''));
  };
  listeners.push(l);
  const loaded = new Promise(r => { const f = m => { if (m.sessionId === sessionId && m.method === 'Page.loadEventFired') { listeners.splice(listeners.indexOf(f), 1); r(); } }; listeners.push(f); setTimeout(r, 9000); });
  if (/\/(common\/cm-02|setup\/rss-01|dev-tools)/.test(url)) {
    // the JavaScript screens need a signed-in session (kept in sessionStorage of the tab)
    await send('Page.navigate', { url: new URL(url).origin + '/common/cm-01-login/' }, sessionId);
    await sleep(900);
    await send('Runtime.evaluate', { expression: `sessionStorage.setItem('avivpms.session', JSON.stringify(Object.assign(${SESSION}, { lastActive: Date.now() })))` }, sessionId);
  }
  await send('Page.navigate', { url }, sessionId);
  await loaded; await sleep(1200);
  return {
    sessionId,
    errors,
    ev: async expr => (await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true }, sessionId)).result?.result?.value,
    shot: async file => { const r = await send('Page.captureScreenshot', { format: 'png', fromSurface: true, captureBeyondViewport: false }, sessionId); fs.writeFileSync(file, Buffer.from(r.result.data, 'base64')); },
    close: () => send('Target.closeTarget', { targetId })
  };
}
const sizesOf = s => s.split(',').map(x => x.split('x').map(Number));
const problems = [];
const bad = (...a) => { problems.push(a.join(' ')); };

/* ───────── menus ───────── */
const MENU_PAGE = '/reservation/rs-01-reservation-dashboard/?menu=horizontal';
const MENUS = `(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const vw = document.documentElement.clientWidth, vh = innerHeight, out = [];
  const bar = document.querySelector('.hnav'); if (!bar) return { fatal: 'no .hnav' };
  const br = bar.getBoundingClientRect();
  const tabs = [...document.querySelectorAll('.hnav__tab')];
  const end = document.querySelector('.hnav__end').getBoundingClientRect();
  const brand = document.querySelector('.hnav__brand').getBoundingClientRect();
  const last = tabs[tabs.length - 1].getBoundingClientRect(), first = tabs[0].getBoundingClientRect();
  if (last.right > end.left - 4) out.push('tabs run into the right-hand buttons by ' + Math.round(last.right - end.left + 4) + 'px');
  if (first.left < brand.right) out.push('tabs overlap the brand');
  if (end.right > vw) out.push('right-hand buttons beyond the window');
  tabs.forEach(t => { const r = t.getBoundingClientRect(); if (r.top < br.top - 1 || r.bottom > br.bottom + 1) out.push('tab ' + t.textContent.trim() + ' sticks out of the bar'); });
  const topbar = document.querySelector('.topbar').getBoundingClientRect();
  if (Math.abs(topbar.top - br.bottom) > 1) out.push('top bar not directly under the menu: ' + topbar.top + ' vs ' + br.bottom);
  const labels = [];
  for (const t of tabs) {
    t.click(); await sleep(260);
    const p = document.getElementById(t.getAttribute('aria-controls'));
    if (!p || p.hidden) { out.push('panel of ' + t.textContent.trim() + ' did not open'); continue; }
    const r = p.getBoundingClientRect(), tr = t.getBoundingClientRect(), name = t.textContent.trim();
    if (r.left < 0) out.push(name + ': panel starts left of the window (' + Math.round(r.left) + ')');
    if (r.right > vw + 0.5) out.push(name + ': panel sticks out right by ' + Math.round(r.right - vw));
    if (r.top < br.bottom - 0.5) out.push(name + ': panel overlaps the bar');
    if (r.bottom > vh + 0.5) out.push(name + ': panel runs below the window by ' + Math.round(r.bottom - vh));
    if (tr.left + tr.width / 2 < r.left || tr.left + tr.width / 2 > r.right) out.push(name + ': panel is not under its tab');
    const sc = p.querySelector('.hp__scroll');
    const scrolls = sc.scrollHeight > sc.clientHeight + 1;
    // every link must be reachable: either visible or inside the scrolling area
    const links = [...p.querySelectorAll('.hp__link')];
    let clipped = 0, ell = 0, hiddenX = 0;
    const cr = p.getBoundingClientRect();
    for (const a of links) {
      const lr = a.getBoundingClientRect();
      if (lr.right > cr.right + 1 || lr.left < cr.left - 1) hiddenX++;
      const span = a.lastElementChild; if (span && span.scrollWidth > span.clientWidth + 1) ell++;
    }
    if (hiddenX) out.push(name + ': ' + hiddenX + ' links beyond the panel sides');
    if (ell) out.push(name + ': ' + ell + ' link labels cut off');
    const rail = p.querySelector('.hp__rail').getBoundingClientRect();
    if (rail.height < 100) out.push(name + ': rail collapsed');
    labels.push(name + ' [' + links.length + ' links, ' + Math.round(r.width) + 'x' + Math.round(r.height) + (scrolls ? ', scrolls' : '') + ']');
    // the notch under the tab and the panel are in front of the page, not behind the top bar
    const probe = document.elementFromPoint(Math.min(vw - 2, r.left + 30), r.top + 30);
    if (!probe || !p.contains(probe)) out.push(name + ': something covers the panel (' + (probe && probe.className) + ')');
    // hover-switch: panel must close when the same tab is clicked again
    t.click(); await sleep(60);
    if (!p.hidden) out.push(name + ': second click did not close the panel');
  }
  return { vw, vh, out, labels };
})()`;

if (mode === 'studio') {
  // functional test of the Theme Studio: presets, custom colours, layout switch, saving and restoring after a reload
  const pg = await open(base + '/reservation/rs-01-reservation-dashboard/', sizesOf(arg3 || '1440x900')[0]);
  const T = async js => pg.ev(`(async () => { const sleep = ms => new Promise(r => setTimeout(r, ms)); ${js} })()`);
  const v = k => `getComputedStyle(document.documentElement).getPropertyValue('${k}').trim()`;
  const expect = (name, cond, extra = '') => { if (!cond) bad('studio:', name, extra); else console.log('ok  ', name); };
  await T(`localStorage.removeItem('avivpms.theme'); location.reload(); await sleep(50);`);
  await sleep(1500);
  expect('handle exists', await T(`return !!document.querySelector('.zt-handle')`));
  await T(`document.querySelector('.zt-handle').click(); await sleep(400);`);
  expect('panel opens', await T(`return !document.querySelector('.zt-panel').hidden && document.querySelector('.zt-panel').classList.contains('is-in')`));
  const inl = k => `document.documentElement.style.getPropertyValue('${k}')`;
  expect('default has no overrides', await T(`return ${inl('--em-600')} === ''`), 'em-600 set');
  await T(`document.querySelector('[data-preset="midnight"]').click(); await sleep(100);`);
  const em600 = await T(`return ${v('--em-600')}`);
  expect('preset sets --em-600', /^#[0-9a-f]{6}$/.test(em600), em600);
  expect('preset sets --deep and --gold', await T(`return /^#/.test(${v('--deep')}) && /^#/.test(${v('--gold')})`));
  expect('saved to localStorage', await T(`return JSON.parse(localStorage.getItem('avivpms.theme')).preset === 'midnight'`));
  await T(`document.querySelector('[data-menu="horizontal"]').click(); await sleep(300);`);
  expect('horizontal on <html>', await T(`return document.documentElement.dataset.menu === 'horizontal'`));
  expect('horizontal bar visible', await T(`return getComputedStyle(document.querySelector('.hnroot')).display === 'block' && getComputedStyle(document.querySelector('.sidebar')).display === 'none'`));
  await T(`document.querySelector('[data-nav="light"]').click(); document.querySelector('[data-radius="round"]').click(); await sleep(100);`);
  expect('light nav + round corners', await T(`return document.documentElement.dataset.nav === 'light' && ${v('--r-lg')} === '20px'`));
  // light menu switches the banners to light, dark menu back to dark
  await T(`document.querySelector('[data-nav="tint"]').click(); await sleep(100);`);
  expect('Light menu sets light surfaces', await T(`return document.documentElement.dataset.surf === 'light' && document.documentElement.dataset.nav === 'tint'`));
  await T(`document.querySelector('[data-surf="dark"]').click(); await sleep(100);`);
  expect('banners can be set dark separately', await T(`return document.documentElement.dataset.surf === 'dark' && document.documentElement.dataset.nav === 'tint'`));
  await T(`document.querySelector('[data-nav="light"]').click(); await sleep(100);`);
  // custom colour through the hex field
  await T(`const h = document.querySelector('.zt-hex'); h.focus(); h.value = '#b45309'; h.dispatchEvent(new Event('input', {bubbles: true})); await sleep(100);`);
  expect('hex field sets a custom theme', await T(`return JSON.parse(localStorage.getItem('avivpms.theme')).preset === 'custom' && JSON.parse(localStorage.getItem('avivpms.theme')).primary === '#b45309'`));
  // accent tab + quick swatch
  await T(`document.querySelector('[data-target="accent"]').click(); await sleep(60); document.querySelector('.zt-sw').click(); await sleep(100);`);
  expect('accent swatch applies', await T(`return /^#[0-9a-f]{6}$/.test(${v('--br-500')})`));
  // pale colour must still give readable buttons
  await T(`document.querySelector('[data-target="primary"]').click(); const h = document.querySelector('.zt-hex'); h.value = '#ffe680'; h.dispatchEvent(new Event('input', {bubbles: true})); await sleep(100);`);
  const info = await T(`return document.querySelector('[data-zt="contrast"]').textContent`);
  expect('pale yellow stays readable', (parseFloat((info.match(/([0-9.]+):1/) || [])[1]) >= 4.5), info);
  // restore after reload: the boot script must apply it before anything is drawn
  await T(`location.reload();`); await sleep(1800);
  expect('theme survives reload', await T(`return document.documentElement.dataset.menu === 'horizontal' && ${inl('--em-600')} !== '' && document.documentElement.dataset.nav === 'light'`));
  expect('menu built after reload', await T(`return document.querySelectorAll('.hnav__tab').length === 9`));
  // keyboard: Alt+Shift+T toggles the studio, Escape closes it
  await T(`document.dispatchEvent(new KeyboardEvent('keydown', {key: 't', code: 'KeyT', altKey: true, bubbles: true})); await sleep(400);`);
  expect('Alt+T opens the studio', await T(`return document.querySelector('.zt-panel').classList.contains('is-in')`));
  await T(`document.dispatchEvent(new KeyboardEvent('keydown', {key: 'Escape', bubbles: true})); await sleep(400);`);
  expect('Escape closes the studio', await T(`return document.querySelector('.zt-panel').hidden`));
  // jump finder
  await T(`document.dispatchEvent(new KeyboardEvent('keydown', {key: '/', ctrlKey: true, bubbles: true})); await sleep(200);`);
  expect('Ctrl+/ opens the finder', await T(`return !document.querySelector('.zf').hidden`));
  await T(`const i = document.querySelector('.zf input'); i.value = 'room board'; i.dispatchEvent(new Event('input', {bubbles: true})); await sleep(100);`);
  expect('finder finds Room Board', await T(`return document.querySelector('.zf__list li b').textContent === 'Room Board'`));
  await T(`document.dispatchEvent(new KeyboardEvent('keydown', {key: 'Escape', bubbles: true}));`);
  // reset
  await T(`document.querySelector('.zt-handle').click(); await sleep(400); document.querySelector('[data-zt="reset"]').click(); await sleep(100);`);
  expect('reset removes colour overrides', await T(`return ${inl('--em-600')} === '' && ${inl('--deep')} === ''`));
  expect('reset keeps the layout', await T(`return document.documentElement.dataset.menu === 'horizontal'`));
  pg.errors.forEach(e => bad('JS error:', e));
  await pg.close();
}

if (mode === 'dark') {
  // node tools/theme-audit.mjs dark <base> pages.txt <WxH> <concurrency>  – lists the outermost dark blocks (hero cards, banners) per class (tools/dark-scan.js)
  const paths = fs.readFileSync(arg3, 'utf8').split(String.fromCharCode(10)).map(x => x.trim()).filter(Boolean), size = sizesOf(arg4)[0], conc = Number(arg5 || 5);
  const SCAN = fs.readFileSync(new URL('./dark-scan.js', import.meta.url), 'utf8');
  const agg = {};
  let next = 0, done = 0;
  await Promise.all(Array.from({ length: conc }, async () => {
    while (next < paths.length) {
      const p = paths[next++];
      try { const pg = await open(base + p + (process.env.DARK_QS || ''), size); const r = await pg.ev(SCAN); (r || []).forEach(k => { (agg[k] ||= { n: 0, ex: p }).n++; }); await pg.close(); } catch (e) { /* skip page */ }
      if (++done % 100 === 0) console.error('done', done, '/', paths.length);
    }
  }));
  const rows = Object.entries(agg).sort((x, y) => y[1].n - x[1].n);
  fs.writeFileSync(process.env.DARK_OUT || 'dark.json', JSON.stringify(rows, null, 1));
  console.log(rows.length, 'distinct dark blocks');
}

if (mode === 'contrast') {
  // node tools/theme-audit.mjs contrast <base> pages.txt <WxH> <concurrency>  – unreadable text (colour ~ background) per page; env CONTRAST_QS adds a query (e.g. ?surf=light&nav=tint)
  const paths = fs.readFileSync(arg3, 'utf8').split(String.fromCharCode(10)).map(x => x.trim()).filter(Boolean), size = sizesOf(arg4)[0], conc = Number(arg5 || 5);
  const SCAN = fs.readFileSync(new URL('./contrast-scan.js', import.meta.url), 'utf8');
  const agg = {};
  let next = 0, done = 0;
  await Promise.all(Array.from({ length: conc }, async () => {
    while (next < paths.length) {
      const p = paths[next++];
      try { const pg = await open(base + p + (process.env.CONTRAST_QS || ''), size); const r = await pg.ev(SCAN); (r || []).forEach(k => { (agg[k] ||= { n: 0, ex: p }).n++; }); await pg.close(); } catch (e) { /* skip page */ }
      if (++done % 100 === 0) console.error('done', done, '/', paths.length);
    }
  }));
  const rows = Object.entries(agg).sort((x, y) => y[1].n - x[1].n);
  fs.writeFileSync(process.env.CONTRAST_OUT || 'contrast.json', JSON.stringify(rows, null, 1));
  console.log(rows.length, 'distinct unreadable texts');
}

if (mode === 'heroes') {
  // node tools/theme-audit.mjs heroes <base> <unused> <WxH>  – every setup-home hero x every preset x light / dark banners: lowest text contrast
  const homes = ['/setup/rss-01-setup-home-checklist/', '/front-desk-setup/fds-01-front-desk-setup-home/', '/housekeeping-setup/hks-01-housekeeping-setup-home/', '/laundry-setup/las-01-laundry-setup-home/', '/minibar-setup/mbs-01-minibar-setup-home/', '/linen-and-amenities-setup/lns-01-linen-and-amenities-setup-home/', '/lost-and-found-setup/lfs-01-lost-and-found-setup-home/', '/engineering-setup/mts-01-engineering-setup-home/', '/restaurant-pos-setup/rts-01-pos-setup-home/'];
  const presets = ['aviv', 'midnight', 'petrol', 'sage', 'olive', 'slate', 'graphite', 'espresso', 'backwater', 'rosewood', 'bordeaux', 'mulberry'];
  const SCAN = fs.readFileSync(new URL('./hero-scan.js', import.meta.url), 'utf8');
  const size = sizesOf(arg4)[0];
  const jobs = [];
  for (const h of homes) for (const p of presets) for (const surf of ['light', 'dark']) jobs.push([h, p, surf]);
  let next = 0;
  await Promise.all(Array.from({ length: 5 }, async () => {
    while (next < jobs.length) {
      const [h, p, surf] = jobs[next++];
      try {
        const pg = await open(base + h + '?preset=' + p + '&surf=' + surf + '&nav=' + (surf === 'light' ? 'tint' : 'deep'), size);
        const r = await pg.ev(SCAN);
        if (r && !r.none && r.min < Number(process.env.HERO_MIN || 3)) bad(h.split('/')[1], p, surf, 'min contrast', r.min.toFixed(2), r.low.join(' | '));
        await pg.close();
      } catch (e) { bad(h, p, surf, 'ERR'); }
    }
  }));
}

if (mode === 'eval') {
  // node tools/theme-audit.mjs eval <base> <path> <WxH> <unused> "js expression"  – prints the result as JSON
  const pg = await open(base + arg3, sizesOf(arg4)[0]);
  console.log(JSON.stringify(await pg.ev(process.argv[7]), null, 1));
  pg.errors.forEach(e => bad('JS error:', e));
  await pg.close();
}

if (mode === 'shot') {
  // node tools/theme-audit.mjs shot <base> <path> <WxH> <out.png> ["js to run first"]
  const pg = await open(base + arg3, sizesOf(arg4)[0]);
  if (process.argv[7]) { await pg.ev(process.argv[7]); await sleep(700); }
  await pg.shot(arg5);
  pg.errors.forEach(e => bad('JS error:', e));
  await pg.close();
}

if (mode === 'bar') {
  // quick sweep: does the bar fit at every width?  node tools/theme-audit.mjs bar <base> 1025-1700-25
  const [a, b, step] = arg3.split('-').map(Number);
  const pg = await open(base + MENU_PAGE, [a, 800]);
  for (let w = a; w <= b; w += step) {
    await send('Emulation.setDeviceMetricsOverride', { width: w, height: 800, deviceScaleFactor: 1, mobile: false }, pg.sessionId);
    await sleep(120);
    const r = await pg.ev(`(() => { const vw = document.documentElement.clientWidth, t = [...document.querySelectorAll('.hnav__tab')], e = document.querySelector('.hnav__end').getBoundingClientRect(), l = t[t.length-1].getBoundingClientRect(), b = document.querySelector('.hnav__brand').getBoundingClientRect(), f = t[0].getBoundingClientRect(); return { gap: Math.round(e.left - l.right), brandGap: Math.round(f.left - b.right), vw }; })()`);
    if (r.gap < 6 || r.brandGap < 0) bad(w + 'px', 'bar too tight: gap to buttons ' + r.gap + 'px, to brand ' + r.brandGap + 'px');
    else if (process.argv.includes('v')) console.log(w, 'gap', r.gap);
  }
  await pg.close();
}

if (mode === 'menus') {
  for (const size of sizesOf(arg3)) {
    const pg = await open(base + MENU_PAGE, size);
    const res = await pg.ev(MENUS);
    if (res?.fatal) bad(size.join('x'), res.fatal); else (res?.out || ['no result']).forEach(o => bad(size.join('x'), o));
    if (arg4 === 'v') console.log(size.join('x'), (res?.labels || []).join(' · '));
    pg.errors.forEach(e => bad(size.join('x'), 'JS error:', e));
    await pg.close();
  }
}

/* ───────── pages ───────── */
const PAGE_MEASURE = `(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const vw = document.documentElement.clientWidth, out = [];
  const bar = document.querySelector('.hnav'), top = document.querySelector('.topbar');
  if (!bar) return { vw, out: ['no horizontal menu on this page'], skip: true };
  const bottom = (top ? top.getBoundingClientRect().bottom : bar.getBoundingClientRect().bottom);
  if (document.documentElement.scrollWidth > vw + 1) out.push('page scrolls sideways: ' + document.documentElement.scrollWidth + ' > ' + vw);
  const main = document.querySelector('.app__content');
  if (main) { const f = main.firstElementChild; if (f && f.getBoundingClientRect().top < bottom - 1 && getComputedStyle(f).position !== 'fixed') out.push('first content block starts under the bars at ' + Math.round(f.getBoundingClientRect().top)); }
  const scrollsOf = el => { for (let p = el.parentElement; p && p !== document.documentElement; p = p.parentElement) { const o = getComputedStyle(p); if (/(auto|scroll)/.test(o.overflowY + o.overflowX)) return true; } return false; };
  window.scrollTo(0, 900); await sleep(200);
  const sy = scrollY;
  if (sy > 100) {
    for (const e of document.querySelectorAll('*')) {
      const cs = getComputedStyle(e);
      if (cs.position !== 'sticky' || e === top || e.closest('.hnroot') || e.closest('thead')) continue;
      const r = e.getBoundingClientRect();
      if (r.width < 8 || r.height < 8 || cs.visibility === 'hidden' || cs.display === 'none') continue;
      if (scrollsOf(e)) continue;
      // a sticky part is only wrong when the offset it sticks at lies under the bars (an element leaving its container is fine)
      if (cs.top === 'auto' || parseFloat(cs.top) >= bottom - 1) continue;
      if (r.top < bottom - 1 && r.bottom > 0) out.push('sticky ' + e.tagName.toLowerCase() + '.' + String(e.className).split(' ')[0] + ' hides under the bars (top ' + Math.round(r.top) + ')');
    }
  }
  const fixedTop = [...document.querySelectorAll('body *')].filter(e => { const c = getComputedStyle(e); if (c.position !== 'fixed' || e.closest('.hnroot,.zt-panel,.zt-handle,.zf') || e.hasAttribute('popover')) return false; const r = e.getBoundingClientRect(); return r.width > 40 && r.height > 20 && r.top < bottom && r.bottom > 0 && c.display !== 'none' && c.visibility !== 'hidden'; });
  fixedTop.forEach(e => out.push('fixed ' + e.tagName.toLowerCase() + '.' + String(e.className).split(' ')[0] + ' sits under the bars'));
  return { vw, out };
})()`;

if (mode === 'pages') {
  const paths = fs.readFileSync(arg3, 'utf8').split(/\r?\n/).filter(Boolean);
  const sizes = sizesOf(arg4), conc = Number(arg5 || 5), jobs = [];
  for (const s of sizes) for (const p of paths) jobs.push([p, s]);
  let next = 0, done = 0;
  await Promise.all(Array.from({ length: conc }, async () => {
    while (next < jobs.length) {
      const [p, s] = jobs[next++];
      try {
        const pg = await open(base + p + (p.includes('?') ? '&' : '?') + 'menu=horizontal', s);
        const r = await pg.ev(PAGE_MEASURE);
        (r?.out || ['no result']).forEach(o => bad(s.join('x'), p, o));
        pg.errors.forEach(e => bad(s.join('x'), p, 'JS error:', e));
        await pg.close();
      } catch (e) { bad(s.join('x'), p, 'ERR', String(e)); }
      if (++done % 100 === 0) console.error('done', done, '/', jobs.length);
    }
  }));
}

/* ───────── themes ───────── */
if (mode === 'themes') {
  const paths = fs.readFileSync(arg3, 'utf8').split(/\r?\n/).filter(Boolean);
  const size = sizesOf(arg4)[0];
  for (const p of paths) {
    for (const menu of ['vertical', 'horizontal']) {
      const pg = await open(base + p + (p.includes('?') ? '&' : '?') + 'menu=' + menu, size);
      const res = await pg.ev(`(async () => {
        const sleep = ms => new Promise(r => setTimeout(r, ms)); const out = [];
        const raw = JSON.parse(localStorage.getItem('avivpms.theme') || 'null');
        const ids = ['midnight','petrol','sage','olive','slate','graphite','espresso','backwater','rosewood','bordeaux','mulberry'];
        document.querySelector('.zt-handle').click(); await sleep(350);
        for (const id of ids) {
          document.querySelector('[data-preset="' + id + '"]').click(); await sleep(60);
          const cs = getComputedStyle(document.querySelector('.zt-hd'));
          const v = k => getComputedStyle(document.documentElement).getPropertyValue(k).trim();
          if (!v('--em-600') || !v('--deep')) out.push(id + ': variables missing');
          const info = document.querySelector('[data-zt="contrast"]').textContent;
          const m = info.match(/([0-9.]+):1/); if (m && +m[1] < 4.5) out.push(id + ': button contrast ' + m[1]);
        }
        document.querySelector('[data-preset="aviv"]').click();
        return out;
      })()`);
      (res || ['no result']).forEach(o => bad(p, menu, o));
      pg.errors.forEach(e => bad(p, menu, 'JS error:', e));
      await pg.close();
    }
  }
}

console.log(problems.length ? problems.join('\n') : 'no problems');
console.log('PROBLEMS', problems.length);
chrome.kill(); process.exit(0);
