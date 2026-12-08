"""Items 18, 19, 20, 21 on the order page LA-03: three statuses only (Laundry received -> Ready -> Delivered), no
Move to production / Hold / separate Post to folio – Mark delivered bills the guest folio. The guest's photo of the items
comes from the guest mobile app (guest laundry). Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

P = 'laundry/la-03-guest-laundry-order/index.html'
s = rd(P)
if 'data-flow3' in s:
    print('done'); sys.exit()
MAP = {'Picked up': ('recv', 'Laundry received'), 'Received': ('recv', 'Laundry received'), 'In process': ('recv', 'Laundry received'),
       'On hold': ('recv', 'Laundry received'), 'Ready': ('ready', 'Ready'), 'Out for delivery': ('ready', 'Ready'),
       'Delivered': ('billed', 'Delivered'), 'Billed': ('billed', 'Delivered'), 'Cancelled': ('cxl', 'Cancelled')}


def pill(m):
    txt = m.group(3)
    key = 'In process' if txt.startswith('In process') else txt
    if key not in MAP:
        return m.group(0)
    cls, lab = MAP[key]
    return '<span class="pill hk-pill lo--%s">%s%s</span>' % (cls, m.group(2) or '', lab)


s = re.sub(r'<span class="pill hk-pill lo--(\w+)">(<svg.*?</svg>)?([^<]*)</span>', pill, s)
DIS = '<span class="btn  is-disabled" aria-disabled="true" title="%s">%s</span>'


def acts(m):
    blk = m.group(0)
    oid = re.search(r'#(?:saved|held)-(o\d+-\d+)', blk)
    oid = oid.group(1) if oid else ''
    # status of this order = the last pill before the block
    st = re.findall(r'<span class="pill hk-pill lo--(\w+)">', s[max(0, m.start() - 6000):m.start()])
    st = st[-1] if st else 'recv'
    blk = re.sub(r'<span class="btn  is-disabled"[^>]*>(?:<svg.*?</svg>)?Move to production</span>', '', blk)
    blk = re.sub(r'<button class="btn " type="submit" formaction="/laundry/la-04-production-board/[^"]*"[^>]*>(?:<svg.*?</svg>)?Move to production</button>', '', blk)
    blk = re.sub(r'<span class="btn  is-disabled"[^>]*>(?:<svg.*?</svg>)?Post to folio</span>', '', blk)
    blk = re.sub(r'<button class="btn " type="submit" formaction="[^"]*#held-[^"]*"[^>]*>(?:<svg.*?</svg>)?Hold</button>', '', blk)
    ready_btn = '<button class="btn " type="submit" formaction="/laundry/la-02-guest-laundry-orders/#t-ready" data-leads-to="LA-X02">Mark ready</button>'
    dlv_btn = '<a class="btn btn--primary" href="#la-p04" data-leads-to="LA-P04">Mark delivered &amp; bill</a>'
    blk = re.sub(r'(<button class="btn " type="submit" formaction="/laundry/la-o04-delivery-slip/[^"]*"[^>]*>(?:<svg.*?</svg>)?Mark ready</button>|<span class="btn  is-disabled"[^>]*>(?:<svg.*?</svg>)?Mark ready</span>)',
                 ready_btn if st == 'recv' else DIS % ('Already marked ready' if st == 'ready' else 'Delivered and billed', 'Mark ready'), blk, count=1)
    blk = re.sub(r'(<span class="btn  is-disabled"[^>]*>(?:<svg.*?</svg>)?Deliver</span>|<a class="btn[^"]*" href="#la-p04"[^>]*>(?:<svg.*?</svg>)?Deliver</a>|<button class="btn[^"]*"[^>]*>(?:<svg.*?</svg>)?Deliver</button>)',
                 dlv_btn if st == 'ready' else DIS % ('Mark the order ready first' if st == 'recv' else 'Delivered and billed to the folio', 'Mark delivered &amp; bill'), blk, count=1)
    return blk


s = re.sub(r'<div class="lo3-acts">.*?</div>', acts, s, flags=re.S)
# remaining links to the removed screens
s = re.sub(r'<a class="btn " href="/laundry/la-04-production-board/"[^>]*>(?:<svg.*?</svg>)?Production board</a>', '', s, flags=re.S)
s = s.replace('formaction="/laundry/la-05-delivery-and-billing/#delivered-', 'formaction="/laundry/la-02-guest-laundry-orders/#t-dlv" data-o="')
s = s.replace('<li>Move to production; mark ready when packed with the delivery slip.</li><li>Deliver – the charge posts to the folio automatically.</li>',
              '<li>Mark ready when washed, pressed and packed – the laundry associate in charge is told.</li><li>Mark delivered – the associate bills the guest (posted to the guest folio) and delivers.</li>')
# item 18: the photo comes from the guest app
s = re.sub(r'<span class="field__label">Photo of guest list</span><span class="la-ro">(<svg.*?</svg>)?Captured at pickup ([0-9:]+)</span>',
           r'<span class="field__label">Photo of the items</span><span class="la-ro">\1Sent by the guest from the mobile app (guest laundry) at \2</span>', s, flags=re.S)
s = s.replace('<main class="app__content"', '<main data-flow3 class="app__content"', 1)
wr(P, s)
print('LA-03 updated; left:', s.count('Move to production'), s.count('la-04-production'), s.count('la-05-delivery'), s.count('>Hold<'))
