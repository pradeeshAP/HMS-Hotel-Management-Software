"""Item 73 – My Jobs shown in the technician's lobby (Engineering Dashboard MT-01).
Header button "My jobs"; every technician on duty opens his My Jobs list (MT-14) with the number of open jobs;
a note that a technician signs in straight to My Jobs. Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

SVG = '<svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#%s"/></svg>'
P = 'engineering-and-maintenance/mt-01-engineering-dashboard/index.html'
s = rd(P)
if 'mtd-myjobs' not in s:
    s = s.replace('<div class="page-header__actions"><a class="btn" href="/engineering-and-maintenance/mt-13-engineering-reports/"',
                  '<div class="page-header__actions"><a class="btn" href="/engineering-and-maintenance/mt-14-technician-my-jobs/" data-leads-to="MT-14">' + SVG % 'wrench' + 'My jobs</a><a class="btn" href="/engineering-and-maintenance/mt-13-engineering-reports/"', 1)
    JOBS = {'Manoj Varghese': 1, 'Renjith R': 2, 'Babu Raj': 2, 'Vinod P': 1, 'Jose Antony': 1, 'Nikhil Dev': 1, 'Suresh K': 3, 'Rajeev Krishnan': 0}
    def tech(m):
        name, small = m.group(1), m.group(2)
        n = JOBS.get(name, 0)
        link = ('<a class="fd-link mtd-myjobs" href="/engineering-and-maintenance/mt-14-technician-my-jobs/" data-leads-to="MT-14">My jobs · %d open</a>' % n) if n else '<span class="fd-muted mtd-myjobs">no jobs</span>'
        return '<span class="lf-tl__t"><b>%s</b><small>%s · %s</small></span>' % (name, small, link)
    a = s.find('id="mtd-d"'); b = s.find('</section>', a)
    blk = re.sub(r'<span class="lf-tl__t"><b>([^<]+)</b><small>([^<]*)</small></span>', tech, s[a:b])
    blk = blk.replace('Technicians on duty <small>current job</small>', 'Technicians on duty <small>current job · My jobs</small>', 1)
    blk += '<p class="field__hint">A technician signs in straight to <b>My jobs</b> (MT-14) – the jobs assigned to him, with start, pause, parts, photo and complete.</p>'
    s = s[:a] + blk + s[b:]
    wr(P, s); print('MT-01 my jobs')
