"""Items 192 / 193: FD-40 Room Allocation states and shows that an assigned room is blocked for the whole stay
(arrival to departure) and is free again after check-out. Idempotent."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import R, rd
p = 'front-desk/fd-40-room-allocation/index.html'
if 'ra-flow' not in rd(p):
    R(p, 'Change it in <a href="/setup/rss-14-reservation-parameters/" data-leads-to="RSS-14">Reservation Parameters</a>.</span></div>',
      'Change it in <a href="/setup/rss-14-reservation-parameters/" data-leads-to="RSS-14">Reservation Parameters</a>.</span></div>'
      '<ol class="ra-flow" data-code="FD-40-flow" aria-label="Room allocation flow"><li>Reservation created</li><li>Room assigned (e.g. 105)</li><li>Check-in on the arrival date</li>'
      '<li>Room blocked for every night of the stay (e.g. 28 – 30 Oct)</li><li>No other booking or allocation can take it in that period</li><li>Free again after check-out</li></ol>', 1)
    R(p, 'Rooms are offered for the whole stay.', 'Only rooms free for every night of the stay are offered; once allocated, the room is blocked from arrival to departure for every other booking and is released at check-out.', 1)
    c = 'front-desk/fd-40-room-allocation/fd-40-room-allocation.css'
    R(c, '\n', '\n', None)  # file exists check
    from ed import wr
    t = rd(c)
    t += ('\n/* 2026-12-03 (client 192 / 193): the allocation flow – a room is blocked for the whole stay */\n'
          '.ra-flow { display: flex; flex-wrap: wrap; gap: 6px; margin: 8px 0 12px; padding: 0; list-style: none; counter-reset: raf; }\n'
          '.ra-flow li { counter-increment: raf; display: inline-flex; align-items: center; gap: 6px; padding: 4px 10px 4px 5px; border-radius: 999px;'
          ' background: var(--surface); box-shadow: inset 0 0 0 1px var(--line); font-size: 12px; color: var(--ink-2); }\n'
          '.ra-flow li::before { content: counter(raf); display: inline-grid; place-items: center; width: 18px; height: 18px; border-radius: 50%;'
          ' background: var(--em-600); color: #fff; font-size: 10.5px; font-weight: 700; }\n'
          '.ra-flow li:nth-child(4) { box-shadow: inset 0 0 0 1px #c53030; color: #9b2c2c; }\n')
    wr(c, t)
