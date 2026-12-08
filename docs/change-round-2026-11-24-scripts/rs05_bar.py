"""RS-05 Booking summary (client notes 52-53): the direct-sell rate (BAR) of the chosen date and the next 14 days, read from
the rate grid (RV-06), and the suggested rate of Revenue Management on top."""
import re
from cr import *

grid = rd('revenue-management/rv-06-rate-grid/index.html')
vals = [int(re.search(r'id="rg-GDLX-%d" name="rg_GDLX_%d" type="number" value="(\d+)"' % (i, i), grid).group(1)) for i in range(14)]
days = ['Thu 22', 'Fri 23', 'Sat 24', 'Sun 25', 'Mon 26', 'Tue 27', 'Wed 28', 'Thu 29', 'Fri 30', 'Sat 31', 'Sun 1', 'Mon 2', 'Tue 3', 'Wed 4']
SEL = 1  # Fri 23 Oct, the arrival of the demo booking

items = ''.join(f'<li class="{"is-sel" if i == SEL else ""}"><small>{d}</small><b class="num">₹{v:,}</b></li>' for i, (d, v) in enumerate(zip(days, vals)))
block = ('<div class="rs05-bar" data-code="RS-05-bar">'
         '<a class="rs05-bar__sug" href="/revenue-management/rv-11-pricing-recommendations/" data-leads-to="RV-11">' + ic('sparkles', 16) +
         f'<span>Suggested for Fri 23 Oct: <b class="num">₹9,600</b> <small>Revenue Management</small></span></a>'
         f'<div class="rs05-bar__h"><span>Direct-sell rate · GDLX · next 14 days</span><b class="num">₹{vals[SEL]:,}</b></div>'
         f'<ol class="rs05-bar__l">{items}</ol><small class="fd-muted">From the rate grid (RV-06), before GST. Corporate and agent bookings use their contract rate; groups a manual rate.</small></div>')

f = 'reservation/rs-05-new-reservation/index.html'
s = rd(f)
if 'rs05-bar' not in s:
    s, n = re.subn(r'(<aside class="rs05-summary"[^>]*>\s*<section class="rs05-ticket">\s*<header class="rs05-ticket__h">.*?</header>)', lambda m: m.group(1) + block, s, flags=re.S)
    wr(f, s)
    print('summaries', n)
cf = 'reservation/rs-05-new-reservation/rs-05-new-reservation.css'
c = rd(cf)
if 'rs05-bar' not in c:
    wr(cf, c + '''
/* 2026-11-24 direct-sell rate by date in the booking summary (client notes 52-53) */
.rs05-bar { display: grid; gap: 6px; padding: 10px 12px; margin: 8px 0; border: 1px solid var(--em-100); border-radius: 12px; background: var(--em-50); }
.rs05-bar__sug { display: flex; gap: 8px; align-items: center; padding: 6px 10px; border-radius: 10px; background: rgb(var(--gold-rgb, 200 169 106) / .16); color: inherit; text-decoration: none; }
.rs05-bar__sug small { color: var(--ink-3); }
.rs05-bar__h { display: flex; justify-content: space-between; align-items: baseline; font-size: 13px; }
.rs05-bar__h b { font-size: 16px; color: var(--em-600); }
.rs05-bar__l { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(7, minmax(0, 1fr)); gap: 4px; }
.rs05-bar__l li { display: grid; text-align: center; padding: 4px 2px; border-radius: 8px; background: #fff; font-size: 11px; }
.rs05-bar__l li b { font-size: 11px; font-weight: 600; }
.rs05-bar__l li.is-sel { outline: 2px solid var(--em-600); }
''')
print('ok')
