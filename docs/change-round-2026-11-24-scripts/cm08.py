"""Client notes 123, 124, 141, 143: shift handover and log entry in every module.
* CM-08 Shift Handover (common/cm-08-shift-handover/) – the Front Desk handover (FD-39) for any department, with a department picker;
  every module group of the menu gets a "Shift Handover" item that opens it for its department (menu script).
* All handover screens (RS-28, FD-39, HK-24, RT-12, MT-15, CM-08): who sees the notes – the department's supervisors and top tier
  (e.g. Executive Housekeeper, GM); escalated items only to supervisors and above."""
import re, os
from cr import *

DEPTS = ['Laundry', 'Minibar', 'Linen &amp; Amenities', 'Lost &amp; Found', 'Kitchen', 'Banquets &amp; Events', 'Purchase', 'Stores', 'Cost Control', 'Finance',
         'General Ledger', 'Tax &amp; Compliance', 'HR &amp; Payroll', 'Sales', 'Revenue Management', 'Guest Relations', 'Security', 'Spa']

VIS = ('<section class="card hnd-vis" data-code="SH-vis"><div class="fd-cardhead"><h2 class="s-card-title">Who sees the handover</h2></div>'
       '<p class="field__hint">Handovers are made between supervisors (e.g. the night-shift supervisor to the morning supervisor). Every note is visible to the supervisors and the top tier of the same department '
       '(for Housekeeping: Executive Housekeeper and GM). Escalated items are shown only to supervisors and above. The log book is opened from the handover.</p>'
       '<div class="s-grid2">' + sel('vis-who', 'Visible to', ['Supervisors and top tier of the department (recommended)', 'Everyone in the department'], 'Supervisors and top tier of the department (recommended)', fw='l')
       + sel('vis-esc', 'Escalated items visible to', ['Supervisors and above', 'Department head and GM only'], 'Supervisors and above', fw='m') + '</div></section>')

PAGES = ['reservation/rs-28-shift-handover/index.html', 'front-desk/fd-39-shift-handover/index.html', 'housekeeping/hk-24-shift-handover/index.html',
         'restaurant-pos/rt-12-shift-handover/index.html', 'engineering-and-maintenance/mt-15-shift-handover/index.html']


def add_vis(s):
    if 'data-code="SH-vis"' in s:
        return s
    return insert_before(s, '<details class="helpbox"', VIS) if '<details class="helpbox"' in s else insert_before(s, '</main>', VIS)


for f in PAGES:
    if os.path.exists(p(f)):
        wr(f, add_vis(rd(f)))

# CM-08
src = rd('front-desk/fd-39-shift-handover/index.html')
d = 'common/cm-08-shift-handover/'
os.makedirs(p(d), exist_ok=True)
s = src.replace('fd-39-shift-handover.css', 'cm-08-shift-handover.css')
s = re.sub(r'<body data-screen="FD-39" data-code="FD-39"', '<body data-screen="CM-08" data-code="CM-08"', s)
s = s.replace('data-code="FD-39"', 'data-code="CM-08"').replace('<span class="code-chip" title="Screen code">FD-39</span>', '<span class="code-chip" title="Screen code">CM-08</span>')
s = re.sub(r'<title>[^<]*</title>', '<title>Shift Handover – every department · Aviv PMS</title>', s, count=1)
s = s.replace('Front desk shift · 22 Oct', 'Department shift · 22 Oct')
s = re.sub(r'<li>(<svg[^>]*>.*?</svg>)?<a href="/front-desk/fd-01-front-desk-home/">Front Desk</a></li>', '', s, count=1, flags=re.S)
s = s.replace('<span aria-current="page">Shift Handover</span>', '<span aria-current="page">Shift Handover – every department</span>')
pick = ('<div class="hnd-dept card" data-code="CM-08-dept">' + sel('cm08-dept', 'Department', DEPTS, DEPTS[0], 'Opened from the Shift Handover item of each module; Front Desk, Reservations, Housekeeping, Restaurant and Engineering have their own screens.', fw='l') + '</div>')
i = s.find('</header>', s.find('<header class="page-header"')) + len('</header>')
s = s[:i] + pick + s[i:]
s = s.replace('class="nav__item is-active"', 'class="nav__item"')
wr(d + 'index.html', s)
wr(d + 'cm-08-shift-handover.css', rd('front-desk/fd-39-shift-handover/fd-39-shift-handover.css') + '\n/* CM-08 (2026-11-24) */\n.hnd-dept { padding: 12px 16px; }\n')
print('ok')
