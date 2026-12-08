"""Item 99 – BQ-01 Banquet Dashboard: today's functions, this week's functions, month sales summary, FY sales, total revenue, BOB,
enquiries and expiries, and the functions of the next 7 days shown daily."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr
from ui import svg
import tbl

P = 'banquets-and-events/bq-01-banquet-dashboard/index.html'
s = rd(P)
if 'data-code="BQ-01-7d"' not in s:
    def tile(href, ic, label, n, sub, cls=''):
        return ('<a class="st-tile%s" href="%s"><span class="st-tile__ic">%s</span><span class="st-tile__l">%s</span><span class="st-tile__v"><b class="st-tile__n">%s</b><small class="st-tile__u">%s</small></span></a>'
                % ((' ' + cls) if cls else '', href, svg(ic), label, n, sub))
    t1 = ''.join([
        tile('#bq7d', 'calendar', 'Today’s functions', '2', '165 covers · Infosys, Kurian'),
        tile('#bq7d', 'calendar-range', 'This week’s functions', '5', '22 – 28 Oct · 4 BEOs issued'),
        tile('#bqsales', 'trending-up', 'Total revenue – October', '₹20,44,600.00', '7 events · before GST', 'st-tile--good'),
        tile('#bqsales', 'bar-chart', 'Total revenue – FY 2026-27', '₹77,34,600.00', 'Apr – Oct 2026 · 42 events', 'st-tile--good'),
        tile('/banquets-and-events/bq-04-event-bookings/#v-def', 'book-open', 'Business on the books (BOB)', '₹30,97,765.50', '6 definite events to come'),
        tile('/banquets-and-events/bq-02-enquiries/', 'inbox', 'Enquiries and expiries', '4 · 2', 'open enquiries · options expiring in 3 days', 'st-tile--warn')])
    row1 = '<section class="st-tiles" data-n="6" aria-label="Revenue and business on the books">%s</section>\n            ' % t1
    k = s.find('<section class="st-tiles" data-n="6" aria-label="Summary">')
    s = s[:k] + row1 + s[k:]
    days = [('Thu 22 Oct', [('09:00', 'Infosys – leadership conference', 'Periyar Hall', 120, 'evt-0138', 'BEO v2 · 7/7'),
                            ('19:30', 'Kurian family get-together', 'Meenachil Hall', 45, 'evt-0142', 'BEO · 7/7')]),
            ('Fri 23 Oct', [('20:00', 'Cochin Marine board dinner', 'Vembanad Boardroom', 16, 'evt-0153', 'BEO · 5/7')]),
            ('Sat 24 Oct', [('19:30', 'Thomas–Abraham wedding dinner', 'Periyar Hall', 180, 'evt-0150', 'BEO · 6/7')]),
            ('Sun 25 Oct', []), ('Mon 26 Oct', []), ('Tue 27 Oct', []),
            ('Wed 28 Oct', [('09:00', 'Ernakulam Pharma sales conference', 'Meenachil Hall', 60, 'evt-0157', 'Draft – not issued')])]
    body = ''
    for d, evs in days:
        if not evs:
            body += ('<tr><td class="dt__td" data-label="Day" data-t><strong>%s</strong></td><td class="dt__td" data-label="Function" colspan="4"><span class="fd-sub">No function – halls free</span></td></tr>' % d)
        for i, (tm, nm, v, pax, evt, bs) in enumerate(evs):
            body += ('<tr><td class="dt__td" data-label="Day" data-t>%s</td><td class="dt__td num" data-label="Time">%s</td><td class="dt__td" data-label="Function"><a class="fd-link" href="/banquets-and-events/bq-05-event-booking/%s.html" data-leads-to="BQ-05">%s</a></td>'
                     '<td class="dt__td" data-label="Venue">%s</td><td class="dt__td dt__td--right num" data-label="Pax">%d</td><td class="dt__td" data-label="BEO">%s</td></tr>'
                     % ('<strong>%s</strong>' % d if i == 0 else '', tm, evt, nm, v, pax, bs))
    card7 = ('<section class="lf-card" id="bq7d" data-code="BQ-01-7d"><h3 class="lf-card__t">%sNext 7 days, day by day <small>22 – 28 October 2026</small></h3>'
             '<div class="s-scroll"><table class="dt__table" data-nosort data-code="BQ-01-7d-t"><caption class="sr-only">Functions of the next seven days</caption><thead><tr><th scope="col">Day</th><th scope="col">Time</th><th scope="col">Function</th>'
             '<th scope="col">Venue</th><th scope="col" class="dt__th--right">Pax</th><th scope="col">BEO</th></tr></thead><tbody>%s</tbody></table></div></section>' % (svg('calendar-range', 16), body))
    mrows = [('Apr 2026', 9, 1420000), ('May 2026', 6, 985000), ('Jun 2026', 4, 640000), ('Jul 2026', 3, 510000), ('Aug 2026', 5, 875000), ('Sep 2026', 8, 1260000), ('Oct 2026 (to 22nd)', 7, 2044600)]

    def inr(n):
        s_ = str(int(n)); h, t = (s_[:-3], s_[-3:]) if len(s_) > 3 else ('', s_)
        parts = []
        while len(h) > 2:
            parts.insert(0, h[-2:]); h = h[:-2]
        if h: parts.insert(0, h)
        return '₹' + ','.join(parts + [t]) + '.00'
    tot_e = sum(r[1] for r in mrows); tot = sum(r[2] for r in mrows)
    mb = ''.join('<tr><td class="dt__td" data-label="Month" data-t>%s</td><td class="dt__td dt__td--right num" data-label="Events">%d</td><td class="dt__td dt__td--right num" data-label="Revenue before GST">%s</td>'
                 '<td class="dt__td dt__td--right num" data-label="With GST 18 %%">%s</td></tr>' % (m, e, inr(v), inr(round(v * 1.18))) for m, e, v in mrows)
    mb += ('<tr class="tot"><td class="dt__td" data-label="Month" data-t><strong>FY 2026-27 so far</strong></td><td class="dt__td dt__td--right num" data-label="Events"><strong>%d</strong></td>'
           '<td class="dt__td dt__td--right num" data-label="Revenue before GST"><strong>%s</strong></td><td class="dt__td dt__td--right num" data-label="With GST 18 %%"><strong>%s</strong></td></tr>' % (tot_e, inr(tot), inr(round(tot * 1.18))))
    cardm = ('<section class="lf-card" id="bqsales" data-code="BQ-01-sales"><h3 class="lf-card__t">%sSales summary <small>month by month and the financial year</small>'
             '<a class="btn btn--xs" href="/banquets-and-events/bq-r01-banquet-revenue/" data-leads-to="BQ-R01" style="margin-left:auto">Banquet revenue</a></h3>'
             '<div class="s-scroll"><table class="dt__table" data-nosort data-code="BQ-01-sales-t"><caption class="sr-only">Banquet sales by month</caption><thead><tr><th scope="col">Month</th><th scope="col" class="dt__th--right">Events</th>'
             '<th scope="col" class="dt__th--right">Revenue before GST</th><th scope="col" class="dt__th--right">With GST 18 %%</th></tr></thead><tbody>%s</tbody></table></div></section>' % (svg('bar-chart', 16), mb)).replace('%%', '%')
    k = s.find('<div class="bq-g2">')
    s = s[:k] + '<div class="bq-g2">' + card7 + cardm + '</div>\n            ' + s[k:]
    wr(P, s)
    tbl.tool_run(P)
print('BQ-01 done')
