"""Client notes 117-122.
* HK-07 Duty Roster is archived: rosters are planned in HR (HR-05) for every department (Front Office, Housekeeping, Engineering,
  F&B …) and sent to staff by WhatsApp and email. Links to HK-07 go to HR-05; HK-18 Planning loses "Open roster".
* HR-05: department picker includes Front Office / Sales & Marketing; "Send roster" by WhatsApp and email.
* HK-16 Deep clean plan: plan for rooms, public areas, corridors or any area; several staff; the staff are told; done with date and who."""
import re, os, glob, shutil
from cr import *

ARCH = os.path.join(ROOT, '..', 'live screens_ARCHIVE', 'removed-screens-2026-11-24')
HR5 = '/hr-and-payroll/hr-05-duty-roster/'

# links
n = 0
for fp in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    rel = os.path.relpath(fp, ROOT).replace(os.sep, '/')
    if rel.startswith(('docs/', 'housekeeping/hk-07')):
        continue
    s = rd(rel)
    if 'hk-07-duty-roster' not in s:
        continue
    t = s
    if rel.startswith('housekeeping/hk-18'):
        t = re.sub(r'\s*<a class="btn btn--primary" href="/housekeeping/hk-07-duty-roster/" data-leads-to="HK-07">(?:<svg.*?</svg>)?Open roster</a>', '', t, flags=re.S)
        t = re.sub(r'<td class="dt__td nw" data-a><a class="btn btn--sm" href="/housekeeping/hk-07-duty-roster/" data-leads-to="HK-07">Open roster</a></td>', '<td class="dt__td nw" data-a></td>', t)
    if rel.startswith('user-and-access-management/'):
        t = re.sub(r'<tr[^>]*>(?:(?!</tr>).)*?/housekeeping/hk-07-duty-roster/(?:(?!</tr>).)*</tr>', '', t, flags=re.S)
    t = re.sub(r'href="/housekeeping/hk-07-duty-roster/[^"]*"(?! data-nav)', f'href="{HR5}"', t)
    t = t.replace('data-leads-to="HK-07"', 'data-leads-to="HR-05"')
    if t != s:
        wr(rel, t); n += 1
print('pages', n)
if os.path.isdir(p('housekeeping/hk-07-duty-roster')):
    os.makedirs(ARCH, exist_ok=True)
    shutil.move(p('housekeeping/hk-07-duty-roster'), os.path.join(ARCH, 'hk-07-duty-roster'))
    print('HK-07 archived')

# HR-05: departments + send
f = 'hr-and-payroll/hr-05-duty-roster/index.html'
s = rd(f)
if 'hr05-send' not in s:
    s = re.sub(r'(<select[^>]*>)((?:(?!</select>).)*?<option[^>]*>Housekeeping</option>(?:(?!</select>).)*)(</select>)',
               lambda m: m.group(1) + m.group(2) + ''.join(f'<option>{x}</option>' for x in ['Front Office', 'Sales &amp; Marketing', 'Reservations'] if x not in m.group(2)) + m.group(3), s, count=1, flags=re.S)
    s = re.sub(r'(<div class="page-header__actions[^"]*">)', r'\1' + btn('Send roster', '#hr05-send', True, 'send'), s, count=1)
    body = ('<div class="s-grid2">' + sel('hr05-dept', 'Department', ['Housekeeping', 'Front Office', 'Engineering', 'F&amp;B service', 'Kitchen', 'Sales &amp; Marketing', 'Reservations'], 'Housekeeping', fw='m')
            + inp('hr05-week', 'Week', '19 – 25 Oct', fw='m')
            + checks('Send by', 'hr05-ch', ['WhatsApp', 'Email'], ['WhatsApp', 'Email'], 'Each staff member gets their own shifts and off days')
            + sw('hr05-off', 'Off days by rule (e.g. Sunday off) – planned with approval', True)
            + '</div>')
    s = insert_before(s, '</main>', modal('hr05-send', 'Send the duty roster', 'Each department plans its roster here; staff get it on WhatsApp and email.', body,
                                          btn('Cancel', '#main') + btn('Send', '#hr05-sent', True, 'send')) + toast('hr05-sent', 'Roster sent', 'WhatsApp and email sent to every staff member of the department.'))
    wr(f, s)
print('hr05 ok')

# HK-16 deep clean plan
f = 'housekeeping/hk-16-deep-cleaning-and-projects/index.html'
s = rd(f)
if 'p14-area' not in s:
    area = ('<div class="s-grid2 field--wide">' + radios('Plan for', 'p14-area', ['Rooms', 'Public areas', 'Corridors', 'Any other area'], 'Rooms')
            + inp('p14-other', 'Area / rooms', '', ph='e.g. Lobby, Floor 3 corridor, rooms 301–310', wide=True) + '</div>')
    s = s.replace('<span class="field__hint">The jobs you ticked in the list; with none ticked, the overdue jobs are proposed.</span></div>',
                  '<span class="field__hint">The jobs you ticked in the list; with none ticked, the overdue jobs are proposed.</span></div>' + area, 1)
    s = s.replace('<legend class="field__label">Team</legend>', '<legend class="field__label">Team – choose several</legend>', 1)
    s = re.sub(r'(<legend class="field__label">Team – choose several</legend><div class="row fd-multi">.*?</div>)',
               lambda m: m.group(1) + '<span class="field__hint">The staff you tick are told on the phone app and WhatsApp.</span>', s, count=1, flags=re.S)
    s = s.replace('<h2 class="modal__title" id="hk-p14-t">Deep clean plan</h2>', '<h2 class="modal__title" id="hk-p14-t">Deep cleaning plan</h2>')
    wr(f, s)
print('hk16 ok')
