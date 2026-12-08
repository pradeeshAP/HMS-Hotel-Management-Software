"""Item 211: RS-07 has no 'Check in (Front Desk)' button; in FD-02 the arrival side panel button reads
'Edit check-in' and opens the full check-in screen FD-03 for that booking. Idempotent."""
import sys, os, re
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import R, rd, wr
p = 'reservation/rs-07-reservation-details/index.html'
s = rd(p)
s, n = re.subn(r'<a class="btn btn--primary" href="/front-desk/fd-03-check-in/#FK\d+" data-leads-to="FD-03"><svg[^>]*><use href="/assets/icons/sprite.svg#log-in"/></svg>Check in \(Front Desk\)</a>', '', s)
wr(p, s); print('RS-07 check-in buttons removed', n)
R('front-desk/fd-02-arrivals/index.html', 'Edit details &amp; full check-in</a>', 'Edit check-in</a>')
R('front-desk/fd-02-arrivals/index.html', r'(class="btn btn--xs xp-hd-edit"[^>]*><svg[^>]*><use[^>]*/></svg>)Edit</a>', r'\1Edit check-in</a>', regex=True)
