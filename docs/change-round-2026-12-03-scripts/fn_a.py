"""Items 133, 135, 136, 138, 141, 143 (Finance): P&L on the dashboard, City Ledger advance / room ledger / receipts, Tally removed,
Payments -> Payables."""
import os, re, sys, glob
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import ROOT, rd, wr
from ui import svg, field, modal, ensure_flow_done
from fmt import inr
from retire import pages

# ---- 143 / 138: Tally removed -------------------------------------------------------------------------------
P = 'general-ledger/ac-12-export-to-external-package/index.html'
s = rd(P)
if 'Tally' in s:
    s = s.replace('<option value="Tally (XML)" selected>Tally (XML)</option>\n                      <option value="Generic Excel / CSV">Generic Excel / CSV</option>',
                  '<option value="Generic Excel / CSV" selected>Generic Excel / CSV</option>')
    s = s.replace('<span class="cc-kpi__v">Tally</span>', '<span class="cc-kpi__v">Excel / CSV</span>').replace('XML import file', 'Excel / CSV file')
    s = s.replace('aviv-tally-', 'aviv-export-').replace('.xml', '.csv')
    s = s.replace('Tally', 'the accounting package')
    wr(P, s)
for f in glob.glob(ROOT + '/integrations/**/*.html', recursive=True):
    rel = os.path.relpath(f, ROOT).replace(os.sep, '/')
    s = rd(rel)
    if 'Tally' not in s:
        continue
    s = s.replace('Accounting export – Tally Prime', 'Accounting export').replace('<small>Tally Prime</small>', '<small>Excel / CSV file</small>')
    s = s.replace('Tally Prime answered', 'The accounting package answered').replace('>Tally Prime<', '>Excel / CSV file<').replace('Tally Prime', 'the accounting package').replace('Tally', 'accounting package')
    wr(rel, s)
print('tally removed')

# ---- 141: Payments -> Payables ---------------------------------------------------------------------------------
n = 0
A = re.compile(r'(<a\b[^>]*href="/receivables-payables-and-banking/fn-06-payments/"[^>]*>)(.*?)(</a>)', re.S)
for f in pages():
    rel = os.path.relpath(f, ROOT).replace(os.sep, '/')
    if rel.startswith(('dev-tools/', 'MY WORK/')):
        continue
    s = open(f, encoding='utf8', errors='surrogateescape', newline='').read()
    if 'fn-06-payments' not in s:
        continue
    o = s

    def fix(m):
        tag, inner, end = m.groups()
        tag = tag.replace('title="Payments"', 'title="Payables"')
        inner = re.sub(r'(?<![A-Za-z])Payments(?![A-Za-z])', 'Payables', inner)
        return tag + inner + end
    s = A.sub(fix, s)
    if rel.startswith('receivables-payables-and-banking/fn-06-payments/'):
        s = s.replace('<title>Payments', '<title>Payables').replace('>Payments<', '>Payables<')
    s = s.replace('Payments register', 'Payables register')
    if s != o:
        open(f, 'w', encoding='utf8', errors='surrogateescape', newline='').write(s); n += 1
for p in ('analytics-and-reports/an-01-report-library/index.html', 'analytics-and-reports-setup/ans-01-report-registry/index.html', 'receivables-payables-and-banking/fn-10-finance-reports/index.html',
          'receivables-payables-and-banking/fn-r06-payments-register/index.html'):
    s = rd(p)
    if 'Payments register' in s or 'Payments Register' in s:
        wr(p, s.replace('Payments register', 'Payables register').replace('Payments Register', 'Payables Register'))
print('payables rename in', n, 'pages')

# ---- 133: P&L on FN-01 ----------------------------------------------------------------------------------------
P = 'receivables-payables-and-banking/fn-01-finance-dashboard/index.html'
C = 'receivables-payables-and-banking/fn-01-finance-dashboard/fn-01-finance-dashboard.css'
s = rd(P)
if 'data-code="FN-01-pl"' not in s:
    def pl(rev, cos, pay, oth):
        cos_, pay_, oth_ = round(rev * cos / 100), round(rev * pay / 100), round(rev * oth / 100)
        gop = rev - cos_ - pay_ - oth_
        return rev, cos_, pay_, oth_, gop, gop * 100 / rev

    def rows(items, total=None):
        h = ''
        for lab, r, c, p, o, g, pc in items:
            h += ('<tr><td class="dt__td" data-label="Period" data-t>%s</td><td class="dt__td dt__td--right num" data-label="Revenue">%s</td><td class="dt__td dt__td--right num" data-label="Cost of sales">%s</td>'
                  '<td class="dt__td dt__td--right num" data-label="Payroll">%s</td><td class="dt__td dt__td--right num" data-label="Other expenses">%s</td>'
                  '<td class="dt__td dt__td--right num" data-label="Profit (GOP)"><b>%s</b></td><td class="dt__td dt__td--right num" data-label="GOP %%">%.1f %%</td></tr>' % (lab, inr(r), inr(c), inr(p), inr(o), inr(g), pc))
        return h
    HEAD = ('<thead><tr><th scope="col">%s</th><th scope="col" class="dt__th--right">Revenue</th><th scope="col" class="dt__th--right">Cost of sales</th><th scope="col" class="dt__th--right">Payroll</th>'
            '<th scope="col" class="dt__th--right">Other expenses</th><th scope="col" class="dt__th--right">Profit (GOP)</th><th scope="col" class="dt__th--right">GOP %%</th></tr></thead>')
    # today = last posted day
    t = pl(1673066, 21.0, 20.0, 24.0)
    today = [('21 Oct 2026 (last night audit)',) + t]
    days = [('15 Oct', 1432500), ('16 Oct', 1288940), ('17 Oct', 1505720), ('18 Oct', 1347310), ('19 Oct', 1892445), ('20 Oct', 2115680), ('21 Oct', 1673066)]
    drows = []
    tot = [0, 0, 0, 0, 0]
    for i, (d, r) in enumerate(days):
        v = pl(r, 21.0 + (i % 3) * 0.4, 19.5 + (i % 2) * 1.0, 24.0 - (i % 4) * 0.5)
        drows.append((d,) + v)
    months = [('April', 24812300), ('May', 22190450), ('June', 18634200), ('July', 19275880), ('August', 20541260), ('September', 26488935), ('October (1 – 22)', 31306225)]
    mrows = []
    cos_p = [21.0, 21.4, 22.1, 21.8, 21.2, 20.9, 21.0]
    pay_p = [20.0, 22.0, 26.0, 25.0, 23.0, 19.0, 20.0]
    oth_p = [24.0, 25.0, 26.0, 25.5, 24.5, 23.5, 24.0]
    tr = tc = tp = to = 0
    for i, (m, r) in enumerate(months):
        v = pl(r, cos_p[i], pay_p[i], oth_p[i])
        mrows.append((m,) + v)
        tr += v[0]; tc += v[1]; tp += v[2]; to += v[3]
    tg = tr - tc - tp - to
    mrows.append(('<b>Year to date</b>', tr, tc, tp, to, tg, tg * 100 / tr))
    tt = lambda x: '%s' % x
    radios = ('<input class="fnpl__r" type="radio" name="fnpl" id="fnpl-t" checked><input class="fnpl__r" type="radio" name="fnpl" id="fnpl-d"><input class="fnpl__r" type="radio" name="fnpl" id="fnpl-y">'
              '<div class="fnpl__tabs" role="tablist"><label for="fnpl-t">Today</label><label for="fnpl-d">Daily</label><label for="fnpl-y">Yearly</label></div>')
    card = ('<section class="lf-card fnpl" data-code="FN-01-pl"><h3 class="lf-card__t">%sProfit &amp; Loss <small>built from the daily P&amp;L the General Ledger posts after the night audit</small>'
            '<a class="btn btn--xs" style="margin-left:auto" href="/general-ledger/ac-r04-department-revenue-and-expense/" data-leads-to="AC-R04">Department revenue and expense</a></h3>%s'
            '<div class="fnpl__p fnpl__p--t"><div class="s-scroll"><table class="dt__table" data-code="FN-01-pl-t"><caption class="sr-only">Today’s profit and loss</caption>%s<tbody>%s</tbody></table></div>'
            '<p class="field__hint">Today is the latest posted day – the business date is 22 Oct and last night’s audit (21 Oct) is the newest. Revenue is net of tax.</p></div>'
            '<div class="fnpl__p fnpl__p--d"><div class="s-scroll"><table class="dt__table" data-code="FN-01-pl-d"><caption class="sr-only">Daily profit and loss, last seven days</caption>%s<tbody>%s</tbody></table></div>'
            '<p class="field__hint">The last seven posted days. October to date (1 – 22 Oct) revenue is ₹3,13,06,225, the same figure as on the Manager Dashboard.</p></div>'
            '<div class="fnpl__p fnpl__p--y"><div class="s-scroll"><table class="dt__table" data-code="FN-01-pl-y"><caption class="sr-only">Yearly profit and loss by month</caption>%s<tbody>%s</tbody></table></div>'
            '<p class="field__hint">Financial year 2026-27 (1 Apr 2026 to date), month by month; every month is the sum of its daily P&amp;Ls.</p></div></section>'
            % (svg('trending-up', 16), radios, HEAD % 'Day', rows(today), HEAD % 'Day', rows(drows), HEAD % 'Month', rows(mrows)))
    k = s.find('<section class="lf-card', s.find('<main'))
    s = s[:k] + card + '\n          ' + s[k:]
    wr(P, s)
    c = rd(C)
    wr(C, c + '''
.fnpl__r { position: absolute; opacity: 0; pointer-events: none; }
.fnpl__tabs { display: inline-flex; gap: 4px; padding: 3px; border: 1px solid var(--line, #e7e3da); border-radius: 999px; margin-bottom: 10px; }
.fnpl__tabs label { padding: 5px 16px; border-radius: 999px; cursor: pointer; font-weight: 600; font-size: 13px; }
.fnpl__p { display: none; }
#fnpl-t:checked ~ .fnpl__p--t, #fnpl-d:checked ~ .fnpl__p--d, #fnpl-y:checked ~ .fnpl__p--y { display: block; }
#fnpl-t:checked ~ .fnpl__tabs label[for="fnpl-t"], #fnpl-d:checked ~ .fnpl__tabs label[for="fnpl-d"], #fnpl-y:checked ~ .fnpl__tabs label[for="fnpl-y"] { background: var(--em-600, #1f3d33); color: #fff; }
''')
print('P&L ok')

# ---- 135 / 136: City Ledger -----------------------------------------------------------------------------------------
P = 'receivables-payables-and-banking/fn-02-city-ledger/index.html'
s = rd(P)
if 'data-code="FN-02-adv"' not in s:
    # buttons
    s = s.replace('<a class="btn btn--primary" href="/receivables-payables-and-banking/fn-04-receipt/" data-leads-to="FN-04">Receipt</a>',
                  '<a class="btn" href="#cl-adv">Advance / room ledger</a><a class="btn btn--primary" href="/receivables-payables-and-banking/fn-04-receipt/" data-leads-to="FN-04">Receipt</a>', 1)
    s = re.sub(r'(<td class="dt__td" data-a><a class="btn btn--sm" href="/receivables-payables-and-banking/fn-03-account-ledger/\w+\.html" data-leads-to="FN-03">Open account</a>)',
               r'\1 <a class="btn btn--sm" href="/receivables-payables-and-banking/fn-04-receipt/" data-leads-to="FN-04">Receipt</a>', s)
    adv = ('<section class="lf-card" data-code="FN-02-adv"><h3 class="lf-card__t">%sAdvances and room ledgers <small>created by Finance before the guest arrives</small>'
           '<a class="btn btn--xs btn--primary" style="margin-left:auto" href="#cl-adv">%sNew advance / room ledger</a></h3>'
           '<div class="s-scroll"><table class="dt__table" data-code="FN-02-adv-t"><caption class="sr-only">Advances and room ledgers</caption><thead><tr><th scope="col">Ledger</th><th scope="col">Type</th><th scope="col">Guest or company</th>'
           '<th scope="col">Room</th><th scope="col">Check-in</th><th scope="col" class="dt__th--right">Advance received</th><th scope="col">Status</th></tr></thead><tbody>'
           '<tr><td class="dt__td nw" data-label="Ledger" data-t><b>ADV-0007</b></td><td class="dt__td" data-label="Type">Room ledger</td><td class="dt__td" data-label="Guest or company">Mr and Mrs Mohan</td><td class="dt__td nw" data-label="Room">Suite 517</td>'
           '<td class="dt__td nw num" data-label="Check-in">22-10-2026</td><td class="dt__td dt__td--right nw num" data-label="Advance received">₹50,000</td><td class="dt__td" data-label="Status"><span class="pill pill--ready">On the folio at check-in</span></td></tr>'
           '<tr><td class="dt__td nw" data-label="Ledger" data-t><b>ADV-0008</b></td><td class="dt__td" data-label="Type">Advance</td><td class="dt__td" data-label="Guest or company">Infopark Tech Solutions – training batch</td><td class="dt__td nw" data-label="Room">20 rooms (group)</td>'
           '<td class="dt__td nw num" data-label="Check-in">26-10-2026</td><td class="dt__td dt__td--right nw num" data-label="Advance received">₹1,00,000</td><td class="dt__td" data-label="Status"><span class="pill pill--tentative">Waiting for check-in</span></td></tr>'
           '<tr><td class="dt__td nw" data-label="Ledger" data-t><b>ADV-0009</b></td><td class="dt__td" data-label="Type">Room ledger</td><td class="dt__td" data-label="Guest or company">Dr Ranjan</td><td class="dt__td nw" data-label="Room">Room 111</td>'
           '<td class="dt__td nw num" data-label="Check-in">21-10-2026</td><td class="dt__td dt__td--right nw num" data-label="Advance received">₹20,000</td><td class="dt__td" data-label="Status"><span class="pill pill--occupied">Applied to the folio</span></td></tr>'
           '</tbody></table></div>'
           '<p class="field__hint">The City Ledger tracks amounts that are unpaid or sold on credit. An advance or a room ledger is kept separately under the guest or the company name – it is never created against an account that already exists – and the outstanding amount and every settlement are tracked against it. A receipt is issued for each advance (FN-04).</p></section>'
           % (svg('banknote', 16), svg('plus', 14)))
    k = s.find('<details class="hk-sys"')
    s = s[:k] + adv + '\n          ' + s[k:]
    fl = (field('Ledger type', 'cl-t', 'type', 'select', ['Advance for a booking', 'Room ledger – a particular room', 'Company / agent credit account'], fw='s', req=True) +
          field('Guest or company name', 'cl-n', 'name', req=True, fw='l', hint='The system checks the name, GSTIN and booking number against the 10 existing accounts – a duplicate is not created') +
          field('Booking / group no.', 'cl-b', 'booking', fw='s', ph='For example FK10006') + field('Room', 'cl-r', 'room', fw='x', ph='517') +
          field('Check-in date', 'cl-d', 'checkin', 'date', fw='s', value='2026-10-26') + field('Advance amount (₹)', 'cl-a', 'amount', 'number', fw='s', req=True) +
          field('Mode', 'cl-m', 'mode', 'select', ['Bank transfer', 'UPI', 'Card', 'Cheque', 'Cash'], fw='s') + field('Reference', 'cl-f', 'ref', fw='s', ph='UTR / cheque no.'))
    mod = modal('cl-adv', 'New advance / room ledger', 'Only Finance can record advance payments. If the advance was forgotten before the guest arrived, Finance creates it here and it is waiting on the folio at check-in.',
                '<div class="s-grid2">%s</div><p class="field__hint">A receipt is created with the ledger and printed from FN-O02.</p>' % fl,
                foot='<a class="btn" href="#main">Cancel</a><a class="btn btn--primary" href="#flow-done">Create ledger and receipt</a>', size='modal--lg', code='FN-P01', close='#main')
    k = s.rfind('</main>')
    s = s[:k] + mod + s[k:]
    s = ensure_flow_done(s)
    wr(P, s)
print('city ledger ok')

# FN-03 pages: Receipt on every ledger; FN-04 banner
for f in sorted(glob.glob(ROOT + '/receivables-payables-and-banking/fn-03-account-ledger/*.html')):
    rel = os.path.relpath(f, ROOT).replace(os.sep, '/')
    s = rd(rel)
    if 'fn-04-receipt/' in s[s.find('page-header__actions'):s.find('page-header__actions') + 1500] or 'page-header__actions' not in s:
        continue
    k = s.find('<div class="page-header__actions">') + len('<div class="page-header__actions">')
    s = s[:k] + '<a class="btn btn--primary" href="/receivables-payables-and-banking/fn-04-receipt/" data-leads-to="FN-04">Receipt</a>' + s[k:]
    wr(rel, s)
P = 'receivables-payables-and-banking/fn-04-receipt/index.html'
s = rd(P)
if 'data-code="FN-04-rule"' not in s:
    ban = ('<div class="fd-banner fd-banner--info" data-code="FN-04-rule">%s<div class="fd-banner__t"><strong>Only Finance records advance payments</strong>An advance is received against a booking, a room ledger or a company account (City Ledger, FN-02); a receipt is issued for every one.</div></div>' % svg('user-check', 20))
    m = s.find('<main'); k = s.find('</header>', m) + 9
    s = s[:k] + '\n          ' + ban + s[k:]
    wr(P, s)
print('FN-03/04 ok')
