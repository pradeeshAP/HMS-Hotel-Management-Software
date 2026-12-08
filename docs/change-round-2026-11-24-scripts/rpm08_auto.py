"""Client notes item 18: surveys are sent automatically; no editing needed.
RPM-08: banner explaining the automatic sending, Edit -> View questions, no New survey button."""
import re
from cr import *

BANNER = ('<div class="fd-banner fd-banner--info " role="status"><div class="fd-banner__t"><strong>Sent automatically.</strong> '
          'Each survey goes out by itself after check-out (or during the stay) by the sending rules – no editing is needed. '
          '<a class="fd-link" href="/reputation-manager/rpm-10-survey-sending-rules/" data-leads-to="RPM-10">See when surveys are sent →</a></div></div>')

for f in ['index.html', 'draft.html', 'archived.html']:
    rel = 'reputation-manager/rpm-08-surveys/' + f
    s = rd(rel)
    s = re.sub(r'<a class="btn btn--primary" href="#rpm-p23" data-leads-to="RPM-P23">.*?New survey</a>', '', s, flags=re.S)
    s = re.sub(r'(<a class="btn btn--sm" href="/reputation-manager/rpm-09-survey-builder/[^"]*"[^>]*>)Edit</a>', r'\1View questions</a>', s)
    if 'Sent automatically.' not in s:
        s = s.replace('<nav class="ltabs"', BANNER + '\n<nav class="ltabs"', 1)
    wr(rel, s)
    print(rel, s.count('View questions'), s.count('#rpm-p23"'))
