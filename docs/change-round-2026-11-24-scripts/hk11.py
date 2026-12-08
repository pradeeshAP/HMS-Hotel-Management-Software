"""HK-11 Out of Order / Out of Service (client notes 109-113).
* Tabs Active and Scheduled (separate), each room with Return to Service.
* New / edit: reason and department are required; "Send for approval" becomes "Send for Work" (goes to the department's queue:
  Engineering MT-02, Housekeeping, IT …) and shows on that department's dashboard Requests section.
* Return to Service asks whether the room was inspected, then the status Clean or Dirty."""
import re
from cr import *

f = 'housekeeping/hk-11-out-of-order-out-of-service/index.html'
s = rd(f)
DEPTS = ['Engineering &amp; Maintenance', 'Housekeeping', 'IT', 'Front Office', 'F&amp;B Service', 'F&amp;B Production', 'Security']

if 'ov-sched' not in s:
    # radios + tabs
    s = s.replace('<input class="hv__r" type="radio" name="ov" id="ov-open" checked aria-label="Show: Active & scheduled">',
                  '<input class="hv__r" type="radio" name="ov" id="ov-open" checked aria-label="Show: Active"><input class="hv__r" type="radio" name="ov" id="ov-sched" aria-label="Show: Scheduled">')
    s = re.sub(r'<label class="hv__v" for="ov-open"><span>Active & scheduled</span><b class="num">4</b></label>',
               '<label class="hv__v" for="ov-open"><span>Active</span><b class="num">2</b></label><label class="hv__v" for="ov-sched"><span>Scheduled</span><b class="num">2</b></label>', s)
    # department field after the reason in every new / edit form
    def dept(m):
        pid = m.group(1)
        return m.group(0) + sel(f'{pid}-dept', 'Department to do the work', DEPTS, DEPTS[0], 'The request goes to this department’s queue and dashboard', req=True)
    s, n = re.subn(r'<div class="field"><label class="field__label" for="([a-z0-9-]+)-r">Reason <span class="field__req" title="Required">\*</span></label>.*?</select></div></div>', dept, s, flags=re.S)
    print('department fields', n)
    s = s.replace('>Send for approval</button>', '>Send for Work</button>')
    s = s.replace('Send for approval', 'Send for Work')
    # Return to Service: inspected? then Clean / Dirty
    def ret(m):
        rid = m.group(1)
        q = radios('Was the room inspected after the work? <span class="field__req" title="Required">*</span>', f'insp-{rid}',
                   ['Yes – inspected by the supervisor', 'No – not inspected yet'], 'No – not inspected yet', 'Not inspected: the room returns as Dirty and goes to the inspection queue (HK-08).')
        return q + m.group(0).replace('<option value="Inspected">Inspected</option>', '')
    s, k = re.subn(r'<div class="field" data-fw="x"><label class="field__label" for="p11-(\d+)-ret">Return status.*?</div></div>', ret, s, flags=re.S)
    print('return pop-ups', k)
    s = s.replace('Ends the record, sets the room status', 'Ends the record, asks whether the room was inspected, sets the status Clean or Dirty')
    # Return to Service on scheduled rooms too
    for room in ('309', '411'):
        s = s.replace(f'<a class="btn btn--sm" href="#cx-{room}">Cancel record</a>', f'<a class="btn btn--sm" href="#p11-{room}">Return to service</a> <a class="btn btn--sm" href="#cx-{room}">Cancel record</a>')
    wr(f, s)
    css = 'housekeeping/hk-11-out-of-order-out-of-service/hk-11-out-of-order-out-of-service.css'
    c = rd(css)
    c = c.replace('.ow:has(#ov-open:checked) .oo:is(.is-returned, .is-cancelled)', '.ow:has(#ov-open:checked) .oo:not(.is-active), .ow:has(#ov-sched:checked) .oo:not(.is-scheduled)')
    c += ('\n/* 2026-11-24 Active / Scheduled tabs (client notes 110) */\n.ow:has(#ov-sched:checked) .hv__v[for="ov-sched"] { background: var(--hv-on-bg); box-shadow: var(--hv-on-sh); color: var(--hv-on-ink); --hv-b-bg: var(--hv-on-b-bg); --hv-b-ink: var(--hv-on-b-ink); }\n')
    wr(css, c)
print('btns', s.count('#p11-309'), s.count('#p11-411'), 'p11 modals', s.count('id="p11-309"'), s.count('id="p11-411"'))
