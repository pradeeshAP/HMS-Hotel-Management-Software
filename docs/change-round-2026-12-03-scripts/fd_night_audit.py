"""Night audit items.
274 – Night Audit Console (FD-21): a clear message 'N checks remaining' listing what still blocks the audit.
286 – reports are generated at 03:00 (ready by about 02:58); the business date changes only after the night audit – if it is
      still not done at 11:00 the screens keep the previous day and warn. Settings in FDS-20, shown on FD-21.
287 – Business Report (FD-37) gets a 'Night audit history' tab (night-audit.html) with every audit, its times and report pack.
Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

I = lambda n, w=16: '<svg class="icon" width="%d" height="%d" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#%s"/></svg>' % (w, w, n)

# ---------- FDS-20 settings (286) ----------
S = 'front-desk-setup/fds-20-night-audit-settings/index.html'
s = rd(S)
NL = '\r\n' if '\r\n' in s else '\n'
if 'name="reports_at"' not in s:
    anchor = '                  <span class="field__hint">Before this the console is read-only</span>' + NL + '                </div>'
    assert anchor in s
    add = NL.join([
        '                <div class="field" data-fw="s">',
        '                  <label class="field__label" for="f62r">Reports generated at</label>',
        '                  <input class="field__input num" id="f62r" type="time" value="03:00" name="reports_at">',
        '                  <span class="field__hint">The audit finishes before this (about 02:58) and the report pack is issued</span>',
        '                </div>',
        '                <div class="field" data-fw="s">',
        '                  <label class="field__label" for="f62w">Warn if the audit is not done by</label>',
        '                  <input class="field__input num" id="f62w" type="time" value="11:00" name="late_warn">',
        '                  <span class="field__hint">Until the audit runs, every screen keeps the previous business date</span>',
        '                </div>',
        '                <div class="field field--toggle">',
        '                  <label class="sw" for="f62d"><input id="f62d" type="checkbox" role="switch" checked disabled><span class="sw__track"></span>The business date changes only when the night audit is finished</label>',
        '                  <span class="field__hint">Always on – the computer clock never moves the business date</span>',
        '                </div>'])
    s = s.replace(anchor, anchor + NL + add, 1)
    wr(S, s)
    print('FDS-20 report time + business date rule')

# ---------- FD-21 console (274, 286) ----------
P = 'front-desk/fd-21-night-audit-console/index.html'
s = rd(P)
if 'na-remain' not in s:
    old = re.search(r'<div class="s-note na-note na-note--ok">\s*<svg[^>]*>.*?</svg>\s*<span>\s*<strong>Step 1 – Start:</strong> All clear.</span>\s*</div>', s, re.S)
    items = [('step-02-checkout.html', 'Checkout', '8 guests due out not checked out'),
             ('step-04-expected-arrivals.html', 'Expected arrivals', '16 arrivals not checked in'),
             ('step-08-open-paymasters.html', 'Open paymasters', '1 house account with a balance'),
             ('step-09-cashiers-card-batch.html', 'Cashiers &amp; card batch', '1 open shift, 1 card batch'),
             ('#fd21-pos', 'Open checks in the outlets', '5 POS checks open')]
    lis = ''.join('<li><a class="fd-link" href="%s">%s</a> – %s</li>' % (h, t, d) for h, t, d in items)
    note = ('<div class="fd-banner fd-banner--warn cc-banner na-remain" role="status">' + I('alert', 20) +
            '<div class="fd-banner__t"><strong>5 checks remaining before the night audit can run</strong>'
            '<ol class="na-remain__l">' + lis + '</ol>'
            '<span class="field__hint">Reports are generated at 03:00 (ready by about 02:58). The business date stays <b>Thu 22 Oct 2026</b> until the audit is finished – '
            'if it is still not done at 11:00 every screen keeps showing the previous day and warns (Night Audit Settings, '
            '<a class="fd-link" href="/front-desk-setup/fds-20-night-audit-settings/" data-leads-to="FDS-20">FDS-20</a>).</span></div></div>')
    if old:
        s = s.replace(old.group(0), note + '\n          ' + old.group(0), 1)
    else:
        i = s.index('</header>', s.index('<main')) + len('</header>')
        s = s[:i] + note + s[i:]
    wr(P, s)
    c = 'front-desk/fd-21-night-audit-console/fd-21-night-audit-console.css'
    t = rd(c)
    if '.na-remain' not in t:
        wr(c, t + '\n/* 2026-12-03 (client 274 / 286): checks remaining, report time, business date rule */\n'
               '.na-remain { margin-bottom: 12px; }\n.na-remain__l { margin: 6px 0; padding-left: 20px; display: grid; gap: 2px; }\n')
    print('FD-21 checks remaining')

# ---------- FD-37 Business Report: Night audit history tab (287) ----------
D = 'front-desk/fd-37-account-posting/'
TAB = ('              <a href="/front-desk/fd-37-account-posting/night-audit.html" data-leads-to="FD-37-4">Night audit history<span class="ltabs__n">7</span>\n'
       '              </a>\n')
if not os.path.exists(os.path.join(rd.__globals__['ROOT'], D + 'night-audit.html')):
    h = rd(D + 'history.html')
    src = rd('front-desk/fd-21-night-audit-console/history.html')
    a = src.index('<table', src.index('Audit history'))
    b = src.index('</table>', a)
    rows = re.findall(r'<tr\b.*?</tr>', src[a:b], re.S)[1:]
    body = ''
    for r in rows:
        end = re.search(r'→ \d+ \w+ (\d\d):(\d\d)', r)
        ready = '02:58' if not end else ('%s:%s' % end.groups())
        r = re.sub(r'(<td class="dt__td nw" data-label="Duration"[^>]*>[^<]*</td>)',
                   lambda m: m.group(1) + '<td class="dt__td nw" data-label="Reports issued" data-w2>03:00<span class="fd-sub">ready %s</span></td>' % ready, r, count=1)
        body += r
    tbl = ('<div class="pgw">\n            <div class="s-scroll" data-code="FD-37-4">\n'
           '              <table class="dt__table dt--hug" data-code="FD-37-4-table" data-nosort data-mc>\n'
           '                <caption class="sr-only">Night audit history</caption>\n'
           '                <thead><tr><th scope="col">Business date</th><th scope="col">Auditor</th><th scope="col">Start → end</th><th scope="col">Duration</th>'
           '<th scope="col">Reports issued</th><th scope="col">Result</th><th scope="col"><span class="sr-only">Actions</span></th></tr></thead>\n'
           '                <tbody>' + body + '</tbody>\n              </table>\n            </div>\n          </div>\n'
           '          <p class="field__hint">Every night audit with its auditor, times and report pack. The business date moves on only when an audit finishes; '
           'the full console history and downloads for any dates are in <a class="fd-link" href="/front-desk/fd-21-night-audit-console/history.html" data-leads-to="FD-21">Night Audit Console → history</a>.</p>\n')
    m0 = h.index('<main')
    nav_end = h.index('</nav>', h.index('class="ltabs"', m0)) + len('</nav>')
    p0 = h.index('<div class="pgw">', nav_end)
    d = 0
    for q in re.finditer(r'<div\b|</div>', h[p0:]):
        d += 1 if q.group(0) != '</div>' else -1
        if d == 0:
            p1 = p0 + q.end()
            break
    h = h[:p0] + tbl + h[p1:]
    h = h.replace('href="/front-desk/fd-37-account-posting/history.html" aria-current="page"', 'href="/front-desk/fd-37-account-posting/history.html"', 1)
    h = re.sub(r'(<a href="/front-desk/fd-37-account-posting/history.html")\s+aria-current="page"', r'\1', h, count=1)
    wr(D + 'night-audit.html', h)
    print('FD-37 night-audit.html written')
for f in ('index.html', 'errors.html', 'history.html', 'night-audit.html'):
    h = rd(D + f)
    if 'night-audit.html" ' not in h[h.index('class="ltabs"'):h.index('</nav>', h.index('class="ltabs"'))]:
        i = h.index('</div>', h.index('class="ltabs__list"'))
        h = h[:i] + TAB + '            ' + h[i:]
    lst = h.index('class="ltabs__list"')
    end = h.index('</div>', lst)
    seg = h[lst:end]
    seg2 = seg.replace(' aria-current="page"', '')
    want = {'index.html': 'fd-37-account-posting/"', 'errors.html': 'errors.html"', 'history.html': 'history.html"', 'night-audit.html': 'night-audit.html"'}[f]
    seg2 = seg2.replace(want, want + ' aria-current="page"', 1)
    h = h[:lst] + seg2 + h[end:]
    wr(D + f, h)
print('FD-37 tabs', [rd(D + f).count('night-audit.html"') for f in ('index.html', 'errors.html', 'history.html', 'night-audit.html')])
