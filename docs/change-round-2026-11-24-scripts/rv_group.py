"""Client notes 60, 72-74.
* RV-10 Group Evaluation and RV-11 Pricing Recommendations become one menu item "Recommendation" with two tabs
  (Pricing = RV-11, Group evaluation = RV-10). URLs and codes stay.
* RV-10: worked example from the client's notebook – group revenue against displaced retail revenue and the rooms left
  by date (figures to be checked against the notebook).
* RV-R10 Group Evaluation report (new page) + row in Revenue Reports (RV-12).
* RV-07: restrictions go to the channel manager first, which sends them to each OTA (close Booking.com etc.)."""
import re, os
from cr import *

TABS = lambda cur: ('<nav class="ltabs rv-rec-tabs" aria-label="Recommendation"><div class="ltabs__list">'
                    f'<a href="/revenue-management/rv-11-pricing-recommendations/"{" aria-current=\"page\"" if cur == "p" else ""}>Pricing</a>'
                    f'<a href="/revenue-management/rv-10-group-evaluation/"{" aria-current=\"page\"" if cur == "g" else ""}>Group evaluation</a></div></nav>')


def retitle(s, old, new_h1, new_title):
    s = s.replace(f'<h1 class="page-header__title">{old}</h1>', f'<h1 class="page-header__title">{new_h1}</h1>')
    s = re.sub(r'<title>[^<]*</title>', f'<title>{new_title} · Aviv PMS</title>', s, count=1)
    s = s.replace(f'<span aria-current="page">{old}</span>', f'<span aria-current="page">{new_h1}</span>')
    return s


def add_tabs(s, cur):
    if 'rv-rec-tabs' in s:
        return s
    i = s.find('</header>', s.find('<header class="page-header"')) + len('</header>')
    return s[:i] + TABS(cur) + s[i:]


# RV-11
f = 'revenue-management/rv-11-pricing-recommendations/index.html'
s = rd(f)
s = retitle(s, 'Pricing Recommendations', 'Recommendation', 'Recommendation – Pricing')
s = add_tabs(s, 'p')
wr(f, s)

# RV-10
f = 'revenue-management/rv-10-group-evaluation/index.html'
s = rd(f)
s = retitle(s, 'Group Evaluation', 'Recommendation', 'Recommendation – Group evaluation')
s = add_tabs(s, 'g')
if 'RV-10-example' not in s:
    nights = [('Fri 20 Nov', 100, 20, 10000, 8500), ('Sat 21 Nov', 100, 30, 10000, 8000), ('Sun 22 Nov', 100, 25, 11000, 0), ('Mon 23 Nov', 100, 18, 9000, 0)]
    rows = ''
    for d, cap, other, retail, grp in nights:
        g = 70 if grp else 0
        left = cap - other - g
        rows += (f'<tr><td class="dt__td nw">{d}</td><td class="dt__td num">{cap}</td><td class="dt__td num">{other}</td><td class="dt__td num">{g or "–"}</td>'
                 f'<td class="dt__td num"><b>{left}</b>{" <span class=\"pill pill--cancelled\">sold out</span>" if left <= 0 else " <span class=\"pill pill--tentative\">few left</span>" if left <= 10 else ""}</td>'
                 f'<td class="dt__td num">₹{retail:,}</td><td class="dt__td num">{"₹" + format(grp, ",") if grp else "–"}</td></tr>')
    ex = ('<section class="fd-sec cc-sec" data-code="RV-10-example" id="rv10-example"><h2 class="fd-sec__t">Worked example – 70-room group, 2 nights</h2>'
          '<p class="fd-sec__d">From the client\'s notes (hotel of 100 rooms). The group takes 70 rooms on Fri and Sat at ₹8,500 / ₹8,000 while the retail (direct) rate is ₹10,000 / ₹10,000 / ₹11,000 / ₹9,000. '
          'Only 10 or 0 rooms are left on those dates, and most retail guests stay 2 nights (Fri–Sat, Sat–Sun), so they cannot book. <b>Figures to be checked against the notebook.</b></p>'
          '<div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Rooms left by date</caption><thead><tr><th scope="col">Night</th><th scope="col">Rooms</th>'
          '<th scope="col">Other bookings</th><th scope="col">Group rooms</th><th scope="col">Rooms left</th><th scope="col">Retail rate</th><th scope="col">Group rate</th></tr></thead>'
          f'<tbody>{rows}</tbody></table></div>'
          '<ul class="cc-kpis rv10-cmp"><li class="cc-kpi cc-kpi--warn"><span class="cc-kpi__v">₹5,60,000</span><span class="cc-kpi__l">Group revenue a night</span><span class="cc-kpi__s">70 × ₹8,000</span></li>'
          '<li class="cc-kpi"><span class="cc-kpi__v">₹7,00,000</span><span class="cc-kpi__l">Retail revenue it displaces</span><span class="cc-kpi__s">70 × ₹10,000</span></li>'
          '<li class="cc-kpi cc-kpi--bad"><span class="cc-kpi__v">−₹1,40,000</span><span class="cc-kpi__l">Net a night</span><span class="cc-kpi__s">plus Sun lost: 2-night guests cannot book Sat</span></li>'
          '<li class="cc-kpi"><span class="cc-kpi__v">Counter-offer</span><span class="cc-kpi__l">Recommendation</span><span class="cc-kpi__s">₹9,600 on Sat, or move the group to Sun–Mon</span></li></ul></section>')
    i = s.find('<section', s.find('rv-rec-tabs'))
    s = s[:i] + ex + s[i:]
wr(f, s)
print('rv10/11 ok')

# RV-R10 report
src = 'revenue-management/rv-r09-top-accounts-production/index.html'
dst_dir = 'revenue-management/rv-r10-group-evaluation/'
os.makedirs(p(dst_dir), exist_ok=True)
r = rd(src)
r = r.replace('RV-R09', 'RV-R10').replace('Top Accounts Production', 'Group Evaluation').replace('rv-r09-top-accounts-production', 'rv-r10-group-evaluation')
r = r.replace('<b>Top accounts production</b><br>01-10-2026 to 21-10-2026 · companies and agents', '<b>Group evaluation</b><br>01-10-2026 to 21-10-2026 · every group evaluated')
t0 = r.find('<table data-mc>'); t1 = r.find('</table>', t0) + len('</table>')
rows = [('GRP-2026-0141', 'Infosys leadership conference', '06–08 Nov · 40 rooms', '₹8,200', '₹6,56,000', '₹1,24,000', '₹5,32,000', 'Accepted'),
        ('GRP-2026-0138', 'Kerala Trails winter series', '12–14 Dec · 16 rooms', '₹6,900', '₹2,20,800', '₹38,400', '₹1,82,400', 'Accepted'),
        ('GRP-2026-0135', 'Sharma wedding', '20–21 Nov · 70 rooms', '₹8,000', '₹11,20,000', '₹14,00,000', '−₹2,80,000', 'Counter-offer ₹9,600'),
        ('GRP-2026-0129', 'Pharma dealers meet', '27–28 Oct · 25 rooms', '₹7,400', '₹3,70,000', '₹40,000', '₹3,30,000', 'Accepted'),
        ('GRP-2026-0122', 'Film crew – Mattancherry', '01–10 Nov · 12 rooms', '₹6,000', '₹7,20,000', '₹2,95,000', '₹4,25,000', 'Declined')]
body = ''.join(f'<tr><td data-label="Group" data-t>{a}<br><small>{b}</small></td><td data-label="Dates · rooms">{c}</td><td class=pq-r data-label="Rate">{d}</td><td class=pq-r data-label="Group revenue">{e}</td>'
               f'<td class=pq-r data-label="Displaced retail">{f_}</td><td class=pq-r data-label="Net">{g}</td><td data-label="Decision">{h}</td></tr>' for a, b, c, d, e, f_, g, h in rows)
table = ('<table data-mc><thead><tr><th>Group</th><th>Dates · rooms</th><th class=pq-r>Rate</th><th class=pq-r>Group revenue</th><th class=pq-r>Displaced retail</th><th class=pq-r>Net</th><th>Decision</th></tr></thead>'
         f'<tbody>{body}</tbody></table>')
r = r[:t0] + table + r[t1:]
r = re.sub(r'<p class="hr-foot">[^<]*</p>', '<p class="hr-foot">From Recommendation → Group evaluation (RV-10); displaced retail = rooms the group takes that retail guests would have paid for at the forecast rate.</p>', r, count=1)
wr(dst_dir + 'index.html', r)
css = rd('revenue-management/rv-r09-top-accounts-production/rv-r09-top-accounts-production.css').replace('rv-r09', 'rv-r10').replace('RV-R09', 'RV-R10')
wr(dst_dir + 'rv-r10-group-evaluation.css', css)

# RV-12 row
f = 'revenue-management/rv-12-revenue-reports/index.html'
s = rd(f)
if 'RV-R10-tile' not in s:
    row = ('<article class="rep-row" data-code="RV-R10-tile"> <span class="rep-row__icon">' + ic('bar-chart') + '</span> <div class="rep-row__main"><h3 class="rep-row__name">Group Evaluation</h3></div> '
           '<span class="code-chip">RV-R10</span> <div class="rep-row__act"> <a class="btn btn--sm btn--primary" href="/revenue-management/rv-r10-group-evaluation/#rep-filters" data-leads-to="RV-R10">Open</a> '
           '<a class="btn btn--sm" href="/analytics-and-reports/an-02-report-viewer/#an-p02">Schedule</a> </div> </article>')
    k = s.find('<article class="rep-row" data-code="RV-R09-tile">')
    e = s.find('</article>', k) + len('</article>')
    s = s[:e] + row + s[e:]
    s = s.replace('All reports<span class="stabs__n">9</span>', 'All reports<span class="stabs__n">10</span>')
    wr(f, s)
print('reports ok')

# RV-07 channel manager
f = 'revenue-management/rv-07-restrictions-and-overbooking/index.html'
s = rd(f)
if 'RV-07-cm' not in s:
    chans = ['Booking.com', 'Agoda', 'Expedia', 'MakeMyTrip', 'Goibibo', 'EaseMyTrip', 'Trip.com', 'Aviv website / app']
    rows = ''.join(f'<tr><td class="dt__td nw"><b>{c}</b></td><td class="dt__td">{sw("cm-" + str(i), "Open for sale", c != "Booking.com" or True)}</td>'
                   f'<td class="dt__td nw">{"Sent to channel manager 10:12 → Booking.com 10:12" if c == "Booking.com" else "In step · 10:12"}</td></tr>' for i, c in enumerate(chans))
    sec = ('<section class="fd-sec cc-sec" id="rv07-cm" data-code="RV-07-cm"><h2 class="fd-sec__t">Close or open a channel</h2>'
           '<p class="fd-sec__d">Every restriction (stop-sell, minimum stay, CTA / CTD) goes first to the channel manager, which passes it to the OTA. Example: closing Booking.com for a date stops availability there only. '
           'If connectivity fails, the hotel can use a channel manager provider (e.g. eZee, AxisRooms) – to be discussed; our own integration is tried first.</p>'
           '<div class="s-grid2">' + inp('rv07-cm-f', 'From', '2026-10-24', 'date', fw='s') + inp('rv07-cm-t', 'To', '2026-10-24', 'date', fw='s') + '</div>'
           '<div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Channels</caption><thead><tr><th scope="col">Channel</th><th scope="col">Sale</th><th scope="col">Last message</th></tr></thead>'
           f'<tbody>{rows}</tbody></table></div><div class="rv-rules__f" style="display:flex;justify-content:flex-end;margin-top:12px">' + btn('Send to channel manager', '#flow-done', True, 'send') + '</div></section>')
    i = s.find('<section', s.find('Restrictions by date') - 400)
    s = s[:i] + sec + s[i:]
    if 'id="flow-done"' not in s:
        s = insert_before(s, '</main>', modal('flow-done', 'Done', '', '<p class="field__hint">Sent to the channel manager; it passes the change to the OTA and confirms.</p>', btn('OK', '#main', True), 'sm'))
    wr(f, s)
print('rv07 ok')
