"""Client notes 91, 92, 102: Turnaround status (guest stays, steps out, Housekeeping services the room) – starts only after every
check-out room is done; sections are made by floor or by area (e.g. rooms 100–110)."""
from cr import *

# HKS-02: Turnaround status
f = 'housekeeping-setup/hks-02-housekeeping-status-rules/index.html'
s = rd(f)
if 'hks02-ta' not in s:
    card = ('<section class="card" id="hks02-ta" data-code="HKS-02-ta"><div class="fd-cardhead"><h2 class="s-card-title">Turnaround status</h2><span class="pill pill--tentative">To be explained by the client at room assignment</span></div>'
            '<p class="field__hint">Turnaround (TA): the guest stays, steps out, and Housekeeping services the room while they are out. Shown on the Room Status Board and in Room Allocation.</p><div class="s-grid2">'
            + sw('hks02-ta-on', 'Use the Turnaround status', True)
            + inp('hks02-ta-code', 'Code', 'TA', fw='s')
            + sw('hks02-ta-after', 'Start turnaround cleaning only after every check-out room is done', True)
            + inp('hks02-ta-min', 'Standard time', '20', 'number', 'Minutes (Task Types &amp; Times, HKS-05)', fw='s')
            + '</div></section>')
    s = insert_before(s, '<details class="helpbox"', card) if '<details class="helpbox"' in s else insert_before(s, '</main>', card)
    wr(f, s)

# HKS-10: rule
f = 'housekeeping-setup/hks-10-allocation-rules/index.html'
s = rd(f)
if 'hks10-ta' not in s:
    card = ('<section class="card" id="hks10-ta" data-code="HKS-10-ta"><div class="fd-cardhead"><h2 class="s-card-title">Turnaround in the allocation</h2></div><div class="s-grid2">'
            + sw('hks10-ta-last', 'Turnaround rooms are allocated after all check-out rooms are done', True)
            + sel('hks10-ta-who', 'Who does turnarounds', ['The attendant of the section', 'A floating attendant', 'The supervisor decides'], 'The attendant of the section', fw='m')
            + '</div></section>')
    s = insert_before(s, '<details class="helpbox"', card) if '<details class="helpbox"' in s else insert_before(s, '</main>', card)
    wr(f, s)

# HKS-03: by floor or by area
f = 'housekeeping-setup/hks-03-sections/index.html'
s = rd(f)
if 'hks03-by' not in s:
    card = ('<section class="card" id="hks03-by" data-code="HKS-03-by"><div class="fd-cardhead"><h2 class="s-card-title">How sections are made</h2></div><div class="s-grid2">'
            + radios('Make sections', 'hks03-by', ['By floor – one floor is one section', 'By area – a range of rooms, e.g. 100 to 110'], 'By area – a range of rooms, e.g. 100 to 110',
                     'No east / west wings: a section is a floor or a room range on a floor. Progress on the dashboard (HK-01) is shown by floor and by section.')
            + inp('hks03-from', 'New area – rooms from', '101', 'number', fw='s') + inp('hks03-to', 'to', '110', 'number', fw='s')
            + '</div><div style="display:flex;justify-content:flex-end;margin-top:8px">' + btn('Add area', '#flow-done', True, 'plus') + '</div></section>')
    i = s.find('<section', s.find('</header>', s.find('<header class="page-header"')))
    s = s[:i] + card + s[i:]
    if 'id="flow-done"' not in s:
        s = insert_before(s, '</main>', modal('flow-done', 'Done', '', '<p class="field__hint">Saved with your name and the time.</p>', btn('OK', '#main', True), 'sm'))
    wr(f, s)
print('ok')
