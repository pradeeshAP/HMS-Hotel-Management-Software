"""HK-15 Public Area Cleaning (client notes 103): an Allocation view designed like Room Allocation (HK-04) –
unassigned area tasks on the left with a staff dropdown, one column per public-area attendant with its task cards."""
import re
from cr import *

D = 'housekeeping/hk-15-public-area-cleaning/'
STAFF = {'BK': ('Biju K', 'Front of house · F&amp;B', [('07:00', 'Lobby', 'Floor mopping', 'done'), ('09:00', 'Lobby', 'Glass doors', 'late'), ('10:00', 'Lobby', 'Furniture and brass polish', 'todo'),
                                                          ('11:30', 'Restaurant', 'Clean after meal', 'todo'), ('13:00', 'Front desk', 'Counter and desk wipe', 'todo')]),
         'AM': ('Ajith M', 'Washrooms · lifts', [('07:00', 'Public washrooms', 'Washroom check', 'done'), ('08:00', 'Public washrooms', 'Washroom check', 'done'), ('10:00', 'Lifts', 'Lift car clean', 'todo'),
                                                 ('11:00', 'Public washrooms', 'Washroom check', 'todo')]),
         'S': ('Satheesan', 'Outdoor · back of house', [('07:00', 'Entrance and porch', 'Sweep and wash porch', 'missed'), ('07:30', 'Car park', 'Sweep and empty bins', 'done'), ('08:30', 'Pool deck', 'Deck wash and furniture wipe', 'done'),
                                                        ('10:00', 'Back-of-house corridors', 'Sweep and mop', 'todo')]),
         'PV': ('Prasad V', 'Gym · spa · business centre', [('09:00', 'Gym', 'Equipment wipe and floor', 'skipped'), ('09:30', 'Spa', 'Reception and corridor clean', 'done')])}
UNASSIGNED = [('10:30', 'Staircases', 'Sweep and mop', 'All floors'), ('16:00', 'Banquet halls', 'Clean after each event', 'F1'), ('16:30', 'Pre-function', 'Clean after each event', 'F1'),
              ('10:12', 'Lobby', 'Spillage near the lifts – urgent', 'Entrance level')]
ST = {'done': ('ac--done', 'Done'), 'late': ('ac--progress', 'Late · 42 min'), 'todo': ('ac--todo', 'Due'), 'missed': ('ac--todo', 'Missed'), 'skipped': ('ac--todo', 'Skipped – yoga class')}


def card(t, area, task, st, extra=''):
    c, lab = ST[st]
    return (f'<li class="ac {c}"><span class="ac__no">{t}</span><span class="ac__ty">{area}</span><span class="ac__task">{task}</span>'
            f'<span class="ac__meta"><span class="ac__st">{lab}</span>{extra}</span></li>')


def build():
    s = rd(D + 'index.html')
    # tabs on the timeline page
    tab = lambda cur: ('<nav class="ltabs" aria-label="Public area views"><div class="ltabs__list">'
                       f'<a href="/{D}"{" aria-current=\"page\"" if cur == "t" else ""}>Timeline</a>'
                       f'<a href="/{D}allocation.html"{" aria-current=\"page\"" if cur == "a" else ""}>Allocation</a></div></nav>')
    if 'allocation.html' not in s:
        i = s.find('</header>', s.find('<header class="page-header"')) + len('</header>')
        s2 = s[:i] + tab('t') + s[i:]
        wr(D + 'index.html', s2)
    else:
        s2 = s
    # allocation page
    a = s2.find('<nav class="ltabs" aria-label="Public area views">')
    b = s2.find('<details class="helpbox"')
    if b < 0:
        b = s2.find('<div class="modal')
    un = ''.join(f'<li class="ac ac--todo"><label class="ap-tick"><input type="checkbox" name="pa-task" aria-label="Tick {ar} {tk}"></label><span class="ac__no">{t}</span>'
                 f'<span class="ac__ty">{ar}</span><span class="ac__task">{tk}</span><span class="ac__meta"><span class="ac__st">{fl}</span></span></li>' for t, ar, tk, fl in UNASSIGNED)
    staff_names = [v[0] for v in STAFF.values()]
    bar = ('<form class="ap-asg" action="#flow-done" aria-label="Assign ticked tasks">'
           + sel('pa-asg-staff', 'Assign the ticked tasks to', staff_names, staff_names[0], fw='m')
           + sel('pa-asg-when', 'When', ['At the scheduled time', 'Now (urgent)'], 'At the scheduled time', fw='m')
           + '<div class="ap-asg__b">' + btn('Assign', '#flow-done', True, 'user-check') + '</div></form>')
    cols = ''
    for k, (n, area, tasks) in STAFF.items():
        done = sum(1 for x in tasks if x[3] == 'done')
        cards = ''.join(card(*x) for x in tasks)
        cols += (f'<section class="acol" aria-label="{n}"><header class="acol__h"><span class="acol__av">{k}</span><div class="acol__who"><b>{n}</b><small>{area}</small></div></header>'
                 f'<div class="acol__cr acol__cr--ok"><div class="acol__crn"><b class="num">{done}</b> / {len(tasks)} tasks<span>{len(tasks) * 30} min planned</span></div>'
                 f'<span class="acol__bar" role="img" aria-label="{done} of {len(tasks)} done"><i style="width:{round(done / len(tasks) * 100)}%"></i></span></div>'
                 f'<ol class="acol__list">{cards}</ol></section>')
    body = (tab('a') + '<div class="ap" data-code="HK-15-alloc"><aside class="ap-un" aria-labelledby="pa-un-t"><h2 class="ap-h" id="pa-un-t">Unassigned <span class="ap-n">4</span></h2>'
            + bar + f'<ol class="acol__list">{un}</ol><p class="ap-tip">Tasks come from the public area schedules (HKS-07). Tick tasks, pick the attendant and press Assign.</p></aside>'
            + f'<div class="ap-cols" aria-label="Public area attendants on duty">{cols}</div></div>')
    page = s2[:a] + body + s2[b:]
    page = re.sub(r'<title>[^<]*</title>', '<title>Public Area Cleaning – Allocation · Aviv PMS</title>', page, count=1)
    page = page.replace('<link rel="stylesheet" href="hk-15-public-area-cleaning.css">',
                        '<link rel="stylesheet" href="/housekeeping/hk-04-room-allocation/hk-04-room-allocation.css">\n    <link rel="stylesheet" href="hk-15-public-area-cleaning.css">')
    if 'id="flow-done"' not in page:
        page = insert_before(page, '</main>', modal('flow-done', 'Done', '', '<p class="field__hint">Assigned; the attendant is told on the phone app.</p>', btn('OK', '#main', True), 'sm'))
    wr(D + 'allocation.html', page)
    print('allocation built')


if __name__ == '__main__':
    build()
