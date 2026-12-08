"""Client notes 69-71: group booking with or without revenue approval.
* RSS-25 Approval Limits: "Group bookings" setting – Option 1 confirm directly (no Revenue module / no revenue manager),
  Option 2 send to the Revenue Manager; if the module is on but there is no revenue manager, the GM or an authorised person accepts.
* RS-14b New group: "Send for revenue approval" carries all rates and values; status Waiting approval → Approved → the requester books and sends the confirmation.
* RV-10 (Recommendation → Group evaluation): "Group requests waiting" with Accept / Counter-offer / Decline (returns to the requester)."""
import re
from cr import *

# RSS-25
f = 'setup/rss-25-approval-limits/index.html'
s = rd(f)
if 'rss25-group' not in s:
    sec = ('<section class="card" id="rss25-group" data-code="RSS-25-grp"><div class="fd-cardhead"><h2 class="s-card-title">Group bookings – approval</h2>'
           '<span class="fd-muted">Used by New group (RS-14b) and Recommendation → Group evaluation (RV-10)</span></div><div class="s-grid2">'
           + radios('How a group booking is confirmed', 'rss25-grp',
                    ['Option 1 – confirm directly, no approval (hotels without the Revenue Management module or a revenue manager)',
                     'Option 2 – with approval: the request goes to the Revenue Manager; confirmed only when accepted'],
                    'Option 2 – with approval: the request goes to the Revenue Manager; confirmed only when accepted')
           + sel('rss25-grp-appr', 'Approver', ['Revenue Manager', 'General Manager (no revenue manager)', 'Director of Sales'], 'Revenue Manager', fw='m')
           + sel('rss25-grp-alt', 'When there is no revenue manager', ['General Manager accepts manually', 'Any user with the approve right accepts manually'], 'General Manager accepts manually', fw='l')
           + inp('rss25-grp-min', 'Approval needed from', '10', 'number', 'Rooms on the busiest night', fw='s')
           + inp('rss25-grp-sla', 'Answer within (hours)', '4', 'number', 'Then it escalates to the GM (DAS-01)', fw='s')
           + '</div><div class="rv-rules__f" style="display:flex;justify-content:flex-end;margin-top:12px">' + btn('Save', '#', True, 'check') + '</div></section>')
    s = insert_before(s, '<details class="helpbox"', sec) if '<details class="helpbox"' in s else insert_before(s, '<div class="modal', sec)
    wr(f, s)
print('rss25 ok')

# RS-14b
f = 'reservation/rs-14-group-reservation/new-group.html'
s = rd(f)
if 'rs14-appr' not in s:
    i = s.find('<section', s.find('id="g-total"') - 300)
    i = s.rfind('<section', 0, s.find('id="g-total"') + 1)
    box = ('<section class="card rs14-appr" id="g-appr" data-code="RS-14b-appr"><div class="fd-cardhead"><h2 class="s-card-title">Revenue approval</h2>'
           '<span class="pill pill--tentative">Option 2 – approval needed (RSS-25)</span></div>'
           '<p class="field__hint">The request carries every rate and value of this page (rooms by night, single / double / triple split, meals, extras, tax and total) to the Revenue Manager. '
           'After approval it comes back to you: make the booking and send the confirmation. Without a revenue manager the GM accepts it.</p>'
           '<ol class="rs14-appr__steps"><li class="is-now">Draft</li><li>Waiting revenue approval</li><li>Approved / counter-offer</li><li>Booked and confirmation sent</li></ol>'
           '<div class="s-grid2">' + sel('rs14-appr-to', 'Send to', ['Revenue Manager – Arjun Menon', 'General Manager (no revenue manager)'], 'Revenue Manager – Arjun Menon', fw='l')
           + area('rs14-appr-note', 'Note for the approver', 'Wedding group, 22 rooms a night; client asks ₹8,000 single CP. Banquet spend ₹6.5 lakh.', 2)
           + '</div><div class="rv-rules__f" style="display:flex;justify-content:flex-end;gap:8px;margin-top:12px">'
           + btn('See the evaluation', '/revenue-management/rv-10-group-evaluation/', icon='bar-chart', leads='RV-10')
           + btn('Send for revenue approval', '#g-appr-sent', True, 'send') + '</div></section>')
    s = s[:i] + box + s[i:]
    s = s.replace('<a href="#g-total"', '<a href="#g-appr">Approval</a><a href="#g-total"', 1) if '<a href="#g-total"' in s else s
    s = insert_before(s, '</main>', toast('g-appr-sent', 'Sent for revenue approval', 'The Revenue Manager sees it under Recommendation → Group evaluation (RV-10). You are told when it is accepted.'))
    wr(f, s)
    cf = 'reservation/rs-14-group-reservation/rs-14-group-reservation.css'
    wr(cf, rd(cf) + '\n/* 2026-11-24 revenue approval (client notes 69-71) */\n.rs14-appr__steps { list-style: none; margin: 8px 0 12px; padding: 0; display: flex; flex-wrap: wrap; gap: 6px; counter-reset: st; }\n.rs14-appr__steps li { counter-increment: st; padding: 4px 12px; border-radius: 999px; border: 1px solid var(--mist, #E7E3DA); font-size: 13px; }\n.rs14-appr__steps li::before { content: counter(st) ". "; }\n.rs14-appr__steps li.is-now { border-color: var(--em-600); color: var(--em-600); font-weight: 600; }\n')
print('rs14b ok')

# RV-10 requests
f = 'revenue-management/rv-10-group-evaluation/index.html'
s = rd(f)
if 'RV-10-req' not in s:
    reqs = [('GRP-0004', 'Kerala Pharma dealers meet', 'Anita Mohan (Reservations)', '05–07 Dec · 25 rooms', '₹7,400 CP single', '₹5,55,000', '+₹3,10,000', 'Waiting · 2 h'),
            ('GRP-0001', 'Vijay–Nathan wedding (rate change)', 'Rohit Kumar (Sales)', '22–25 Nov · 22 rooms', '₹8,000 CP single', '₹15,84,000', '+₹4,02,000', 'Waiting · 30 min'),
            ('GRP-0005', 'Sharma wedding', 'Anita Mohan (Reservations)', '20–21 Nov · 70 rooms', '₹8,000 / ₹8,500', '₹11,20,000', '−₹2,80,000', 'Waiting · 5 h – escalated to GM')]
    rows = ''.join(f'<tr><td class="dt__td nw"><b>{a}</b><span class="fd-sub">{b}</span></td><td class="dt__td">{c}</td><td class="dt__td nw">{d}</td><td class="dt__td nw">{e}</td>'
                   f'<td class="dt__td dt__td--right num">{f_}</td><td class="dt__td dt__td--right num">{g}</td><td class="dt__td nw"><span class="pill pill--tentative">{h}</span></td>'
                   f'<td class="dt__td nw"><a class="btn btn--xs btn--primary" href="#rv10-acc">Accept</a> <a class="btn btn--xs" href="#rv10-counter">Counter-offer</a> <a class="btn btn--xs" href="#rv10-dec">Decline</a></td></tr>' for a, b, c, d, e, f_, g, h in reqs)
    sec = ('<section class="fd-sec cc-sec" id="rv10-req" data-code="RV-10-req"><h2 class="fd-sec__t">Group requests waiting for approval</h2>'
           '<p class="fd-sec__d">Sent from New group (RS-14b) with all rates and values. Accept returns it to the requester, who makes the booking and sends the confirmation. '
           'Option 1 / Option 2 and the approver are set in Approval Limits (RSS-25); without a revenue manager the GM accepts.</p>'
           '<div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Group requests</caption><thead><tr><th scope="col">Group</th><th scope="col">Requested by</th>'
           '<th scope="col">Dates · rooms</th><th scope="col">Rate asked</th><th scope="col" class="dt__th--right">Group value</th><th scope="col" class="dt__th--right">Net of displacement</th><th scope="col">Status</th><th scope="col">Decision</th></tr></thead>'
           f'<tbody>{rows}</tbody></table></div></section>')
    i = s.find('<section', s.find('rv-rec-tabs'))
    s = s[:i] + sec + s[i:]
    pops = (modal('rv10-acc', 'Accept the group', 'The requester is told; the rooms are confirmed when they book.', '<div class="s-grid2">' + area('rv10-acc-n', 'Note', '', 2) + '</div>',
                  btn('Cancel', '#main') + btn('Accept', '#rv10-sent', True, 'check'), 'sm')
            + modal('rv10-counter', 'Counter-offer', 'Send a different rate or dates back to the requester.',
                    '<div class="s-grid2">' + inp('rv10-co-r', 'Rate', '9,600', hint='Per room per night before GST', fw='s') + inp('rv10-co-d', 'Or move to', '2026-11-22', 'date', fw='s') + area('rv10-co-n', 'Reason', 'Saturday is a high-demand night; retail guests stay 2 nights.', 2) + '</div>',
                    btn('Cancel', '#main') + btn('Send counter-offer', '#rv10-sent', True, 'send'), 'sm')
            + modal('rv10-dec', 'Decline the group', '', '<div class="s-grid2">' + sel('rv10-dec-r', 'Reason', ['Displaces higher-paying retail', 'No rooms on those dates', 'Rate below the floor'], 'Displaces higher-paying retail') + area('rv10-dec-n', 'Note', '', 2) + '</div>',
                    btn('Cancel', '#main') + btn('Decline', '#rv10-sent', True), 'sm')
            + toast('rv10-sent', 'Decision sent', 'Returned to the requester (RS-14b) with your note; logged in the audit.'))
    s = insert_before(s, '</main>', pops)
    wr(f, s)
print('rv10 ok')
