"""Item 243: RV-02 Business on the Books by date (next 30 days) – no revenue column; ARR (average room rate) as the
hotel commonly reads it. Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr
P = 'revenue-management/rv-02-business-on-the-books/index.html'
s = rd(P)
s = s.replace('<th scope="col" class="dt__th--right">Revenue · ADR</th>', '<th scope="col" class="dt__th--right">ARR</th>', 1)
s, n = re.subn(r'<td class="dt__td dt__td--right nw num" data-label="Revenue · ADR" data-w2>₹[\d,]+<span class="fd-sub">ADR (₹[\d,]+)</span></td>',
               r'<td class="dt__td dt__td--right nw num" data-label="ARR" data-w2>\1</td>', s)
wr(P, s)
print('rows', n, 'left', s.count('Revenue · ADR'))
