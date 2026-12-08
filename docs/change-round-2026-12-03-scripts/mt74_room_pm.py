"""Item 74 – Guest Room PM plan (MT-06): planning start and end date, finished date and status.
A "PM plan" table under the room board (rooms planned, due, overdue and done this month) built from the board tiles
(last PM + 90 days of MTS-08); the Plan button opens a pop-up with the planning start and end dates.
Idempotent."""
import os, re, sys, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

SVG = '<svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#%s"/></svg>'
P = 'engineering-and-maintenance/mt-06-guest-room-pm/index.html'
s = rd(P)
TODAY = dt.date(2026, 10, 22)
TECH = ['Vinod P', 'Renjith R', 'Babu Raj', 'Nikhil Dev', 'Suresh K']


def d(txt):
    return dt.datetime.strptime(txt + ' 2026', '%d %b %Y').date()


def f(x):
    return x.strftime('%d %b %Y')


if 'MT-06-plan' not in s:
    rows = []
    for m in re.finditer(r'<a class="rp rp--(\w+)" href="#p06-(\d+)"[^>]*title="Room \d+ – last PM ([^"]+)"><b>\d+</b><small>([^<]*)</small>', s):
        kind, room, last, small = m.group(1), m.group(2), d(m.group(3)), m.group(4)
        due = last + dt.timedelta(days=90)
        tech = TECH[int(room) % len(TECH)]
        if kind == 'plan':
            pd = dt.datetime.strptime(re.search(r'planned \w+ (\d+ \w+)', small).group(1) + ' 2026', '%d %b %Y').date()
            rows.append((pd, room, f(pd) + ' 10:00', f(pd) + ' 12:00', '–', tech, '<span class="pill pill--tentative">' + SVG % 'calendar' + 'Planned</span>', 'Planned'))
        elif kind == 'over':
            st = due - dt.timedelta(days=7)
            rows.append((st, room, f(st), f(due), '–', tech, '<span class="pill pill--cancelled">' + SVG % 'alert' + 'Overdue %d d</span>' % (TODAY - due).days, 'Overdue'))
        elif kind == 'soon':
            st = due - dt.timedelta(days=7)
            rows.append((st, room, f(st), f(due), '–', '–', '<span class="pill">' + SVG % 'clock' + 'Due – to plan</span>', 'Due'))
        elif last.month == 10:
            st = last - dt.timedelta(days=1)
            rows.append((st, room, f(st), f(last), f(last), tech, '<span class="pill pill--ready">' + SVG % 'check' + 'Done</span>', 'Done'))
    order = {'Overdue': 0, 'Planned': 1, 'Due': 2, 'Done': 3}
    rows.sort(key=lambda r: (order[r[7]], r[0], r[1]))
    cnt = {k: sum(1 for r in rows if r[7] == k) for k in order}
    body = ''.join('<tr><td class="dt__td nw" data-label="Room" data-w2 data-t><a class="fd-link" href="#p06-%s" data-leads-to="MT-P06"><strong>%s</strong></a></td>'
                   '<td class="dt__td nw" data-label="Planning start" data-w2>%s</td><td class="dt__td nw" data-label="Planning end" data-w2>%s</td>'
                   '<td class="dt__td nw" data-label="Finished on" data-w2>%s</td><td class="dt__td nw" data-label="Technician" data-w2>%s</td><td class="dt__td nw" data-label="Status" data-s>%s</td></tr>'
                   % (r[1], r[1], r[2], r[3], r[4], r[5], r[6]) for r in rows)
    card = ('<section class="lf-card" id="mt06-plan-list"><h3 class="lf-card__t">' + SVG % 'calendar-range' + 'PM plan <small>%d overdue · %d planned · %d due · %d done in October</small></h3>' % (cnt['Overdue'], cnt['Planned'], cnt['Due'], cnt['Done'])
            + '<div class="s-scroll"><table class="dt__table" data-code="MT-06-plan" data-mc><caption class="sr-only">Guest room PM plan</caption><thead><tr><th scope="col">Room</th><th scope="col">Planning start</th><th scope="col">Planning end</th><th scope="col">Finished on</th><th scope="col">Technician</th><th scope="col">Status</th></tr></thead><tbody>'
            + body + '</tbody></table></div><p class="field__hint">Planning window = the 7 days before the due date (last PM + 90 days, Engineering Setup MTS-08); a planned room has its 2-hour slot. Finished on is set when the checklist (MT-P06) is completed.</p></section>\n            ')
    k = s.find('<div class="ln-done rp-planned">')
    s = s[:k] + card + s[k:]
    # Plan pop-up with the planning start and end dates
    s = s.replace('<a class="btn btn--primary" href="#planned" data-leads-to="HK-P10">', '<a class="btn btn--primary" href="#mt06-plan" data-leads-to="MT-P06P">', 1)
    modal = ('<div class="modal" id="mt06-plan" data-code="MT-P06P" role="dialog" aria-modal="true" aria-labelledby="mt06-plan-t"><a class="modal__backdrop" href="#main" aria-label="Close without saving" tabindex="-1"></a>'
             '<form class="modal__box" action="#planned" method="get"><div class="modal__head"><div><h2 class="modal__title" id="mt06-plan-t">Plan room PM <span class="code-chip">MT-P06P</span></h2>'
             '<p class="modal__desc">Picks vacant rooms that are due on low-occupancy days between the planning start and end date; housekeeping is asked to set each one out of service for its slot (HK-P10).</p></div>'
             '<a class="modal__close" href="#main" aria-label="Close">' + SVG % 'x' + '</a></div><div class="modal__body"><div class="s-grid2">'
             '<div class="field" data-fw="s"><label class="field__label" for="pl-s">Planning start <span class="field__req">*</span></label><input class="field__input" id="pl-s" name="start" type="date" value="2026-10-26" required></div>'
             '<div class="field" data-fw="s"><label class="field__label" for="pl-e">Planning end <span class="field__req">*</span></label><input class="field__input" id="pl-e" name="end" type="date" value="2026-10-28" required></div>'
             '<div class="field" data-fw="s"><label class="field__label" for="pl-n">Rooms per day</label><input class="field__input num" id="pl-n" name="per_day" type="number" min="1" max="10" value="2"><span class="field__hint">2 h out of service each (MTS-08)</span></div>'
             '<div class="field" data-fw="m"><label class="field__label" for="pl-o">Only days with occupancy below</label><input class="field__input num" id="pl-o" name="occ" type="number" min="10" max="100" value="70"><span class="field__hint">% – from the forecast</span></div>'
             '<div class="field" data-fw="m"><label class="field__label" for="pl-t">Technician</label><div class="field__wrap"><select class="field__input field__input--select" id="pl-t" name="tech"><option>By trade – rota</option>' + ''.join('<option>%s</option>' % t for t in TECH) + '</select>' + SVG % 'chevron-down' + '</div></div>'
             '</div></div><div class="modal__foot"><a class="btn" href="#main">Cancel</a><button class="btn btn--primary" type="submit">Plan rooms</button></div></form></div>')
    k = s.find('</main>')
    s = s[:k] + modal + s[k:]
    wr(P, s); print('MT-06 plan list', cnt)
