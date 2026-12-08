"""Item 191: RS-06 Reservations list – a booking of 2 or more rooms is listed as one row per room, under the
guest's name ('Room 1 of 3'), each with its room type, room number and share of the total and balance.
Runs on every table of the page; tab counters follow the rows. Idempotent (rows already split are skipped).
After it: tools/add-table-pager.py --refresh, add-table-sort.py --refresh, add-mobile-cards.py --refresh."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr
import bk

P = 'reservation/rs-06-reservation-search-list/index.html'
s = rd(P)


def paise(t):
    return round(float(re.sub(r'[^\d.]', '', t)) * 100)


def fmt(p):
    r, ps = divmod(p, 100)
    return bk.money(r) + f'.{ps:02d}'


def split_row(row):
    if 'rs6-rm' in row:
        return row
    m = re.search(r'(data-label="Rooms"[^>]*>)([^<]*)(</td>)', row)
    if not m:
        return row
    txt = m.group(2)
    types, _, nos = txt.partition(' · ')
    parts = re.findall(r'(\d+) × (\w+)', types)
    n = sum(int(a) for a, _ in parts)
    if n < 2:
        return row
    rooms = [t for a, t in parts for _ in range(int(a))]
    nos = [x.strip() for x in nos.split(',')] if nos else []
    nos += ['–'] * (n - len(nos))
    tot = re.search(r'(data-label="Total"[^>]*>)([^<]*)(</td>)', row)
    bal = re.search(r'(data-label="Balance"[^>]*>)([^<]*)(</td>)', row)
    tp = paise(tot.group(2)) if tot else 0
    bp = paise(bal.group(2)) if bal else 0
    out = []
    for k in range(n):
        share = lambda p: p // n + (p % n if k == n - 1 else 0)
        r = row
        r = r.replace(m.group(0), m.group(1) + f'1 × {rooms[k]} · {nos[k]}' + m.group(3), 1)
        if tot:
            r = r.replace(tot.group(0), tot.group(1) + fmt(share(tp)) + tot.group(3), 1)
        if bal:
            r = r.replace(bal.group(0), bal.group(1) + fmt(share(bp)) + bal.group(3), 1)
        r = re.sub(r'(</strong></a>)(<br><span class="field__hint">)', r'\1 <span class="rs6-rm">Room %d of %d</span>\2' % (k + 1, n), r, count=1)
        if 'rs6-rm' not in r:  # booking without a hint line
            r = re.sub(r'(data-label="Booking"[^>]*>\s*<a[^>]*><strong>FK\d+</strong></a>)', r'\1 <span class="rs6-rm">Room %d of %d</span>' % (k + 1, n), r, count=1)
        if k:  # one selection checkbox per booking: later rooms get none
            r = re.sub(r'<td class="dt__td nw" data-sel><input type="checkbox" aria-label="Select (FK\d+)"></td>',
                       r'<td class="dt__td nw" data-sel><span class="rs6-sub" aria-label="Room of \1"></span></td>', r, count=1)
        out.append(r)
    return '\n'.join(out)


tabs = []
def tb(m):
    body = m.group(0)
    rows = re.findall(r'(?s)[ \t]*<tr[^>]*>.*?</tr>', body)
    new = body
    for r in rows:
        new = new.replace(r, split_row(r), 1)
    tabs.append(len(re.findall(r'<tr[ >]', new)))
    return new


s = re.sub(r'(?s)<tbody>.*?</tbody>', tb, s)
print('rows per table', tabs)
# the tab counters (first six labels of the list tabs) follow the rows
lst = re.search(r'(?s)<div class="stabs__list" role="tablist">.*?</div>', s)
if lst:
    blk = lst.group(0)
    cnt = iter(tabs)
    blk = re.sub(r'(<i class="stabs__n">)\d+(</i>)', lambda q: q.group(1) + str(next(cnt, q.group(0)[len(q.group(1)):-4])) + q.group(2), blk)
    s = s[:lst.start()] + blk + s[lst.end():]
s = s.replace('<small>Every booking on file</small>', '<small>Every room booked – one line per room</small>')
wr(P, s)
c = 'reservation/rs-06-reservation-search-list/rs-06-reservation-search-list.css'
if os.path.exists(os.path.join(bk.ROOT, c)):
    t = rd(c)
    if '.rs6-rm' not in t:
        t += '\n/* 2026-12-03 (client 191): one line per room */\n.rs6-rm { display: inline-block; margin-left: 6px; padding: 1px 7px; border-radius: 999px; background: color-mix(in srgb, var(--em-600) 10%, #fff); color: var(--em-700, var(--em-600)); font-size: 11px; font-weight: 600; white-space: nowrap; }\n'
        wr(c, t)
