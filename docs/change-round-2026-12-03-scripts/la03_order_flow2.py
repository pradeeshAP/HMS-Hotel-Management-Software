"""Item 19 on LA-03, second pass: every order's buttons are Save · Mark ready · Mark delivered & bill · (Count difference,
Mark damage, Cancel, Print bill); Hold and Post to folio are gone. Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

P = 'laundry/la-03-guest-laundry-order/index.html'
s = rd(P)
DIS = '<span class="btn  is-disabled" aria-disabled="true" title="%s">%s</span>'


def acts(m):
    blk = m.group(0)
    st = re.findall(r'<span class="pill hk-pill lo--(\w+)">', s[max(0, m.start() - 6000):m.start()])
    st = st[-1] if st else 'recv'
    blk = re.sub(r'<span class="btn  is-disabled"[^>]*>(?:<svg.*?</svg>)?Hold</span>', '', blk, flags=re.S)
    blk = re.sub(r'<button class="btn[^"]*"[^>]*>(?:<svg.*?</svg>)?(?:Hold|Post to folio)</button>', '', blk, flags=re.S)
    if 'Mark ready' not in blk:
        rb = ('<button class="btn " type="submit" formaction="/laundry/la-02-guest-laundry-orders/#t-ready" data-leads-to="LA-X02">Mark ready</button>' if st == 'recv'
              else DIS % ('Already marked ready' if st == 'ready' else 'Delivered and billed', 'Mark ready'))
        db = ('<a class="btn btn--primary" href="#la-p04" data-leads-to="LA-P04">Mark delivered &amp; bill</a>' if st == 'ready'
              else DIS % ('Mark the order ready first' if st == 'recv' else 'Delivered and billed to the folio', 'Mark delivered &amp; bill'))
        k = blk.find('</button>') + len('</button>')
        blk = blk[:k] + rb + db + blk[k:]
    return blk


s2 = re.sub(r'<div class="lo3-acts">.*?</div>', acts, s, flags=re.S)
if s2 != s:
    wr(P, s2)
print('hold', s2.count('>Hold<'), 'post', s2.count('Post to folio</button>'), 'deliver links', s2.count('Mark delivered &amp; bill</a>'), 'ready btns', s2.count('#t-ready'))
