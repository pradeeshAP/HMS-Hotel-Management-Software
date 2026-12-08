"""Item 183: RS-20 Approvals – every request has a View button (cards: Review -> View; history table: View column
opening the request's detail drawer). Idempotent."""
import sys, os, re
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr
p = 'reservation/rs-20-approvals/index.html'
s = rd(p)
s, n1 = re.subn(r'(href="#RS-20-D-AP-\d+"[^>]*>(?:<svg.*?</svg>)?)Review(</a>)', r'\1View\2', s, flags=re.S)
s = s.replace('>Review next · ', '>View next · ')
D = {m.group(2): m.group(1) for m in re.finditer(r'id="(RS-20-D-AP-\d+)-t">[^<]*</h2>\s*<p[^>]*>(FK\d+)', s)}
i = s.find('Approval history')
t0 = s.find('<thead', i); t1 = s.find('</tbody>', t0)
tb = s[t0:t1]
n2 = 0
if 'data-label="View"' not in tb:
    tb = tb.replace('</tr>\n                      </thead>', '  <th scope="col" class="dt__th--right">View</th>\n                        </tr>\n                      </thead>', 1)
    def row(m):
        global n2
        bid = re.search(r'data-label="Booking"[^>]*>(FK\d+)<', m.group(0)).group(1)
        n2 += 1
        return m.group(0)[:-5] + '  <td class="dt__td dt__td--right" data-label="View"><a class="btn btn--xs" href="#%s">View</a></td>\n                        </tr>' % D[bid]
    tb = re.sub(r'<tr style=[^>]*>.*?</tr>', row, tb, flags=re.S)
    s = s[:t0] + tb + s[t1:]
wr(p, s)
print('Review->View', n1, '; history View links', n2)
