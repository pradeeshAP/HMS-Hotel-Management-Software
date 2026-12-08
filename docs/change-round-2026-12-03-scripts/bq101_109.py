"""Items 101, 102, 104–109 (Banquets).
101 Convert -> Event Booking form with more options, booking confirmation, send confirmation (new.html).
102 Venue diary: calendar date selection, AM / PM functions with pop-ups, search by availability.
103 (tail) Settlement uses the existing balance pop-up with City Ledger. 104 Billing shows the proforma invoice.
105 new Enquiry Report (BQ-R09). 106 Sales executive performance -> Productivity Report. 107 Events this week / BEO status -> Business on the Books.
108 Venue utilisation -> Occupancy Percentage. 109 Covers and average spend removed."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import ROOT, rd, wr
from ui import svg, field, modal, ensure_flow_done
from retire import retire
import rep, tbl

# ================= 101 ==============================================================================
P = 'banquets-and-events/bq-05-event-booking/new.html'
s = rd(P)
if 'name="timing"' not in s:
    extra = ''.join([
        field('Banquet halls', 'n-v2', 'venue2', 'select', ['Periyar Hall', 'Meenachil Hall', 'Periyar + Meenachil', 'Vembanad Boardroom', 'Poolside Lawn', 'Pre-function Foyer'], fw='s', hint='Venue dropdown – halls and capacities of BQS-01'),
        field('Set-up', 'n-su', 'setup', 'select', ['Banquet rounds', 'Theatre', 'Classroom', 'U-shape', 'Boardroom', 'Cocktail', 'Cluster'], fw='s'),
        field('Timing', 'n-tm', 'timing', 'select', ['Morning 09:00 – 13:00', 'Afternoon 13:00 – 17:00', 'Evening 18:00 – 23:00', 'Full day 09:00 – 23:00', 'Custom'], fw='s'),
        field('Buffet per head (₹)', 'n-bh', 'buffet', 'number', fw='x', value='1750', hint='Meal charges per head'),
        field('Guaranteed pax', 'n-gp', 'guarantee', 'number', fw='x', value='300', hint='Final numbers 72 hours before (BQS-05)'),
        field('Advance to confirm (%)', 'n-ad', 'advance', 'number', fw='x', value='25', hint='Policy of BQS-05'),
        field('Special requests', 'n-sr', 'requests', 'textarea', fw='l', ph='Decor, live counters, diets, sound, vendors…')])
    k = s.find('<div class="field "><label class="field__label" for="n-pk">')
    j = s.find('</div></div>', k) + len('</div></div>')
    s = s[:j] + extra + s[j:]
    s = s.replace('<button class="btn btn--primary" type="submit">Save as Tentative</button>',
                  '<button class="btn" type="submit">Save as Tentative</button><a class="btn btn--primary" href="#bq-confirm">%sConfirm booking</a>' % svg('check-circle', 16), 1)
    summ = ('<dl class="ev-sum"><div><dt>Event</dt><dd>As entered above</dd></div><div><dt>Number</dt><dd class="num">EVT-2026-0158</dd></div><div><dt>Venue and date</dt><dd>Periyar Hall · 17-01-2027 · held until 29-10-2026</dd></div>'
            '<div><dt>Status after confirming</dt><dd>Definite once the contract is signed and the advance is received</dd></div></dl>'
            '<p class="field__hint">Confirming creates the booking confirmation for the client – event details, menu and rate, advance schedule and the hotel bank details – ready to be sent.</p>')
    mods = (modal('bq-confirm', 'Booking confirmation', 'Review the booking, then confirm and send it to the client.', summ,
                  foot='<a class="btn" href="#main">Back to the form</a><a class="btn btn--primary" href="#bq-sent">%sConfirm and send confirmation</a>' % svg('send', 14), size='modal--lg', code='BQ-P06', close='#main') +
            modal('bq-sent', 'Confirmation sent', 'E-mail with the PDF confirmation and the bank details has been sent.',
                  '<p class="field__hint">The client also gets the payment schedule. The event is listed under Bookings; open it to create the Function Prospects and the BEO.</p>',
                  foot='<a class="btn" href="/banquets-and-events/bq-04-event-bookings/">Go to bookings</a><a class="btn btn--primary" href="#main">OK</a>', size='modal--sm', code='BQ-P06', close='#main'))
    k = s.rfind('</main>'); s = s[:k] + mods + s[k:]
    wr(P, s)

# ================= 102 ==============================================================================
P = 'banquets-and-events/bq-03-venue-diary/index.html'
s = rd(P)
if 'data-code="BQ-03-avail"' not in s:
    halls = [('Periyar Hall', 'Free', 'Thomas–Abraham wedding dinner · 19:30 (PM)', 'evt-0150'), ('Meenachil Hall', 'Free', 'Free all day', None),
             ('Vembanad Boardroom', 'Free', 'Free all day', None), ('Poolside Lawn', 'Free', 'Free all day', None), ('Pre-function Foyer', 'Free', 'Free all day', None)]
    rows = ''
    for h, st, pm, ev in halls:
        am = '<span class="pill hk-pill ls--ok">AM free</span>'
        pmx = ('<a class="pill hk-pill ls--pend" href="#dv-ev-0150">PM – Thomas–Abraham wedding dinner</a>' if ev else '<span class="pill hk-pill ls--ok">PM free</span>')
        rows += ('<tr><td class="dt__td" data-label="Hall" data-t><strong>%s</strong></td><td class="dt__td" data-label="AM (09:00 – 14:00)">%s</td><td class="dt__td" data-label="PM (18:00 – 23:00)">%s</td>'
                 '<td class="dt__td" data-a><a class="btn btn--xs" href="/banquets-and-events/bq-05-event-booking/new.html" data-leads-to="BQ-05">Hold</a></td></tr>' % (h, am, pmx))
    card = ('<section class="lf-card" data-code="BQ-03-avail"><h3 class="lf-card__t">%sSearch by availability <small>pick a date on the calendar, the session and the pax</small></h3>'
            '<form class="s-grid2" action="#dv-avail" method="get">%s%s%s'
            '<div class="la-add__a"><a class="btn btn--primary" href="#dv-avail">%sSearch</a></div></form>'
            '<div class="s-scroll" id="dv-avail"><table class="dt__table" data-nosort data-code="BQ-03-avail-t"><caption class="sr-only">Halls on the chosen date</caption><thead><tr><th scope="col">Hall</th><th scope="col">AM</th><th scope="col">PM</th><th scope="col"><span class="sr-only">Actions</span></th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="field__hint">Saturday 24-10-2026 shown. Click a function to see its details; sessions and day types are those of BQS-02.</p></section>'
            % (svg('search', 16), field('Date', 'av-d', 'date', 'date', fw='s', value='2026-10-24'), field('Session', 'av-s', 'session', 'select', ['AM', 'PM', 'Evening', 'Full day'], fw='s'),
               field('Pax', 'av-p', 'pax', 'number', fw='x', value='150'), svg('search', 14), rows))
    k = s.find('<div class="law dyw">')
    s = s[:k] + card + '\n          ' + s[k:]
    m = modal('dv-ev-0150', 'Thomas–Abraham wedding dinner', 'Function details – PM session',
              '<dl class="ev-sum"><div><dt>Event</dt><dd class="num">EVT-2026-0150</dd></div><div><dt>Date and time</dt><dd class="num">24-10-2026 · 19:30 – 23:00 (PM)</dd></div><div><dt>Venue</dt><dd>Periyar Hall</dd></div><div><dt>Pax</dt><dd class="num">180</dd></div>'
              '<div><dt>Status</dt><dd>Definite · BEO-2026-0420 · 6/7 acknowledged</dd></div></dl>',
              foot='<a class="btn" href="#main">Close</a><a class="btn btn--primary" href="/banquets-and-events/bq-05-event-booking/evt-0150.html" data-leads-to="BQ-05">Open event</a>', size='modal--sm', code='BQ-03', close='#main')
    k = s.rfind('</main>'); s = s[:k] + m + s[k:]
    wr(P, s); tbl.tool_run(P)

# ================= 103 tail / 104 =====================================================================
P = 'banquets-and-events/bq-08-banquet-billing/index.html'
s = rd(P)
if 'data-code="BQ-08-settle"' in s and 'id="settle"' in s:
    k = s.find('<section class="lf-card" id="settle"'); e = s.find('</section>', k) + len('</section>')
    s = s[:k] + s[e:].lstrip(' \r\n') if False else s[:k] + s[e:]
if 'City Ledger' not in s[s.find('id="bq-settle"'):s.find('id="bq-cn"')]:
    s = s.replace('<option>Payment link</option></select>', '<option>Payment link</option><option>City Ledger – client account</option></select>', 1)
if 'id="bq-proforma"' not in s:
    t = re.search(r'<table class="dt__table " data-code="BQ-08-bill".*?</table>', s, re.S)
    prof = ('<p class="field__hint">%sProforma invoice – an estimate of the bill from the booking; it is not a tax invoice. The GST invoice (BQ-O05) is raised after the event.</p>'
            '<h4 class="ol-sec">EVT-2026-0138 · Infosys – leadership conference</h4><div class="s-scroll">%s</div>' % (svg('info', 14), t.group(0).replace('data-code="BQ-08-bill"', 'data-code="BQ-08-proforma" data-nosort')))
    mp = modal('bq-proforma', 'Proforma invoice', 'Lines, tax and advances as booked – to send to the client before the event.', prof,
               foot='<a class="btn" href="#main">Close</a><a class="btn" href="#flow-done" data-doc="print">Print</a><a class="btn btn--primary" href="#flow-done">%sSend proforma</a>' % svg('send', 14), size='modal--lg', code='BQ-08', close='#main')
    k = s.rfind('</main>'); s = s[:k] + mp + s[k:]
    s = s.replace('<div class="page-header__actions"></div>', '<div class="page-header__actions"><a class="btn" href="#bq-proforma">%sProforma invoice</a><a class="btn btn--primary" href="#bq-settle">%sSettlement</a></div>' % (svg('file-text', 16), svg('banknote', 16)), 1)
wr(P, ensure_flow_done(s))
for f in __import__('glob').glob(os.path.join(ROOT, 'banquets-and-events/bq-05-event-booking/*.html')):
    r = os.path.relpath(f, ROOT).replace(os.sep, '/')
    t = rd(r)
    if '/bq-08-banquet-billing/#settle"' in t:
        wr(r, t.replace('/bq-08-banquet-billing/#settle"', '/bq-08-banquet-billing/#bq-settle"'))

# ================= reports ============================================================================
LIB = 'banquets-and-events/bq-09-banquet-reports/index.html'


def rn(old, new, pages):
    for p in [LIB, rep.AN01, rep.ANS01] + pages:
        t = rd(p)
        if old in t:
            wr(p, t.replace(old, new))


rn('Sales executive performance', 'Productivity Report', ['banquets-and-events/bq-r08-sales-executive-performance/index.html'])
rn('Events this week / BEO status', 'Business on the Books', ['banquets-and-events/bq-r06-events-this-week-beo-status/index.html'])
rn('Venue utilisation', 'Occupancy Percentage', ['banquets-and-events/bq-r03-venue-utilisation/index.html'])

# 105: Enquiry Report from BQ-R02
NEW = 'banquets-and-events/bq-r09-enquiry-report'
if not os.path.isdir(os.path.join(ROOT, NEW)):
    os.makedirs(os.path.join(ROOT, NEW))
    css = rd('banquets-and-events/bq-r02-pipeline-and-conversion/bq-r02-pipeline-and-conversion.css')
    wr(NEW + '/bq-r09-enquiry-report.css', css.replace('bq-r02', 'bq-r09').replace('BQ-R02', 'BQ-R09'))
    t = rd('banquets-and-events/bq-r02-pipeline-and-conversion/index.html')
    t = t.replace('bq-r02-pipeline-and-conversion', 'bq-r09-enquiry-report').replace('BQ-R02', 'BQ-R09').replace('bq-r02', 'bq-r09').replace('Pipeline and conversion', 'Enquiry Report')
    ENQ = [('ENQ-2026-0222', 'Mr Vivek Ishaan', 'Wedding', 350, 2200, 'Sneha Thomas', 'Enquiry'), ('ENQ-2026-0221', 'Mrs Anjana Mohan', 'Reception', 400, 2000, 'Sneha Thomas', 'Enquiry'),
           ('ENQ-2026-0220', 'Spice Route Hospitality Consultants', 'Seminar', 60, 1500, 'Rohit Kumar', 'Proposal sent'), ('ENQ-2026-0219', 'Ms Riya Joseph', 'Engagement', 150, 1800, 'Sneha Thomas', 'Enquiry'),
           ('ENQ-2026-0218', 'Willingdon Logistics LLP', 'Conference', 120, 1700, 'Rohit Kumar', 'Proposal sent'), ('ENQ-2026-0217', 'Mrs Lakshmi Nathan', 'Engagement', 220, 2200, 'Sneha Thomas', 'Converted'),
           ('ENQ-2026-0216', 'Malabar Spice Exports Pvt Ltd', 'Product launch', 250, 2000, 'Rohit Kumar', 'Converted'), ('ENQ-2026-0215', 'TechPark Kochi Systems', 'Seminar', 90, 1400, 'Sneha Thomas', 'Lost – price'),
           ('ENQ-2026-0214', 'Mr Hari Krishnan', 'Birthday', 40, 1200, 'Rohit Kumar', 'Lost – date not available'), ('ENQ-2026-0213', 'Mr Faisal Rahman', 'Wedding', 300, 2000, 'Anjali Vijay', 'Converted')]

    def inr(n):
        s_ = str(n); h, tl = (s_[:-3], s_[-3:]) if len(s_) > 3 else ('', s_)
        parts = []
        while len(h) > 2:
            parts.insert(0, h[-2:]); h = h[:-2]
        if h: parts.insert(0, h)
        return '₹' + ','.join(parts + [tl])
    body = ''.join('<tr><td data-label="Enquiry" data-t>%s</td><td data-label="Client" data-w2>%s</td><td data-label="Event">%s</td><td data-label="Pax">%d</td><td data-label="Buffet per head">%s</td>'
                   '<td data-label="Value incl. 18 %% GST">%s</td><td data-label="Owner" data-w2>%s</td><td data-label="Status" data-w2>%s</td></tr>'
                   % (a, b, c, d, inr(e), inr(round(d * e * 1.18)), f, g) for a, b, c, d, e, f, g in ENQ)
    tot = sum(d * e for a, b, c, d, e, f, g in ENQ)
    new = ('<table data-mc><thead><tr><th>Enquiry</th><th>Client</th><th>Event</th><th>Pax</th><th>Buffet per head</th><th>Value incl. 18 % GST</th><th>Owner</th><th>Status</th></tr></thead><tbody>' + body +
           '</tbody></table><h3>Summary</h3><table data-mc><thead><tr><th>Status</th><th>Enquiries</th><th>Share</th></tr></thead><tbody><tr><td data-label="Status" data-t>Enquiry</td><td data-label="Enquiries">3</td><td data-label="Share">30 %</td></tr>'
           '<tr><td data-label="Status" data-t>Proposal sent</td><td data-label="Enquiries">2</td><td data-label="Share">20 %</td></tr><tr><td data-label="Status" data-t>Converted</td><td data-label="Enquiries">3</td><td data-label="Share">30 %</td></tr>'
           '<tr><td data-label="Status" data-t>Lost</td><td data-label="Enquiries">2</td><td data-label="Share">20 %</td></tr></tbody></table><p class="o3-foot">Potential value of all enquiries before GST: ' + inr(tot) + '. Rooms are not part of a banquet enquiry.</p>')
    t = re.sub(r'<table data-mc>.*</table>(?=\s*</article>)', new.replace('\\', '\\\\'), t, count=1, flags=re.S)
    wr(NEW + '/index.html', t)
    s2 = rd(LIB)
    m = re.search(r'\s*<article class="rep-row" data-code="BQ-R02-tile">.*?</article>', s2, re.S)
    tile = m.group(0).replace('BQ-R02', 'BQ-R09').replace('bq-r02-pipeline-and-conversion', 'bq-r09-enquiry-report').replace('Pipeline and conversion', 'Enquiry Report')
    s2 = s2[:m.start()] + tile + s2[m.start():]
    wr(LIB, s2)
    rep.add('BQ-R09', 'Enquiry Report', '/banquets-and-events/bq-r09-enquiry-report/', 'BQ-R02')

# 109: remove covers and average spend
if os.path.isdir(os.path.join(ROOT, 'banquets-and-events/bq-r04-covers-and-average-spend')):
    s2 = rd(LIB)
    s2 = re.sub(r'\s*<article class="rep-row" data-code="BQ-R04-tile">.*?</article>', '', s2, flags=re.S)
    wr(LIB, s2)
    rep.drop('BQ-R04')
    retire({'/banquets-and-events/bq-r04-covers-and-average-spend/': None}, tag='2026-12-06')
s2 = rd(LIB)
n = len(re.findall(r'<article class="rep-row"', s2))
s2 = re.sub(r'(<label for="rp-1">All reports<span class="stabs__n">)\d+', lambda m: m.group(1) + str(n), s2)
wr(LIB, s2)
print('banquets done; reports', n)
