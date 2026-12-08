"""Client notes 93-100: one "Guest Service Request" screen (HK-12).
* HK-17 Housekeeping Requests is merged into HK-12 as the tab "All requests" (requests.html); the flags page (DND / refused service /
  welfare) is the second tab. HK-17 is archived and every link moves to the new tab (anchors such as #RQ-0422-01 are kept).
* New request (Front Desk or Housekeeping): room → guest name fills in, request type (amenity, DND, welfare check, maintenance, IT …),
  send to Housekeeping or Engineering (IT included), priority, due, note. A welfare check has its own checklist (knock 3 times …).
* Respond: investigate / inspect, record the response; the requester sees the status (Pending · In progress · Completed)."""
import re, os, shutil, glob
from cr import *

D12 = 'housekeeping/hk-12-guest-service-status/'
D17 = 'housekeeping/hk-17-housekeeping-requests/'
ARCH = os.path.join(ROOT, '..', 'live screens_ARCHIVE', 'removed-screens-2026-11-24')
NEW = '/housekeeping/hk-12-guest-service-status/requests.html'
ROOMS = ['211 · Mr Marco Rossi', '402 · Ms Elsa Lindberg', '504 · Mr Liam Walker', '208 · Mrs Anitha Rahman', '303 · Dr Kavita Dhruv', '114 · Ms Fatima Al', '505 · Mr Ravi Kabir']
TYPES = ['Amenity – extra pillow', 'Amenity – towels', 'Amenity – toiletries', 'Amenity – baby cot', 'DND – mark the room Do Not Disturb', 'Welfare check',
         'Room cleaning / make-up', 'Laundry pick-up', 'Maintenance – AC / plumbing / electrical', 'IT – Wi-Fi / TV', 'Other – type below']


def tabs(cur):
    return ('<nav class="ltabs gsr-tabs" aria-label="Guest service requests"><div class="ltabs__list">'
            f'<a href="{NEW}"{" aria-current=\"page\"" if cur == "req" else ""}>All requests<span class="ltabs__n">12</span></a>'
            f'<a href="/housekeeping/hk-12-guest-service-status/"{" aria-current=\"page\"" if cur == "flags" else ""}>DND · welfare · refused service<span class="ltabs__n">11</span></a>'
            '</div></nav>')


def new_form():
    body = ('<div class="s-grid2">'
            + sel('gsr-from', 'Raised by', ['Front Office', 'Housekeeping', 'Guest Relations', 'Reservations', 'F&amp;B Service', 'Engineering'], 'Front Office', fw='m')
            + sel('gsr-room', 'Room', ROOMS, ROOMS[0], 'Guest name fills in from the in-house list (FD-07)', req=True)
            + '<div class="field"><span class="field__label">Guest <span class="rps-auto" title="Filled by the system">auto</span></span><div class="rps-static">Mr Marco Rossi · FK10183 · departs 24 Oct</div></div>'
            + sel('gsr-type', 'Request', TYPES, TYPES[0], req=True)
            + sel('gsr-to', 'Send to', ['Housekeeping', 'Engineering &amp; Maintenance', 'IT (Engineering)', 'Front Office'], 'Housekeeping', 'Front Office requests can go to Housekeeping or Engineering (IT included)', req=True, fw='m')
            + sel('gsr-prio', 'Priority', ['Normal', 'High', 'Urgent'], 'Normal', fw='s')
            + inp('gsr-due', 'Due by', '10:30', 'time', fw='s')
            + inp('gsr-qty', 'Quantity', '1', 'number', fw='s')
            + area('gsr-note', 'Note', '', 2)
            + '<fieldset class="field fd-fieldset field--wide gsr-wel"><legend class="field__label">Welfare check – what to do</legend><ol class="gsr-steps">'
              '<li>Knock on the door 3 times and announce “Housekeeping”.</li><li>If there is no answer, enter with a second staff member and inspect the room.</li>'
              '<li>Record whether the guest is in the room and their condition; report to the duty manager.</li><li>Record “Investigation done”.</li></ol>'
              '<span class="field__hint">Used when a guest leaves or settles the bill without telling reception, or does not answer calls.</span></fieldset>'
            + '</div>')
    foot = btn('Cancel', '#main') + btn('Send request', '#gsr-sent', True, 'send')
    return modal('gsr-new', 'New guest service request', 'Front Desk and Housekeeping both raise requests here; the requester sees the status.', body, foot, '', 'HK-12n')


def respond_form():
    body = ('<div class="s-grid2">'
            + '<div class="field field--wide"><span class="field__label">Request</span><div class="rps-static">RQ-0422-01 · room 211 · Mr Marco Rossi · Extra pillow · raised by Front Office 09:05</div></div>'
            + radios('Status', 'gsr-st', ['Pending', 'In progress', 'Completed'], 'In progress')
            + radios('Investigation / inspection', 'gsr-inv', ['Not needed', 'Room inspected', 'Welfare check done – guest in the room', 'Welfare check done – guest not in the room'], 'Not needed')
            + area('gsr-resp', 'Response', 'Delivered 2 feather-free pillows; guest thanked the attendant.', 2, 'The requester sees this response and the status')
            + sel('gsr-by', 'Done by', ['Anitha P', 'Remya K', 'Divya M', 'Sunita Ranjan (supervisor)'], 'Anitha P', fw='m')
            + inp('gsr-at', 'At', '09:48', 'time', fw='s')
            + '</div>')
    foot = btn('Cancel', '#main') + btn('Save response', '#gsr-answered', True, 'check')
    return modal('gsr-resp', 'Respond to the request', 'Record what was done; the requester (Front Desk FD-11 or Housekeeping) sees the status.', body, foot, '', 'HK-12r')


def common(s, cur):
    s = re.sub(r'<h1 class="page-header__title">[^<]*</h1>', '<h1 class="page-header__title">Guest Service Request</h1>', s, count=1)
    s = re.sub(r'<span aria-current="page">[^<]*</span>', '<span aria-current="page">Guest Service Request</span>', s, count=1)
    s = re.sub(r'<title>[^<]*</title>', f'<title>Guest Service Request – {"All requests" if cur == "req" else "DND and welfare"} · Aviv PMS</title>', s, count=1)
    if 'gsr-tabs' not in s:
        i = s.find('</header>', s.find('<header class="page-header"')) + len('</header>')
        s = s[:i] + tabs(cur) + s[i:]
    if 'id="gsr-new"' not in s:
        s = re.sub(r'(<div class="page-header__actions[^"]*">)', r'\1' + btn('New request', '#gsr-new', True, 'plus'), s, count=1)
        s = insert_before(s, '</main>', new_form() + respond_form()
                          + toast('gsr-sent', 'Request sent', 'It is on All requests with status Pending; the department is told on the phone app.')
                          + toast('gsr-answered', 'Response saved', 'The requester sees the status and your response.'))
    return s


# 1. requests tab from HK-17
src = rd(D17 + 'index.html')
src = src.replace('hk-17-housekeeping-requests.css', 'gsr-requests.css')
src = re.sub(r'<body data-screen="HK-17" data-code="HK-17"', '<body data-screen="HK-12" data-code="HK-12"', src)
src = src.replace('data-code="HK-17"', 'data-code="HK-12"')
src = src.replace('<a class="btn btn--primary" href="/front-desk/fd-11-requests-complaints/#FD-P20-new">', '<a class="btn" href="/front-desk/fd-11-requests-complaints/#FD-P20-new">')
src = common(src, 'req')
# Respond on every request row
src = re.sub(r'(<a class="btn btn--sm" href="#dlv-(RQ-[\d-]+)">)', r'<a class="btn btn--sm" href="#gsr-resp">Respond</a> \1', src)
wr(D12 + 'requests.html', src)
css17 = rd(D17 + 'hk-17-housekeeping-requests.css')
wr(D12 + 'gsr-requests.css', css17 + '\n/* 2026-11-24 merged into Guest Service Request (client notes 93-100) */\n.gsr-steps { margin: 0; padding-left: 20px; display: grid; gap: 4px; }\n')

# 2. flags tab
f = D12 + 'index.html'
s = rd(f)
s = common(s, 'flags')
s = s.replace('<h2 class="modal__title" id="hk-p12-t">Service status entry</h2>', '<h2 class="modal__title" id="hk-p12-t">Set DND / refused service / welfare flag</h2>')
wr(f, s)
css12 = D12 + 'hk-12-guest-service-status.css'
c = rd(css12)
if 'gsr-steps' not in c:
    wr(css12, c + '\n/* 2026-11-24 Guest Service Request (client notes 93-100) */\n.gsr-steps { margin: 0; padding-left: 20px; display: grid; gap: 4px; }\n')

# 3. links to HK-17 move to the new tab (sidebar handled by the menu script)
n = 0
for fp in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    rel = os.path.relpath(fp, ROOT).replace(os.sep, '/')
    if rel.startswith(('docs/', 'housekeeping/hk-17')):
        continue
    t = rd(rel)
    if '/housekeeping/hk-17-housekeeping-requests/' not in t:
        continue
    u = re.sub(r'href="/housekeeping/hk-17-housekeeping-requests/((?:#[^"]*)?)"(?! data-nav)', lambda m: f'href="{NEW}{m.group(1)}"', t)
    u = u.replace('>Housekeeping Requests<', '>Guest Service Request<')
    if u != t:
        wr(rel, u); n += 1
print('links moved on', n, 'pages')
if os.path.isdir(p(D17)):
    os.makedirs(ARCH, exist_ok=True)
    shutil.move(p(D17), os.path.join(ARCH, 'hk-17-housekeeping-requests'))
    print('HK-17 archived')
