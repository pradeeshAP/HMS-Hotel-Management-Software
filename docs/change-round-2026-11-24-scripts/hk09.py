"""HK-09 Room Inspection (client notes 106-107): no weightage (every item counts once), Escalate to the higher
housekeeping authority (Executive Housekeeper in a small hotel, Deputy Housekeeper in a large one – HKS-17)."""
import re
from cr import *

f = 'housekeeping/hk-09-room-inspection/index.html'
s = rd(f)
s = re.sub(r'<small>Weight \d · critical</small>', '<small>Critical</small>', s)
s = re.sub(r'<small>Weight \d</small>', '', s)
s = s.replace('<small>passed weight</small>', '<small>items passed</small>').replace('<small>applicable weight</small>', '<small>items checked</small>')
s = s.replace('(passed ÷ applicable weight)', '(items passed ÷ items checked)')
s = re.sub(r'passed ÷ applicable weight', 'items passed ÷ items checked', s)
rooms = re.findall(r'<article class="ri" id="(room-\d+)"', s)
if 'hk09-esc-' not in s:
    def add_btn(m):
        return m.group(0) + f'<a class="btn" href="#hk09-esc-{m.group(1)}">' + ic('arrow-up') + 'Escalate</a>'
    s, n = re.subn(r'<a class="btn"[^>]*href="#hk09-rw-(\d+)"[^>]*>(?:<svg.*?</svg>)?Send back for rework</a>', lambda m: m.group(0) + f'<a class="btn" href="#hk09-esc-{m.group(1)}">' + ic('arrow-up') + 'Escalate</a>', s)
    if n == 0:
        s, n = re.subn(r'(<a class="btn[^"]*" href="#([a-z0-9-]*?(\d{3}))[^"]*"[^>]*>(?:<svg.*?</svg>)?Send back for rework</a>)',
                       lambda m: m.group(1) + f'<a class="btn" href="#hk09-esc-{m.group(3)}">' + ic('arrow-up') + 'Escalate</a>', s)
    mods = ''
    for r in [x.split('-')[1] for x in rooms]:
        body = ('<div class="s-grid2">' + sel(f'esc-{r}-to', 'Escalate to', ['Executive Housekeeper – Meera Prem', 'Deputy Housekeeper – Latha Nathan', 'Rooms Division Manager'],
                                               'Executive Housekeeper – Meera Prem', 'Higher housekeeping authority from Alerts &amp; escalation (HKS-17)', req=True)
                + sel(f'esc-{r}-why', 'Reason', ['Same fault after a redo', 'Maintenance needed before sale', 'VIP room below standard', 'Attendant needs coaching', 'Other'], 'Same fault after a redo')
                + area(f'esc-{r}-note', 'Note', '', 2) + sw(f'esc-{r}-hold', 'Keep the room off sale until the escalation is closed', True) + '</div>')
        mods += modal(f'hk09-esc-{r}', f'Escalate room {r}', 'Goes to the higher housekeeping authority and shows on their dashboard.', body,
                      btn('Cancel', '#main') + btn('Escalate', '#hk09-escalated', True, 'arrow-up'), '', 'HK-09e')
    s = insert_before(s, '</main>', mods + toast('hk09-escalated', 'Escalated', 'The Executive Housekeeper is told on the phone app and sees it on the dashboard (HK-01).'))
    print('escalate buttons', n, 'rooms', len(rooms))
wr(f, s)
c = 'housekeeping/hk-09-room-inspection/hk-09-room-inspection.css'
css = rd(c)
css = re.sub(r'\.w(\d):has\(\.ck__o--pass input:checked\) \{ counter-increment: pw \d aw \d; \}', r'.w\1:has(.ck__o--pass input:checked) { counter-increment: pw 1 aw 1; }', css)
css = re.sub(r'\.w(\d):has\(\.ck__o--fail input:checked\) \{ counter-increment: aw \d fc 1; \}', r'.w\1:has(.ck__o--fail input:checked) { counter-increment: aw 1 fc 1; }', css)
wr(c, css)
print('weights left', s[s.find('<main'):].count('Weight'))
