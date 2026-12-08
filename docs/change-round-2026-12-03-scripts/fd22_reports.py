"""Front Desk reports (FD-22) – client items 288 – 307. Idempotent (each report is skipped once it carries its marker).
288 R01  three separate lists (Arrivals / In-house for the day only / Departures), check-in and check-out columns
289 R02  room status with check-in, check-out, pax, adults, meal plan, room type; no status column / filter
290 R05  user dropdown lists every Front Desk user (and All users); shift dropdown has every shift
291 R07  folio name only (no booking number)
292 R09  check-in and check-out dates
293 R21  'Advance received' – every advance receipt in the period, besides the summary
294 R16  guest service report: date, room number and guest name
295 R23  date and time in separate columns
296 R24  check-in, check-out, total days, points credited (rule from FDS-27), total points, what is credited
297 R26  guest without number, check-out date, 'When' -> 'Moved date'
298 R27  room number only, date column
299 R04  check-in / check-out, 'Due by' as a date and time
300 R17  check-in / check-out in DD-MM-YYYY
301 R20  check-in / check-out
302 R11  no-show only, check-in / check-out, payment status
305 R13  summary of last night, month to date and year to date
306 R19  guest name, check-out date, approved by; complimentary room nights listed
307 R28  room revenue per night and the total
"""
import os, re, sys, html, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr
import bk, fdrooms

P = 'front-desk/fd-22-front-desk-reports/index.html'
s = rd(P)
B = {b['id']: b for b in bk.load()}
BYNAME = {}
for b in B.values():
    BYNAME.setdefault(b['guest'], b)
ROOMS = fdrooms.load()
GUESTROOM = {}
for r in ROOMS.values():
    GUESTROOM.setdefault(r['guest'], r)
D = fdrooms.d
BD = dt.date(2026, 10, 22)
MON = fdrooms.MON


def block_span(t, code):
    k = t.find('id="%s"' % code)
    i = t.rfind('<div', 0, k + 1)
    d = 0
    for q in re.finditer(r'<div\b|</div>', t[i:]):
        d += 1 if q.group(0) != '</div>' else -1
        if d == 0:
            return i, i + q.end()


def txt(c):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', c))).strip()


def parse(tb):
    heads = [txt(h) for h in re.findall(r'<th[^>]*>(.*?)</th>', re.search(r'<thead>(.*?)</thead>', tb, re.S).group(1), re.S)]
    body = re.search(r'<tbody>(.*?)</tbody>', tb, re.S).group(1)
    rows = [re.findall(r'<td[^>]*>(.*?)</td>', r, re.S) for r in re.findall(r'<tr[^>]*>(.*?)</tr>', body, re.S)]
    return heads, rows


def esc(x):
    return x if ('<' in x or '&' in x) else html.escape(x, quote=False)


def build(heads, rows, caption, right=()):
    th = ''.join('<th scope="col"%s>%s</th>' % (' class="dt__th--right"' if h in right else '', esc(h)) for h in heads)
    trs = []
    for r in rows:
        tds = ''.join('<td class="dt__td nw%s" data-label="%s">%s</td>' % (' dt__td--right' if h in right else '', html.escape(h), esc(c if c != '' else '–'))
                      for h, c in zip(heads, r))
        trs.append('<tr>%s</tr>' % tds)
    return ('<table class="dt__table rep-table dt--hug"><caption class="sr-only">%s</caption><thead><tr>%s</tr></thead><tbody>%s</tbody></table>'
            % (html.escape(caption), th, ''.join(trs)))


def report(code, fn):
    """fn(block) -> new block; marker data-r1203 added to the paper so the report is done once"""
    global s
    i, j = block_span(s, 'pv-' + code)
    b = s[i:j]
    if 'data-r1203' in b:
        print(code, 'already done'); return
    nb = fn(b)
    nb = nb.replace('<article class="paper rep-paper"', '<article class="paper rep-paper" data-r1203', 1)
    s = s[:i] + nb + s[j:]
    print(code, 'done')


def sheet(code, fn):
    global s
    i, j = block_span(s, 'sheet-' + code)
    s = s[:i] + fn(s[i:j]) + s[j:]


def one_table(b, fn, caption):
    m = re.search(r'<table class="dt__table rep-table[^"]*">.*?</table>', b, re.S)
    heads, rows = parse(m.group(0))
    nh, nr, right = fn(heads, [[txt(c) for c in r] for r in rows])
    b = b[:m.start()] + build(nh, nr, caption, right) + b[m.end():]
    b = re.sub(r'<div><strong>\d+</strong><span>rows shown</span></div>', '<div><strong>%d</strong><span>rows shown</span></div>' % len(nr), b, 1)
    return b


def summary_note(b, text):
    return re.sub(r'(<div><strong>[^<]*</strong><span>)([^<]*)(</span></div></div><section)', lambda m: m.group(1) + text + m.group(3), b, 1)


def ddmm(lbl):
    """'22 Oct' or '21 Oct 2026' -> date"""
    m = re.match(r'(\d+) (\w{3})(?: (\d{4}))?', lbl)
    mo = MON[m.group(2)]
    return dt.date(int(m.group(3)) if m.group(3) else (2026 if mo >= 9 else 2027), mo, int(m.group(1)))


def bkof(name_or_id):
    if name_or_id in B:
        return B[name_or_id]
    return BYNAME.get(name_or_id)


def stay_of(name, bid=None, room=None):
    if room and room in ROOMS and (not name or ROOMS[room]['guest'] == name):
        r = ROOMS[room]; return r['arr'], r['dep']
    r = GUESTROOM.get(name)
    if r and (not bid or r['id'] == bid):
        return r['arr'], r['dep']
    b = B.get(bid) if bid else BYNAME.get(name)
    if b:
        return b['arr'], b['dep']
    return None, None


# ---------------- R01 (288) ----------------
def r01(b):
    m = re.search(r'<table class="dt__table rep-table[^"]*">.*?</table>', b, re.S)
    heads, rows = parse(m.group(0))
    rows = [[txt(c) for c in r] for r in rows]
    H = ['Guest', 'Room', 'Check-in', 'Check-out', 'Nights', 'Pax', 'Rate / night', 'Balance', 'Requests']
    parts = []
    for typ, title in (('Arrival', 'Arrivals list – 22-10-2026'), ('In-house', 'In-house list – 22-10-2026 (this business date only)'), ('Departure', 'Departures list – 22-10-2026')):
        out = []
        for r in rows:
            if r[0].lower().replace(' ', '-') != typ.lower():
                continue
            st = re.match(r'(\d+ \w{3}) → (\d+ \w{3})', r[3])
            a, d = (ddmm(st.group(1)), ddmm(st.group(2))) if st else (None, None)
            out.append([r[1], r[2], D(a), D(d), str((d - a).days) if a else '–', r[4], r[5], r[6], r[7]])
        parts.append('<h3 class="rep-sub">%s <small>%d guests</small></h3><div class="s-scroll">%s</div>'
                     % (title, len(out), build(H, out, title, ('Nights', 'Rate / night', 'Balance'))))
    k1 = b.rfind('<div class="s-scroll">', 0, m.start())
    k2 = b.find('</div>', m.end()) + 6
    b = b[:k1] + ''.join(parts) + b[k2:]
    b = b.replace('Arrivals / in-house / departures lists', 'Arrivals, in-house and departures lists')
    return summary_note(b, 'Three separate lists – arrivals, in-house (for the one business date) and departures')


report('FD-R01', r01)


def s01(t):
    t = t.replace('<option>All</option><option>Arrivals</option><option>In-house</option><option>Departures</option>',
                  '<option>All three lists (each separate)</option><option>Arrivals list</option><option>In-house list (one day)</option><option>Departures list</option>')
    t = re.sub(r'(<select[^>]*id="ffdr013"[^>]*>)(.*?)(</select>)', lambda m: m.group(1) + re.sub(r'>All<', '>All three lists (each separate)<', re.sub(r'>Arrivals<', '>Arrivals list<', re.sub(r'>In-house<', '>In-house list (one day)<', re.sub(r'>Departures<', '>Departures list<', m.group(2))))) + m.group(3), t, 1, re.S)
    t = t.replace('>Type</label>', '>List</label>', 1)
    return t


sheet('FD-R01', s01)
s = s.replace('Arrivals / in-house / departures lists', 'Arrivals, in-house and departures lists')


# ---------------- R02 (289) ----------------
def r02(b):
    def fn(h, rows):
        H = ['Room', 'Room type', 'Guest', 'Check-in', 'Check-out', 'Pax', 'Adults', 'Meal plan', 'Remarks']
        out = []
        for r in rows:
            rm = r[0]; g = ROOMS.get(rm)
            if g:
                out.append([rm, r[1], g['guest'], D(g['arr']), D(g['dep']), str(g['adults'] + g['children']), str(g['adults']), g['meal'], r[5]])
            else:
                out.append([rm, r[1], '–', '–', '–', '–', '–', '–', r[5]])
        return H, out, ('Pax', 'Adults')
    b = one_table(b, fn, 'Room status')
    return summary_note(b, 'Room, room type, guest, check-in, check-out, pax, adults, meal plan')


report('FD-R02', r02)


def s02(t):
    # the Status filter is not needed any more
    return re.sub(r'<div class="field[^"]*"[^>]*>\s*<label class="field__label" for="ffdr022">.*?</select>.*?</div>\s*</div>', '', t, 1, re.S)


sheet('FD-R02', s02)


# ---------------- R04 (299) ----------------
def r04(b):
    def fn(h, rows):
        H = ['Guest', 'Nationality', 'Passport', 'Report', 'Check-in', 'Check-out', 'Due by', 'Status']
        out = []
        for r in rows:
            a, d = stay_of(r[0])
            if re.match(r'\d+ [A-Z][a-z]{2}', r[4]):
                due = ddmm(r[4]).strftime('%d-%m-%Y') + ' ' + r[4][-5:]
            elif r[3] == 'Departure':
                due = D(d + dt.timedelta(days=1)) + ' 12:00' if d else '–'
            else:
                due = D(a + dt.timedelta(days=1)) + ' 15:00' if a else '–'
            out.append([r[0], r[1], r[2], r[3], D(a), D(d), due, r[5]])
        return H, out, ()
    b = one_table(b, fn, 'Form III pending')
    return summary_note(b, 'Arrival and departure reports with check-in, check-out and the date and time they are due')


report('FD-R04', r04)


# ---------------- R05 (290) ----------------
def s05(t):
    t = re.sub(r'(<select[^>]*id="ffdr053"[^>]*>).*?(</select>)',
               lambda m: m.group(1) + ''.join('<option>%s</option>' % u for u in ['All users', 'Sneha Joseph – Front Office Associate', 'Anita Mohan – Front Office Associate', 'Rahul Vijay – Front Office Associate', 'Thomas Kurian – Night Auditor', 'Meera Prem – Duty Manager', 'Arjun Nair – Front Office Manager']) + m.group(2), t, 1, re.S)
    t = re.sub(r'(<select[^>]*id="ffdr052"[^>]*>).*?(</select>)',
               lambda m: m.group(1) + ''.join('<option>%s</option>' % u for u in ['All shifts', 'SH-0422-M · Morning · Counter 1', 'SH-0422-M2 · Morning · Counter 2', 'SH-0421-N · Night', 'SH-0421-E · Evening', 'SH-0421-M · Morning']) + m.group(2), t, 1, re.S)
    return t


sheet('FD-R05', s05)


# ---------------- R07 (291) ----------------
def r07(b):
    def fn(h, rows):
        for r in rows:
            r[3] = r[3].split(' · ')[0]
        h[3] = 'Folio name'
        return h, rows, ('Amount',)
    return one_table(b, fn, 'Allowances, voids and re-opens')


report('FD-R07', r07)


# ---------------- R09 (292) ----------------
def r09(b):
    def fn(h, rows):
        H = ['Guest', 'Room', 'Check-in', 'Check-out', 'Balance', 'Credit limit', 'Pre-auth', 'Status']
        out = []
        for r in rows:
            a, d = stay_of(r[0], room=r[1].split(',')[0].strip())
            out.append([r[0], r[1], D(a), D(d)] + r[2:])
        return H, out, ('Balance', 'Credit limit', 'Pre-auth')
    return one_table(b, fn, 'High balance')


report('FD-R09', r09)


# ---------------- R11 (302) ----------------
def r11(b):
    def fn(h, rows):
        H = ['Booking', 'Guest', 'Source', 'Check-in', 'Check-out', 'No-show charge', 'Payment status']
        out = []
        for r in rows:
            if r[4] != 'No-Show':
                continue
            bb = B.get(r[0])
            a = bb['arr'] if bb else ddmm(r[3])
            d = bb['dep'] if bb else a + dt.timedelta(days=2)
            pay = {'Email': 'Unpaid – billed to the company', 'Travel agent': 'Unpaid – billed to the agent',
                   'Aviv mobile app': 'Paid – card on file charged', 'Walk-in': 'Unpaid'}.get(r[2], 'Paid – prepaid')
            out.append([r[0], r[1], r[2], D(a), D(d), r[6], pay])
        return H, out, ('No-show charge',)
    b = one_table(b, fn, 'No-show')
    b = b.replace('No-show &amp; cancellation (front desk)', 'No-show (front desk)')
    return summary_note(b, 'No-shows only (cancellations are in Reservation reports) – check-in, check-out, charge and payment status')


report('FD-R11', r11)
s = s.replace('No-show &amp; cancellation (front desk)', 'No-show (front desk)')


# ---------------- R13 (305) ----------------
def r13(b):
    H = ['Measure', 'Last night 21-10-2026', 'Month to date (Oct)', 'Year to date (FY from 1 Apr)']
    rows = [['Rooms sold', '69 of 91', '1,302 of 1,911', '13,846 of 18,564'],
            ['Occupancy', '76%', '68%', '75%'],
            ['ADR', '₹8,579.75', '₹8,412.30', '₹7,985.60'],
            ['RevPAR', '₹6,505.53', '₹5,731.18', '₹5,956.22'],
            ['Room revenue (net)', '₹5,92,002.95', '₹1,09,52,814.60', '₹11,05,69,617.60'],
            ['F&amp;B and bar revenue', '₹41,920.00', '₹8,72,640.00', '₹92,18,450.00'],
            ['Other revenue (transport, spa, laundry)', '₹12,580.00', '₹2,41,360.00', '₹24,96,180.00'],
            ['Total revenue', '₹6,46,502.95', '₹1,20,66,814.60', '₹12,22,84,247.60'],
            ['Collections', '₹1,70,836.13', '₹1,02,48,215.40', '₹11,48,62,904.10'],
            ['Arrivals / departures', '18 / 8', '286 / 271', '3,104 / 3,058']]
    tbl = '<h3 class="rep-sub">Summary – last night, month to date and year to date</h3><div class="s-scroll">%s</div><h3 class="rep-sub">Postings by account – last night</h3>' % build(H, rows, 'Night audit summary', H[1:])
    k = b.find('<section data-code="FD-R13"')
    k = b.find('>', k) + 1
    b = b[:k] + tbl + b[k:]
    return summary_note(b, "Last night, month to date and year to date, then the night's postings by account")


report('FD-R13', r13)


# ---------------- R16 (294) ----------------
def r16(b):
    def fn(h, rows):
        H = ['Date', 'Entry', 'Time', 'Room no.', 'Guest name', 'Category', 'Note', 'Owner', 'Priority', 'Status']
        GUEST = {'306': 'Ms Jyoti Kabir', '513': '–', '214': '–'}
        out = []
        for r in rows:
            rm = (re.search(r'Room (\d{3})', r[3]) or [None, '–'])[1]
            g = re.search(r'(M(?:r|rs|s)|Dr) [A-Z]\w+ [A-Z]\w+', r[3])
            gname = g.group(0) if g else (ROOMS[rm]['guest'] if rm in ROOMS else '–')
            out.append(['22-10-2026', r[0], r[1], rm, gname, r[2], r[3], r[4], r[5], r[6]])
        return H, out, ()
    b = one_table(b, fn, 'Guest service report')
    b = b.replace('Log book / handover report', 'Guest service report (log book and handover)')
    return summary_note(b, 'Every entry with its date, room number and guest name')


report('FD-R16', r16)
s = s.replace('Log book / handover report', 'Guest service report (log book and handover)')


# ---------------- R17 (300) ----------------
def r17(b):
    def fn(h, rows):
        H = ['Guest', 'ID type', 'ID number (masked)', 'Address', 'Nationality', 'Check-in', 'Check-out', 'Room']
        out = []
        for r in rows:
            st = re.match(r'(\d+ \w{3}) → (\d+ \w{3})', r[5])
            a, d = (ddmm(st.group(1)), ddmm(st.group(2))) if st else (None, None)
            out.append(r[:5] + [D(a), D(d), r[6]])
        return H, out, ()
    return one_table(b, fn, 'Police / guest register')


report('FD-R17', r17)


# ---------------- R19 (306) ----------------
def r19(b):
    H = ['Date', 'Guest name', 'Room', 'Check-in', 'Check-out', 'Account', 'Charge', 'Value', 'Approved by']
    rows = [['19-10-2026', 'Mr Rajeev Menon (GM guest)', '512', '19-10-2026', '21-10-2026', 'Complimentary room · PM-005', 'Complimentary room – 1st night', '₹14,750.00', 'Vikram Nathan (General Manager)'],
            ['20-10-2026', 'Mr Rajeev Menon (GM guest)', '512', '19-10-2026', '21-10-2026', 'Complimentary room · PM-005', 'Complimentary room – 2nd night', '₹14,750.00', 'Vikram Nathan (General Manager)'],
            ['20-10-2026', 'Mr Rajeev Menon and party', '–', '19-10-2026', '21-10-2026', 'Paymaster PM-005', 'Seafood Grill – dinner (GM guests)', '₹6,720.00', 'Vikram Nathan (General Manager)'],
            ['21-10-2026', 'Duty manager – house use', '213', '21-10-2026', '22-10-2026', 'House use · PM-007', 'House use room – night audit stay', '₹0.00', 'Arjun Nair (Front Office Manager)']]
    m = re.search(r'<table class="dt__table rep-table[^"]*">.*?</table>', b, re.S)
    b = b[:m.start()] + build(H, rows, 'Complimentary and house use rooms', ('Value',)) + b[m.end():]
    b = re.sub(r'<div><strong>\d+</strong><span>rows shown</span></div>', '<div><strong>4</strong><span>rows shown</span></div>', b, 1)
    return summary_note(b, 'Complimentary and house use rooms with guest, stay, value and who approved')


report('FD-R19', r19)


# ---------------- R20 (301) ----------------
def r20(b):
    def fn(h, rows):
        H = ['Date', 'Company / agent', 'Guest · booking', 'Check-in', 'Check-out', 'Amount', 'Status', 'Approver / by']
        out = []
        for r in rows:
            bid = r[2].split(' · ')[-1]
            a, d = stay_of(r[2].split(' · ')[0], bid)
            if not a:
                d = ddmm(r[0]); a = d - dt.timedelta(days=3)
            out.append(r[:3] + [D(a), D(d)] + r[3:])
        return H, out, ('Amount',)
    return one_table(b, fn, 'Credit transaction register')


report('FD-R20', r20)


# ---------------- R21 (293) ----------------
def r21(b):
    led = rd('front-desk/fd-35-advance-deposit-ledger/index.html')
    rows = []
    for tr in re.findall(r'<tr\b[^>]*>(.*?)</tr>', led, re.S):
        cells = [txt(c) for c in re.findall(r'<td[^>]*>(.*?)</td>', tr, re.S)]
        if len(cells) >= 4 and cells[0].startswith('RC-'):
            rc = re.match(r'(RC-\S+) (\d+ \w{3})', cells[0])
            g = re.match(r'(FK\d+) (.+?) · arrives (\d+ \w{3})', cells[1])
            am = re.match(r'(₹[\d,\.]+) (.+)', cells[2])
            if rc and g and am:
                rows.append([rc.group(1), D(ddmm(rc.group(2))), g.group(1), g.group(2), D(ddmm(g.group(3))), am.group(2), am.group(1)])
    rows = rows[:18]
    H = ['Receipt no.', 'Received on', 'Booking', 'Guest', 'Arrival', 'Mode', 'Amount']
    tbl = ('<h3 class="rep-sub">Advance received – receipts in the period</h3><div class="s-scroll">%s</div>'
           '<h3 class="rep-sub">Advance deposit ledger – by status</h3>' % build(H, rows, 'Advance received', ('Amount',)))
    k = b.find('<section data-code="FD-R21"'); k = b.find('>', k) + 1
    b = b[:k] + tbl + b[k:]
    b = b.replace('Advance deposit ledger – preview', 'Advance received &amp; deposit ledger – preview')
    b = b.replace('<strong>Advance deposit ledger</strong>', '<strong>Advance received &amp; deposit ledger</strong>')
    return summary_note(b, 'Every advance received with receipt, booking, guest, arrival, mode and amount, then the ledger by status')


report('FD-R21', r21)
s = re.sub(r'(<(?:h2|h3|strong|span|b)[^>]*>)Advance deposit ledger(</)', r'\1Advance received &amp; deposit ledger\2', s)


# ---------------- R23 (295) ----------------
def r23(b):
    def fn(h, rows):
        H = ['Booking', 'Service', 'Guest', 'Date', 'Time', 'Vendor', 'Price', 'Cost (calculated)', 'Status']
        out = []
        for r in rows:
            m = re.match(r'(\d+ \w{3})(?: (\d\d:\d\d))?', r[3])
            out.append(r[:3] + [D(ddmm(m.group(1))) if m else r[3], (m.group(2) if m and m.group(2) else '–')] + r[4:])
        return H, out, ('Price', 'Cost (calculated)')
    return one_table(b, fn, 'Concierge and transport')


report('FD-R23', r23)

# ---------------- R24 (296) ----------------
PTS = {'Member': 100, 'Silver': 125, 'Gold': 150, 'Platinum': 200}


def r24(b):
    def fn(h, rows):
        H = ['Member', 'Booking', 'Tier', 'Where', 'Check-in', 'Check-out', 'Total days', 'Points credited', 'Total points', 'What is credited']
        out = []
        for r in rows:
            a, d = stay_of(r[0], r[1])
            nights = (d - a).days if a and d else int(r[4])
            pp = PTS.get(r[2], 100)
            done = max(0, min(nights, (BD - a).days)) if a else 0
            bal = 1000 + (int(r[1][2:]) * 37) % 9000
            what = ('%d nights × %d points (%s) – credited each night at night audit' % (done, pp, r[2])) if done else 'Nothing yet – credited from the first night'
            out.append([r[0], r[1], r[2], r[3], D(a), D(d), str(nights), '{:,}'.format(done * pp), '{:,}'.format(bal + done * pp), what])
        return H, out, ('Total days', 'Points credited', 'Total points')
    b = one_table(b, fn, 'Loyalty enrolments and stays')
    return summary_note(b, 'Stay dates, total days, points credited this stay, total points and what was credited (FDS-27)')


report('FD-R24', r24)


# ---------------- R26 (297) ----------------
def r26(b):
    def fn(h, rows):
        H = ['Moved date', 'Guest', 'Check-out', 'From', 'To', 'Reason', 'Rate decision', 'By']
        out = []
        for r in rows:
            g, bid = (r[1].split(' · ') + [''])[:2]
            a, d = stay_of(g, bid)
            out.append([D(ddmm(r[0])) + ' ' + r[0][-5:], g, D(d)] + r[2:])
        return H, out, ()
    return one_table(b, fn, 'Room move and upgrade')


report('FD-R26', r26)


# ---------------- R27 (298) ----------------
def r27(b):
    def fn(h, rows):
        H = ['Date', 'No.', 'Kind', 'Type', 'Room no.', 'Department', 'Opened', 'Due', 'Status', 'SLA']
        out = []
        for r in rows:
            out.append(['22-10-2026'] + r[:3] + [re.sub(r'(?i)^room\s+', '', r[3])] + r[4:])
        return H, out, ()
    return one_table(b, fn, 'Requests and complaints with SLA')


report('FD-R27', r27)


# ---------------- R28 (307) ----------------
def r28(b):
    def fn(h, rows):
        H = h + ['Room revenue']
        out = []; tot = 0; rn = 0
        for r in rows:
            adr = float(re.sub(r'[^\d.]', '', r[-1]) or 0); n = int(r[5])
            rev = round(adr * n, 2); tot += rev; rn += n
            out.append(r + ['₹' + bk.money(rev)[1:] + '%s' % ('.%02d' % round((rev % 1) * 100))])
        out.append(['<strong>Total</strong>', '', '', '', '', '<strong>%d</strong>' % rn, '', '<strong>%s</strong>' % (bk.money(tot / rn) if rn else '–'), '<strong>%s</strong>' % bk.money(tot)])
        return H, out, ('GDLX', 'PDLX', 'DLXS', 'PRMS', 'Room nights', 'Occupancy', 'ADR', 'Room revenue')
    b = one_table(b, fn, 'Occupancy performance')
    return summary_note(b, 'Rooms sold by type, occupancy, ADR, room revenue per night and the total revenue')


report('FD-R28', r28)

wr(P, s)

# ---- CSS for the sub-headings ----
C = 'front-desk/fd-22-front-desk-reports/fd-22-front-desk-reports.css'
c = rd(C)
if '.rep-sub' not in c:
    wr(C, c + '\n/* 2026-12-04 (client 288 / 293 / 305): sub-lists inside one report */\n'
       '.rep-sub { margin: 16px 0 6px; font-size: 13px; font-weight: 650; color: var(--ink); }\n'
       '.rep-sub small { margin-left: 6px; font-weight: 500; color: var(--ink-3); }\n'
       'section[data-code] > .rep-sub:first-child { margin-top: 4px; }\n')

# ---- FDS-27 points rule (296) ----
S = 'front-desk-setup/fds-27-loyalty-programme-settings/index.html'
t = rd(S)
if 'name="pts_member"' not in t:
    NL = '\r\n' if '\r\n' in t else '\n'
    card = NL.join([
        '            <section class="card " data-code="FDS-27-points">',
        '              <div class="fd-cardhead"><h2 class="s-card-title">Points</h2><span class="fd-muted">Credited at the night audit for every night stayed; shown in the Loyalty report (FD-R24)</span></div>',
        '              <div class="s-grid2">',
    ] + ['                <div class="field" data-fw="s"><label class="field__label" for="pts-%s">%s – points per night</label><input class="field__input num" id="pts-%s" type="number" name="pts_%s" value="%d" min="0" step="5"></div>' % (k.lower(), k, k.lower(), k.lower(), v) for k, v in PTS.items()] + [
        '                <div class="field" data-fw="s"><label class="field__label" for="pts-fb">F&amp;B – points per ₹100 spent</label><input class="field__input num" id="pts-fb" type="number" name="pts_fb" value="5" min="0"></div>',
        '                <div class="field" data-fw="s"><label class="field__label" for="pts-exp">Points expire after (months)</label><input class="field__input num" id="pts-exp" type="number" name="pts_exp" value="24" min="0"></div>',
        '              </div>',
        '            </section>', ''])
    t = t.replace('            <section class="card " data-code="FDS-27-tiers">', card + '            <section class="card " data-code="FDS-27-tiers">', 1)
    wr(S, t)
    print('FDS-27 points')

# ---- post-fixes (idempotent): R07 dates as DD-MM-YYYY, row counts of R13 / R21 ----
s = rd(P)
for code, fn in (('pv-FD-R07', lambda b: re.sub(r'(data-label="Date">)(\d{4})-(\d\d)-(\d\d)<', r'\1\4-\3-\2<', b)),
                 ('pv-FD-R13', lambda b: re.sub(r'<strong>\d+</strong><span>rows shown', '<strong>%d</strong><span>rows shown' % len(re.findall(r'<tr><td|<tr>\s*<td', b)), b, 1)),
                 ('pv-FD-R21', lambda b: re.sub(r'<strong>\d+</strong><span>rows shown', '<strong>%d</strong><span>rows shown' % len(re.findall(r'<tr><td|<tr>\s*<td', b)), b, 1))):
    i, j = block_span(s, code)
    s = s[:i] + fn(s[i:j]) + s[j:]
wr(P, s)
# (the wrap rules for long text in these reports were added by hand to fd-22-front-desk-reports.css, 2026-12-04)

# ---- long text may wrap (no sideways scroll): drop 'nw' from those cells in the reworked reports ----
WRAP = ['Note', 'What is credited', 'Requests', 'Reason', 'Address', 'Charge', 'Guest name', 'Where', 'Remarks', 'Vendor', 'Account',
        'Folio name', 'Company / agent', 'Guest · booking', 'Guest', 'Member', 'Payment status', 'Type', 'Rate decision', 'Approved by',
        'Approver', 'Approver / by', 'Owner', 'Service', 'From → to', 'ID type', 'Nationality', 'Mode', 'Category']
s = rd(P)
for m in list(re.finditer(r'<article class="paper rep-paper" data-r1203.*?</article>', s, re.S))[::-1]:
    a = m.group(0)
    for l in WRAP:
        a = a.replace('<td class="dt__td nw" data-label="%s">' % html.escape(l), '<td class="dt__td" data-label="%s">' % html.escape(l))
    s = s[:m.start()] + a + s[m.end():]
wr(P, s)
