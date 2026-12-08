"""Item 221: waitlist can take rooms even when no room is free (e.g. 10 rooms on a sold-out night), set up in RSS-11.
RSS-11: switch 'Waitlist may take rooms when none are free' + 'Most rooms on the waitlist per night' (10).
RS-16: every waitlist entry form (new + 6 edits) – Rooms limited to that number, hint naming RSS-11, and an
over-booking style tick 'Book even though the dates are full'. Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

P = 'setup/rss-11-inventory-and-overbooking/index.html'
s = rd(P)
if 'Waitlist may take rooms when none are free' not in s:
    s = s.replace('<label class="sw"><input type="checkbox" role="switch" checked><span class="sw__track"></span>Allow waitlist bookings (RS-16)</label>',
                  '<label class="sw"><input type="checkbox" role="switch" checked><span class="sw__track"></span>Allow waitlist bookings (RS-16)</label>'
                  '<label class="sw"><input type="checkbox" role="switch" checked><span class="sw__track"></span>Waitlist may take rooms when none are free (like an over-booking)</label>', 1)
    s = s.replace('<div class="field" data-fw="s"><label class="field__label">Waitlist booking is kept for (hours)</label>',
                  '<div class="field" data-fw="s"><label class="field__label">Most rooms on the waitlist per night</label><div class="field__wrap">'
                  '<input aria-label="Most rooms on the waitlist per night" class="field__input num" type="number" min="0" max="92" value="10"></div>'
                  '<span class=field__hint>For example 10 rooms on a sold-out night; RS-16 accepts no more</span></div>'
                  '<div class="field" data-fw="s"><label class="field__label">Waitlist booking is kept for (hours)</label>', 1)
    assert s.count('Most rooms on the waitlist per night') == 2
    wr(P, s)
    print('RSS-11 updated')

P = 'reservation/rs-16-waitlist/index.html'
s = rd(P)
if 'rs16-ob' not in s:
    def rooms(m):
        return (m.group(1) + ' min="1" max="10"' + m.group(2) +
                '<span class="field__hint">Up to 10 rooms a night, even when the hotel is full (Inventory &amp; Overbooking, RSS-11)</span>')
    s, n = re.subn(r'(<label class="field__label" for="f\d+">Rooms</label>\s*<input class="field__input num" id="f\d+" type="number")( value="\d+">)', rooms, s)
    tick = ('<label class="check rs16-ob"><input class="check__input" type="checkbox" checked><span class="check__box"></span>'
            'Wait-list even though no room is free on these dates (allowed in RSS-11)</label>')
    s, k = re.subn(r'(<div class="field" style="margin-top:12px">\s*<span class="field__label">Other room types the guest would accept</span>)', tick + r'\1', s)
    print('RS-16 rooms fields', n, 'ticks', k)
    wr(P, s)
