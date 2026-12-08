"""Item 206: RS-04 Availability Chart – available rooms first. In every month of both pages the 'Availability'
block (Available rooms) and the 'Available by room type' block move to the top of the chart, above House /
Occupancy / Arrivals. Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

ROW = re.compile(r'[ \t]*<tr[^>]*>(?:(?!</tr>).)*</tr>\s*', re.S)


def blocks(body):
    out, cur = [], None
    for m in ROW.finditer(body):
        r = m.group(0)
        if re.match(r'\s*<tr class="avc-g"', r):
            cur = [re.sub(r'<[^>]+>', '', r).strip(), []]
            out.append(cur)
        if cur is None:
            return None
        cur[1].append(r)
    return out


def fix(m):
    body = m.group(1)
    bl = blocks(body)
    if not bl or bl[0][0] == 'Availability' or not any(b[0] == 'Availability' for b in bl):
        return m.group(0)
    first = [b for b in bl if b[0] in ('Availability', 'Available by room type')]
    rest = [b for b in bl if b not in first]
    lead = body[:len(body) - len(body.lstrip())]
    return '<tbody>' + lead + ''.join(''.join(b[1]) for b in first + rest) + '</tbody>'


for p in ('reservation/rs-04-availability-and-rate-search/index.html', 'reservation/rs-04-availability-and-rate-search/availability-chart.html'):
    s = rd(p)
    t, n = re.subn(r'<tbody>(.*?)</tbody>', fix, s, flags=re.S)
    assert len(t) == len(s) or abs(len(t) - len(s)) < 50, (len(t), len(s))
    wr(p, t)
    print(p, n, len(s), len(t))
