"""Items 260, 268, 269, 271 (and 257): new screen RV-13 Channel Manager in Revenue Management.
268 – rates and rooms PMS → Channel Manager → OTAs; bookings, changes and cancellations OTA → Channel Manager → PMS
      (into the Channel Queue RS-23); three inventory modes: automatic real-time, stop automatic updates, manual
      (rooms to sell) – e.g. 50 available, 25 sent to the OTAs.
269 – the channel rates are shown as a grid like the Rate Grid (RV-06).
271 – push whenever a rate changes + periodic sync + Sync now, with a sync log.
260 – Parity (RV-09) sits under the Channel Manager (sidebar item replaced by menu.py, breadcrumb of RV-09).
257 – connection: own two-way connection, white-label channel manager as the fallback, which OTAs take restrictions.
The page is built from RV-09 (head, sidebar, shell); its sidebar is set by menu.py. Idempotent (rebuilds the page)."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr, ROOT

SRC = 'revenue-management/rv-09-rate-parity/index.html'
DIR = 'revenue-management/rv-13-channel-manager'
os.makedirs(os.path.join(ROOT, DIR), exist_ok=True)
src = rd(SRC)
I = lambda n, w=16: '<svg class="icon" width="%d" height="%d" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#%s"/></svg>' % (w, w, n)
CHEV = I('chevron-down', 20)
CR = '<svg class="icon" width="14" height="14" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#chevron-right"/></svg>'


def inr(v):
    t = str(int(v))
    if len(t) <= 3:
        return t
    h, tl = t[:-3], t[-3:]
    return re.sub(r'(\d)(?=(\d\d)+$)', r'\1,', h) + ',' + tl


DAYS = [('Thu', '22 Oct', 0), ('Fri', '23 Oct', 1), ('Sat', '24 Oct', 1), ('Sun', '25 Oct', 0), ('Mon', '26 Oct', 0), ('Tue', '27 Oct', 0), ('Wed', '28 Oct', 0)]
BASE = {'GDLX': [7999, 8799, 8799, 7999, 7999, 7999, 7499]}
OTAS = [('Booking.com', 'boo', 'Yes', 'Yes', 'Yes'), ('Agoda', 'ago', 'Yes', 'Yes', 'Yes'), ('Expedia', 'exp', 'Yes', 'Yes', 'Yes'),
        ('MakeMyTrip / Goibibo', 'mmt', 'Yes', 'Yes', 'Min stay and stop-sell only'), ('EaseMyTrip', 'emt', 'Yes', 'Yes', 'No'), ('Trip.com', 'tri', 'Yes', 'Yes', 'No')]

# ---------- header ----------
head = ('<main class="app__content" id="main" data-code="RV-13" tabindex="-1">\n'
        '          <header class="page-header">\n            <div class="page-header__top">\n              <nav class="breadcrumb" aria-label="Breadcrumb">\n                <ol>\n'
        '                  <li><a href="/common/cm-06-home-launcher/">Home</a></li><li>' + CR + '<a href="/reservation/rs-01-reservation-dashboard/">Reservations</a></li>\n'
        '                  <li>' + CR + '<a href="/revenue-management/rv-01-revenue-dashboard/">Revenue Management</a></li>\n'
        '                  <li>' + CR + '<span aria-current="page">Channel Manager</span></li>\n                </ol>\n              </nav>\n            </div>\n'
        '            <div class="page-header__row">\n              <div class="page-header__text">\n                <h1 class="page-header__title">Channel Manager</h1>\n              </div>\n'
        '              <span class="code-chip" title="Screen code">RV-13</span>\n'
        '              <div class="page-header__actions">\n'
        '<a class="btn" href="/revenue-management/rv-09-rate-parity/" data-leads-to="RV-09">' + I('arrow-left-right') + 'Parity</a>'
        '<a class="btn" href="/setup/rss-16-channel-mapping/" data-leads-to="RSS-16">' + I('link') + 'Channel mapping (RSS-16)</a>'
        '<a class="btn btn--primary" href="#cm-synced">' + I('refresh') + 'Sync now</a>\n'
        '              </div>\n            </div>\n          </header>\n'
        '<div class="hb-mks" aria-hidden="true"><i class="pm" id="cm-synced"></i><i class="pm" id="cm-pushed"></i><i class="pm" id="cm-saved"></i><i class="pm" id="cm-retried"></i></div>\n')

kpis = ('<ul class="cc-kpis">'
        '<li class="cc-kpi cc-kpi--ok"><span class="cc-kpi__v">6</span><span class="cc-kpi__l">OTAs connected</span><span class="cc-kpi__s">two-way: rates and rooms out, bookings in</span></li>'
        '<li class="cc-kpi"><span class="cc-kpi__v">10:12</span><span class="cc-kpi__l">Last sync</span><span class="cc-kpi__s">automatic · every change + every 15 min</span></li>'
        '<li class="cc-kpi"><span class="cc-kpi__v">25 of 50</span><span class="cc-kpi__l">Rooms sent to the OTAs today</span><span class="cc-kpi__s">50 available in Aviv PMS · limit set below</span></li>'
        '<li class="cc-kpi cc-kpi--bad"><span class="cc-kpi__v">1</span><span class="cc-kpi__l">Sync failed</span><span class="cc-kpi__s">Expedia 27-10 PDLX rate – <a class="fd-link" href="#cm-log">retry</a></span></li>'
        '</ul>\n')

flow = ('<section class="fd-sec cc-sec" id="cm-flow" data-code="RV-13-flow"><h2 class="fd-sec__t">How rates, rooms and bookings flow</h2>'
        '<p class="fd-sec__d">The Channel Manager sits between Aviv PMS and every connected OTA (Booking.com, Agoda, MakeMyTrip …). It works both ways.</p>'
        '<ul class="cm-flow">'
        '<li><b>Rates</b><span>Aviv PMS ' + I('arrow-right', 14) + ' Channel Manager ' + I('arrow-right', 14) + ' all OTAs</span><small>A change on the <a class="fd-link" href="/revenue-management/rv-06-rate-grid/" data-leads-to="RV-06">Rate Grid (RV-06)</a> or below is pushed at once</small></li>'
        '<li><b>Availability</b><span>Aviv PMS ' + I('arrow-right', 14) + ' Channel Manager ' + I('arrow-right', 14) + ' all OTAs</span><small>A booking made at the hotel lowers the rooms sent (50 → 49)</small></li>'
        '<li><b>New bookings and changes</b><span>OTA ' + I('arrow-right', 14) + ' Channel Manager ' + I('arrow-right', 14) + ' Aviv PMS</span><small>Created as a reservation through the <a class="fd-link" href="/reservation/rs-23-channel-booking-queue/" data-leads-to="RS-23">Channel Queue (RS-23)</a></small></li>'
        '<li><b>Cancellations</b><span>OTA ' + I('arrow-right', 14) + ' Channel Manager ' + I('arrow-right', 14) + ' Aviv PMS</span><small>The reservation is cancelled and the room goes back on sale</small></li>'
        '</ul></section>\n')

# ---------- inventory ----------
INV = [('GDLX', 'Garden Deluxe Room', 48, 26, 13), ('PDLX', 'Pool Deluxe Room', 40, 21, 11), ('DLXS', 'Deluxe Suite', 3, 2, 1), ('PRMS', 'Premium Suite', 1, 1, 0)]
rows = ''
for c, n, phys, av, sent in INV:
    rows += ('<tr><th scope="row" class="dt__td nw" data-label="Room type"><span class="code-chip">%s</span> %s</th>'
             '<td class="dt__td dt__td--right num" data-label="Rooms">%d</td><td class="dt__td dt__td--right num" data-label="Available in Aviv PMS">%d</td>'
             '<td class="dt__td dt__td--right" data-label="Sent to the OTAs"><input class="field__input num cm-n" type="number" min="0" max="%d" value="%d" aria-label="%s rooms sent to the OTAs"></td>'
             '<td class="dt__td dt__td--right num" data-label="Kept for direct bookings">%d</td></tr>') % (c, n, phys, av, av, sent, c, av - sent)
tot = [sum(x[i] for x in INV) for i in (2, 3, 4)]
rows += ('<tr class="cm-tot"><th scope="row" class="dt__td" data-label="Room type"><b>All rooms</b></th><td class="dt__td dt__td--right num" data-label="Rooms"><b>%d</b></td>'
         '<td class="dt__td dt__td--right num" data-label="Available in Aviv PMS"><b>%d</b></td><td class="dt__td dt__td--right num" data-label="Sent to the OTAs"><b>%d</b></td>'
         '<td class="dt__td dt__td--right num" data-label="Kept for direct bookings"><b>%d</b></td></tr>') % (tot[0], tot[1], tot[2], tot[1] - tot[2])
radio = lambda v, t, h, on=False: ('<label class="check check--radio cm-mode"><input class="check__input" type="radio" name="cm-mode" value="%s"%s><span class="check__box"></span><span><b>%s</b><small>%s</small></span></label>'
                                   % (v, ' checked' if on else '', t, h))
inv = ('<section class="fd-sec cc-sec" id="cm-inv" data-code="RV-13-inv"><h2 class="fd-sec__t">Rooms sent to the OTAs – Thu 22 Oct</h2>'
       '<p class="fd-sec__d">Choose how availability reaches the OTAs. With a limit, only part of the free rooms is offered online – for example 50 available, 25 sent to the OTAs, the rest kept for direct bookings.</p>'
       '<fieldset class="field fd-fieldset field--wide"><legend class="field__label">Availability to the OTAs</legend><div class="cm-modes">'
       + radio('auto', 'Automatic – real-time sync', 'Every booking, change or cancellation in Aviv PMS updates the OTAs at once, up to the limit below', True)
       + radio('stop', 'Stop automatic updates', 'The OTAs keep the last figures until updates are switched on again')
       + radio('manual', 'Manual – set the rooms to sell', 'Type the rooms for each room type; they are sent only with Push')
       + '</div></fieldset>'
       '<div class="pgw"><div class="s-scroll"><table class="dt__table dt--hug cm-invt" data-nosort data-mc><caption class="sr-only">Rooms sent to the OTAs by room type</caption>'
       '<thead><tr><th scope="col">Room type</th><th scope="col" class="dt__th--right">Rooms</th><th scope="col" class="dt__th--right">Available in Aviv PMS</th><th scope="col" class="dt__th--right">Sent to the OTAs</th><th scope="col" class="dt__th--right">Kept for direct bookings</th></tr></thead>'
       '<tbody>' + rows + '</tbody></table></div></div>'
       '<div class="rv-rules__f"><a class="btn" href="#cm-saved">' + I('check') + 'Save</a><a class="btn btn--primary" href="#cm-pushed">' + I('send') + 'Push availability</a></div></section>\n')

# ---------- rate grid ----------
th = ''.join('<th scope="col" class="rv-gh%s">%s<small>%s</small></th>' % (' rv-gh--we' if we else '', d, dt) for d, dt, we in DAYS)
grows = ('<tr class="cm-aviv"><th scope="row" class="rv-gl" data-label="Channel"><b>Aviv PMS (BAR)</b><small>from the Rate Grid, RV-06</small></th>'
         + ''.join('<td class="rv-gc num" data-label="%s %s"><b>₹%s</b></td>' % (d, dt, inr(v)) for (d, dt, _), v in zip(DAYS, BASE['GDLX'])) + '</tr>')
for name, key, _, _, _ in OTAS:
    cells = ''
    for i, ((d, dt, _), v) in enumerate(zip(DAYS, BASE['GDLX'])):
        fail = key == 'exp' and i == 5
        cells += ('<td class="rv-gc%s" data-label="%s %s"><label class="sr-only" for="cm-%s-%d">%s %s %s</label>'
                  '<input class="rv-gi" id="cm-%s-%d" type="number" value="%d" min="6400" max="11999">'
                  '<span class="rv-gm"><small class="%s">%s</small></span></td>') % (
            ' cm-fail' if fail else '', d, dt, key, i, name, d, dt, key, i, v, 'cm-st cm-st--bad' if fail else 'cm-st', 'sync failed' if fail else 'sent 10:12')
    grows += '<tr><th scope="row" class="rv-gl" data-label="Channel"><b>%s</b><small>same as BAR</small></th>%s</tr>' % (name, cells)
grid = ('<section class="fd-sec cc-sec" id="cm-grid" data-code="RV-13-grid"><h2 class="fd-sec__t">Channel rates – Garden Deluxe Room, next 7 days</h2>'
        '<p class="fd-sec__d">Laid out like the Rate Grid: one row per OTA, one column per day, rate before GST for 1 adult. With “One rate to every channel” (RV-06) every OTA gets BAR; '
        'type a cell to give one OTA its own rate for a day, then push.</p>'
        '<div class="s-grid2"><div class="field" data-fw="m"><label class="field__label" for="cm-rt">Room type</label><div class="field__wrap"><select class="field__input field__input--select" id="cm-rt">'
        '<option selected>GDLX Garden Deluxe Room</option><option>PDLX Pool Deluxe Room</option><option>DLXS Deluxe Suite</option><option>PRMS Premium Suite</option></select>' + CHEV + '</div></div>'
        '<div class="field" data-fw="m"><label class="field__label" for="cm-rp">Rate plan</label><div class="field__wrap"><select class="field__input field__input--select" id="cm-rp">'
        '<option selected>BAR-CP</option><option>BAR-EP</option><option>BAR-MAP</option></select>' + CHEV + '</div></div></div>'
        '<div class="pgw"><div class="s-scroll"><table class="dt__table rv-rg cm-rg" data-nosort data-mc><caption class="sr-only">Channel rates by day</caption>'
        '<thead><tr><th scope="col">Channel</th>' + th + '</tr></thead><tbody>' + grows + '</tbody></table></div></div>'
        '<div class="rv-rules__f"><a class="btn btn--primary" href="#cm-pushed">' + I('send') + 'Push rates to the OTAs</a></div></section>\n')

# ---------- sync ----------
LOG = [('10:12', 'Out', 'Rates 22 Oct – 4 Nov, all room types', 'All OTAs', 'Confirmed', 'ok'),
       ('10:12', 'Out', 'Availability GDLX 22 Oct: 14 → 13', 'All OTAs', 'Confirmed', 'ok'),
       ('09:58', 'In', 'New booking BDC-4471 · 2 nights GDLX', 'Booking.com', 'Created in Channel Queue', 'ok'),
       ('09:41', 'In', 'Cancellation AGD-90021', 'Agoda', 'Reservation cancelled, room back on sale', 'ok'),
       ('09:30', 'Out', 'Rate PDLX 27 Oct ₹8,599', 'Expedia', 'Failed – timeout', 'bad'),
       ('09:15', 'In', 'Change MMT-55120 · arrival 24 → 25 Oct', 'MakeMyTrip / Goibibo', 'Updated in Channel Queue', 'ok')]
lrows = ''.join('<tr><td class="dt__td nw num" data-label="Time">%s</td><td class="dt__td" data-label="Direction">%s</td><td class="dt__td" data-label="Message">%s</td>'
                '<td class="dt__td nw" data-label="OTA">%s</td><td class="dt__td" data-label="Status"><span class="pill %s">%s</span>%s</td></tr>'
                % (t, ('Aviv PMS → OTA' if dr == 'Out' else 'OTA → Aviv PMS'), m, o, 'pill--ready' if st == 'ok' else 'pill--cancelled', s,
                   ' <a class="btn btn--xs" href="#cm-retried">Retry</a>' if st == 'bad' else '') for t, dr, m, o, s, st in LOG)
sync = ('<section class="fd-sec cc-sec" id="cm-sync" data-code="RV-13-sync"><h2 class="fd-sec__t">Sync with the OTAs</h2>'
        '<p class="fd-sec__d">Rates and rooms are pushed whenever they change, and again on a fixed schedule so the OTAs never drift.</p>'
        '<div class="s-grid2">'
        '<div class="field field--toggle"><label class="sw" for="cm-onchange"><input id="cm-onchange" type="checkbox" role="switch" checked><span class="sw__track"></span>Push to the OTAs whenever a rate or availability changes</label></div>'
        '<div class="field" data-fw="s"><label class="field__label" for="cm-every">Also sync every</label><div class="field__wrap"><select class="field__input field__input--select" id="cm-every">'
        '<option>5 minutes</option><option selected>15 minutes</option><option>30 minutes</option><option>1 hour</option><option>4 hours</option></select>' + CHEV + '</div></div>'
        '<div class="field" data-fw="s"><label class="field__label" for="cm-full">Full sync of 365 days at</label><input class="field__input num" id="cm-full" type="time" value="03:00"></div>'
        '<div class="field" data-fw="s"><label class="field__label" for="cm-retry">Retry a failed message</label><div class="field__wrap"><select class="field__input field__input--select" id="cm-retry">'
        '<option selected>3 times, then alert</option><option>5 times, then alert</option></select>' + CHEV + '</div><span class="field__hint">Alert to the Revenue Manager</span></div>'
        '</div><h3 class="rv-h3" id="cm-log">Sync log – today</h3>'
        '<div class="pgw"><div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Sync log</caption>'
        '<thead><tr><th scope="col">Time</th><th scope="col">Direction</th><th scope="col">Message</th><th scope="col">OTA</th><th scope="col">Status</th></tr></thead><tbody>' + lrows + '</tbody></table></div></div>'
        '<div class="rv-rules__f"><a class="btn" href="#cm-saved">' + I('check') + 'Save sync settings</a><a class="btn btn--primary" href="#cm-synced">' + I('refresh') + 'Sync now</a></div></section>\n')

# ---------- connection ----------
crow = ''.join('<tr><td class="dt__td nw" data-label="OTA"><b>%s</b></td><td class="dt__td" data-label="Rates and rooms out"><span class="pill pill--ready">%s</span></td>'
               '<td class="dt__td" data-label="Bookings in"><span class="pill pill--ready">%s</span></td><td class="dt__td" data-label="Restrictions">%s</td></tr>'
               % (n, a, b, '<span class="pill pill--ready">Yes</span>' if r == 'Yes' else ('<span class="pill pill--ooo">No – set on the OTA extranet</span>' if r == 'No' else '<span class="pill pill--tentative">%s</span>' % r))
               for n, _, a, b, r in OTAS)
conn = ('<section class="fd-sec cc-sec" id="cm-conn" data-code="RV-13-conn"><h2 class="fd-sec__t">Connection to the booking platforms</h2>'
        '<p class="fd-sec__d">Aviv PMS connects to the OTAs through its own two-way connection. Where a platform cannot be connected directly, a white-label channel manager is used. '
        'Restrictions (minimum stay, CTA / CTD, stop-sell) reach a platform only where its connection supports them – see <a class="fd-link" href="/setup/rss-10-restrictions/#rss10-scope" data-leads-to="RSS-10">RSS-10</a>.</p>'
        '<div class="s-grid2"><div class="field" data-fw="l"><label class="field__label" for="cm-prov">Connection</label><div class="field__wrap"><select class="field__input field__input--select" id="cm-prov">'
        '<option selected>Aviv two-way connection (own)</option><option>White-label channel manager (partner)</option></select>' + CHEV + '</div>'
        '<span class="field__hint">Credentials and room / rate codes per OTA: <a class="fd-link" href="/setup/rss-16-channel-mapping/" data-leads-to="RSS-16">Channel mapping (RSS-16)</a></span></div></div>'
        '<div class="pgw"><div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">What each OTA connection supports</caption>'
        '<thead><tr><th scope="col">OTA</th><th scope="col">Rates and rooms out</th><th scope="col">Bookings in</th><th scope="col">Restrictions</th></tr></thead><tbody>' + crow + '</tbody></table></div></div></section>\n')

par = ('<div class="fd-banner fd-banner--info cc-banner">' + I('arrow-left-right', 20) + '<div class="fd-banner__t"><strong>Rate parity</strong>'
       'Parity checks belong to the Channel Manager: 5 open breaches – <a class="fd-link" href="/revenue-management/rv-09-rate-parity/" data-leads-to="RV-09">open Parity (RV-09)</a>.</div></div>\n')


def toast(i, t, sub):
    return ('<div class="fd-toast" id="t-%s" role="status" aria-live="polite">' + I('check-circle', 20) + '<div class="fd-toast__text">%s<small>%s</small></div>'
            '<a class="fd-toast__x" href="#main" aria-label="Dismiss">' + I('x', 18) + '</a></div>\n') % (i, t, sub)


toasts = (toast('cm-synced', 'Sync started', 'Rates and rooms of the next 365 days are being sent to all connected OTAs.')
          + toast('cm-pushed', 'Sent to the OTAs', 'The Channel Manager passes the change to every connected OTA and confirms in the sync log.')
          + toast('cm-saved', 'Saved', 'Written to the audit log with the user, time and the old and new values.')
          + toast('cm-retried', 'Sent again', 'Expedia 27-10 PDLX rate sent again.'))

mods = re.search(r'<div class="modal modal--sm" id="flow-filter".*?</main>', rd('revenue-management/rv-06-rate-grid/index.html'), re.S).group(0)
main = head + '          ' + kpis + par + flow + inv + grid + sync + conn + toasts + mods

a = src.index('<main class="app__content" id="main"')
b = src.index('</main>') + len('</main>')
page = src[:a] + main + src[b:]
page = page.replace('<title>Rate Parity · Aviv PMS</title>', '<title>Channel Manager · Aviv PMS</title>', 1)
page = page.replace('<link rel="stylesheet" href="rv-09-rate-parity.css">', '<link rel="stylesheet" href="rv-13-channel-manager.css">', 1)
page = page.replace('<body data-screen="RV-09" data-code="RV-09"', '<body data-screen="RV-13" data-code="RV-13"', 1)
wr(DIR + '/index.html', page)

css = ('/* rv-13-channel-manager.css – RV-13 Channel Manager (client notes 26-28 Nov 2026, items 260 / 268 / 269 / 271). */\n'
       'body:has(#cm-synced:target) #t-cm-synced, body:has(#cm-pushed:target) #t-cm-pushed,\n'
       'body:has(#cm-saved:target) #t-cm-saved, body:has(#cm-retried:target) #t-cm-retried { display: flex; animation: av-rise 320ms var(--ease); }\n'
       '.cm-flow { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px; }\n'
       '.cm-flow li { display: grid; gap: 4px; padding: 12px 14px; border: 1px solid var(--mist, #E7E3DA); border-radius: 12px; background: var(--pearl, #fff); }\n'
       '.cm-flow li span { display: flex; flex-wrap: wrap; align-items: center; gap: 4px; font-size: 13px; color: var(--em-600); }\n'
       '.cm-flow li small { color: var(--ink-3); font-size: 12px; }\n'
       '.cm-modes { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px; }\n'
       '.cm-mode { align-items: flex-start; padding: 10px 12px; border: 1px solid var(--mist, #E7E3DA); border-radius: 10px; }\n'
       '.cm-mode > span:last-child { display: grid; gap: 2px; }\n.cm-mode small { color: var(--ink-3); font-size: 12px; }\n'
       '.cm-mode:has(input:checked) { border-color: var(--em-600); background: rgb(var(--gold-rgb, 200 169 106) / .08); }\n'
       '.cm-invt .cm-n { width: 90px; text-align: right; }\n.cm-tot th, .cm-tot td { border-top: 1px solid var(--mist, #E7E3DA); }\n'
       '.cm-rg .cm-aviv th, .cm-rg .cm-aviv td { background: var(--br-50, #f4f1ea); }\n'
       '.cm-st { font-size: 11px; color: var(--ink-3); }\n.cm-st--bad { color: #C53030; font-weight: 600; }\n'
       '.cm-fail .rv-gi { border-color: #C53030; }\n'
       '.cm-rg { min-width: 0; width: 100%; }\n.cm-rg thead th:first-child { width: 170px; }\n'
       '#cm-inv .rv-rules__f, #cm-grid .rv-rules__f, #cm-sync .rv-rules__f { display: flex; justify-content: flex-end; gap: 8px; margin-top: 12px; }\n'
       '@media (max-width: 1024px) { .cm-flow { grid-template-columns: repeat(2, minmax(0, 1fr)); } .cm-modes { grid-template-columns: 1fr; } }\n'
       '@media (max-width: 760px) { .cm-flow { grid-template-columns: 1fr; } }\n')
wr(DIR + '/rv-13-channel-manager.css', css)
print('RV-13 written', len(page))

# RV-09 sits under the Channel Manager
p9 = rd(SRC)
if 'rv-13-channel-manager/">Channel Manager</a>' not in p9:
    p9 = p9.replace('                    <span aria-current="page">Parity</span>',
                    '                    <a href="/revenue-management/rv-13-channel-manager/">Channel Manager</a>\n                  </li>\n                  <li>\n'
                    '                    ' + CR + '\n                    <span aria-current="page">Parity</span>', 1)
    p9 = p9.replace('Channel mapping (RSS-16)</a>\n              </div>',
                    'Channel mapping (RSS-16)</a><a class="btn" href="/revenue-management/rv-13-channel-manager/" data-leads-to="RV-13">' + I('arrow-left') + 'Channel Manager</a>\n              </div>', 1)
    wr(SRC, p9)
    print('RV-09 breadcrumb + back link')
