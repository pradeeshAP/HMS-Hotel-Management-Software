"""RS-23 Channel Queue (client notes item 59, answered by the user 2026-11-24):
* New tab "Rate push queue" – a window like the rate grid: each channel × date with the rate that goes to the channel manager,
  editable per OTA (custom rate), status of each push (queued / sent / confirmed / failed) and the queue of push messages.
* Channel rates tab: every OTA row gets "Custom rates" – enter the OTA's own rates (per room type, date range, or a rule).
* Note: custom OTA rates are used when "Fixed rate on every booking platform" (RV-09) is off."""
import re
from cr import *

f = 'reservation/rs-23-channel-booking-queue/index.html'
s = rd(f)
DAYS = ['Thu 22', 'Fri 23', 'Sat 24', 'Sun 25', 'Mon 26', 'Tue 27', 'Wed 28']
BAR = [7999, 8799, 8799, 7999, 7499, 7499, 7499]
CH = [  # channel, rule factor, custom days {index: rate}, status per day
    ('Booking.com', 1.0, {}, ['ok', 'ok', 'ok', 'q', 'q', 'q', 'q']),
    ('Agoda', 1.0, {1: 8499, 2: 8499}, ['ok', 'cu', 'cu', 'q', 'q', 'q', 'q']),
    ('Expedia', 1.02, {}, ['ok', 'ok', 'ok', 'ok', 'q', 'q', 'q']),
    ('MakeMyTrip / Goibibo', 0.97, {}, ['ok', 'fail', 'ok', 'q', 'q', 'q', 'q']),
    ('EaseMyTrip', 1.0, {}, ['ok', 'ok', 'ok', 'q', 'q', 'q', 'q']),
    ('Trip.com', 1.0, {5: 7299, 6: 7299}, ['ok', 'ok', 'ok', 'q', 'q', 'cu', 'cu']),
    ('Aviv website booking engine', 0.95, {}, ['ok', 'ok', 'ok', 'ok', 'ok', 'ok', 'ok']),
]
ST = {'ok': ('Confirmed', 'ready'), 'q': ('Queued', 'tentative'), 'fail': ('Failed', 'cancelled'), 'cu': ('Custom · queued', 'vip')}


def grid():
    head = '<th scope="col">Channel · GDLX</th>' + ''.join(f'<th scope="col" class="dt__th--right">{d}<small> Oct</small></th>' for d in DAYS)
    rows = '<tr class="chr-master"><th scope="row" class="dt__td"><b>Channel manager rate</b><span class="fd-sub">from the rate grid (RV-06)</span></th>' + ''.join(
        f'<td class="dt__td dt__td--right num"><b>₹{v:,}</b></td>' for v in BAR) + '</tr>'
    for ch, fac, cust, st in CH:
        cells = ''
        for i, v in enumerate(BAR):
            rate = cust.get(i, int(round(v * fac / 1)))
            lab, cls = ST[st[i]]
            cells += (f'<td class="dt__td dt__td--right"><input class="rpq-in{" is-custom" if i in cust else ""}" type="number" value="{rate}" aria-label="{ch} {DAYS[i]} rate">'
                      f'<span class="pill pill--{cls} rpq-st">{lab}</span></td>')
        rows += f'<tr><th scope="row" class="dt__td"><b>{ch}</b><span class="fd-sub"><a class="fd-link" href="#RS-23-custom">Custom rates</a></span></th>{cells}</tr>'
    return ('<div class="s-scroll"><table class="dt__table dt--hug rpq-t" data-nosort data-mc><caption class="sr-only">Rate push grid</caption>'
            f'<thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>')


def queue():
    msgs = [('PUSH-26102209-118', 'MakeMyTrip / Goibibo', 'GDLX · 23 Oct · ₹8,535', 'Failed – timeout at the channel manager', 'cancelled', 'Retry'),
            ('PUSH-26102210-121', 'Agoda', 'GDLX · 23–24 Oct · ₹8,499 (custom)', 'Queued – next push 10:00', 'vip', 'Edit'),
            ('PUSH-26102210-122', 'Trip.com', 'GDLX · 27–28 Oct · ₹7,299 (custom)', 'Queued – next push 10:00', 'vip', 'Edit'),
            ('PUSH-26102210-123', 'All OTAs', 'All room types · 25–28 Oct · BAR', 'Queued – next push 10:00', 'tentative', 'Edit'),
            ('PUSH-26102209-117', 'Booking.com', 'Stop-sell Sat 31 Oct (RV-07)', 'Confirmed 09:31', 'ready', ''),
            ('PUSH-26102209-116', 'Expedia', 'All room types · 22–25 Oct · BAR +2 %', 'Confirmed 09:30', 'ready', '')]
    rows = ''.join(f'<tr><td class="dt__td nw"><b>{a}</b></td><td class="dt__td">{b}</td><td class="dt__td">{c}</td><td class="dt__td"><span class="pill pill--{e}">{d}</span></td>'
                   f'<td class="dt__td nw">{"" if not g else (btn(g, "#RS-23-retried" if g == "Retry" else "#RS-23-custom", sm=True))}</td></tr>' for a, b, c, d, e, g in msgs)
    return ('<h3 class="rpq-h">Push messages</h3><div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Push messages</caption>'
            '<thead><tr><th scope="col">Message</th><th scope="col">Channel</th><th scope="col">What</th><th scope="col">Status</th><th scope="col"><span class="sr-only">Actions</span></th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>')


PANEL = ('<section class="stabs__panel" data-code="RS-23-6" aria-label="Rate push queue"><div class="chr-card">'
         '<div class="chr-head"><div><h2 class="s-card-title">Rate push queue</h2><p class="field__hint">What goes to the channel manager, by channel and date – like the rate grid. '
         'Type a different rate in any cell to give that OTA its own (custom) rate; it is queued and sent at the next push. '
         'Custom OTA rates are used when “Fixed rate on every booking platform” is off (Rate Parity, RV-09).</p></div>'
         '<div class="chr-acts">' + btn('Rate grid', '/revenue-management/rv-06-rate-grid/', icon='banknote', leads='RV-06')
         + btn('Retry failed', '#RS-23-retried', icon='refresh') + btn('Push now', '#RS-23-pushed', True, 'send') + '</div></div>'
         '<ul class="rpq-sum"><li><b class="num">13</b> queued</li><li><b class="num">4</b> custom OTA rates</li><li><b class="num">1</b> failed</li><li>Next push <b class="num">10:00</b></li></ul>'
         + grid() + queue() + '</div></section>')


def custom_modal():
    otas = ['Booking.com', 'Agoda', 'Expedia', 'MakeMyTrip / Goibibo', 'EaseMyTrip', 'Trip.com']
    rt = [('GDLX', '8,499'), ('PDLX', '8,999'), ('DLXS', '15,000'), ('PRMS', '24,500')]
    rows = ''.join(f'<tr><td class="dt__td nw"><span class="code-chip">{c}</span></td><td class="dt__td"><div class="field__wrap field__wrap--money"><span class="field__prefix">₹</span>'
                   f'<input class="field__input num" inputmode="decimal" value="{v}" aria-label="{c} single"></div></td><td class="dt__td"><div class="field__wrap field__wrap--money"><span class="field__prefix">₹</span>'
                   f'<input class="field__input num" inputmode="decimal" value="" placeholder="by rule" aria-label="{c} double"></div></td></tr>' for c, v in rt)
    body = ('<div class="s-grid2">' + sel('cu-ota', 'OTA', otas, 'Agoda', req=True, fw='m')
            + radios('Rate on this OTA', 'cu-how', ['Same as channel manager', '% above / below the channel manager', 'Custom rates (typed below)'], 'Custom rates (typed below)')
            + inp('cu-pct', '% above (+) or below (−)', '0', 'number', 'For the % rule', fw='s')
            + inp('cu-from', 'From', '2026-10-23', 'date', req=True, fw='s') + inp('cu-to', 'To', '2026-10-24', 'date', req=True, fw='s')
            + checks('Days', 'cu-dow', ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'], ['Fri', 'Sat'])
            + '</div><div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Custom rates by room type</caption><thead><tr><th scope="col">Room type</th>'
              f'<th scope="col">Single (base)</th><th scope="col">Double</th></tr></thead><tbody>{rows}</tbody></table></div>'
            '<p class="field__hint">Saved custom rates show in the Rate push queue (purple) and go to the channel manager at the next push. Turn “Fixed rate on every booking platform” off in RV-09 to use them.</p>')
    return modal('RS-23-custom', 'Custom rates for an OTA', 'Give one OTA its own rate for a date range.', body,
                 btn('Cancel', '#main') + btn('Save and queue', '#RS-23-pushed', True, 'send'), '', 'RS-23c')


if 'RS-23-6' not in s:
    s = s.replace('<input type="radio" name="cq" id="cq-5" aria-label="Channel rates">',
                  '<input type="radio" name="cq" id="cq-5" aria-label="Channel rates"><input type="radio" name="cq" id="cq-6" aria-label="Rate push queue">', 1)
    s = s.replace('<label for="cq-5">Channel rates</label>', '<label for="cq-5">Channel rates</label> <label for="cq-6">Rate push queue<span class="stabs__n">13</span></label>', 1)
    i = s.find('<section class="stabs__panel" data-code="RS-23-5"')
    depth, j = 1, s.find('>', i) + 1
    while depth:
        a = s.find('<section', j); b = s.find('</section>', j)
        if a != -1 and a < b:
            depth += 1; j = a + 8
        else:
            depth -= 1; j = b + 10
    s = s[:j] + PANEL + s[j:]
    # Custom rates on every OTA row of the Channel rates tab
    t0 = s.find('data-code="RS-23-5"'); t1 = s.find('</table>', t0)
    tb = s[t0:t1]
    tb2 = re.sub(r'(<td class="dt__td" data-label="Channel"[^>]*>(?:<input[^>]*>)?<b>(?!Channel manager rate|Aviv)[^<]+</b>)',
                 r'\1<span class="fd-sub"><a class="fd-link" href="#RS-23-custom">Custom rates</a></span>', tb)
    s = s[:t0] + tb2 + s[t1:]
    s = s.replace('<a class="btn btn--primary" href="#RS-23-cmrate">Update channel manager rate</a>',
                  '<a class="btn" href="#RS-23-custom">Custom OTA rates</a><a class="btn btn--primary" href="#RS-23-cmrate">Update channel manager rate</a>', 1)
    s = insert_before(s, '</main>', custom_modal() + toast('RS-23-pushed', 'Queued for the channel manager', 'Sent at the next push (10:00); the status shows in the Rate push queue.')
                      + toast('RS-23-retried', 'Retry sent', 'Failed messages are sent again to the channel manager.'))
    wr(f, s)
    c = 'reservation/rs-23-channel-booking-queue/rs-23-channel-booking-queue.css'
    wr(c, rd(c) + '''
/* 2026-11-24 Rate push queue and custom OTA rates (client notes 59) */
.rpq-sum { list-style: none; display: flex; flex-wrap: wrap; gap: 8px 20px; margin: 4px 0 12px; padding: 0; color: var(--ink-3); }
.rpq-sum b { color: var(--em-600); }
.rpq-t td { vertical-align: top; }
.rpq-in { width: 88px; padding: 4px 8px; border: 1px solid var(--mist, #E7E3DA); border-radius: 8px; font: inherit; text-align: right; font-variant-numeric: tabular-nums; }
.rpq-in.is-custom { border-color: #805AD5; box-shadow: 0 0 0 2px rgb(128 90 213 / .18); }
.rpq-st { display: block; width: max-content; margin: 4px 0 0 auto; font-size: 11px; }
.rpq-h { margin: 18px 0 8px; font-size: 15px; }
''')
print('ok', s.count('#RS-23-custom'))
