"""Item 190: Reservation Parameters (RSS-14) – one setting 'Rooms treated as a group (from)'; the duplicate
'Most rooms in one individual booking' field is removed; RS-05 / RS-14 read it. Idempotent."""
import sys, os, re
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import R, rd, wr
p = 'setup/rss-14-reservation-parameters/index.html'
R(p, '<label class="field__label" for="f1882">Rooms per individual booking (max)</label>\n                    <input class="field__input num" id="f1882" type="number" value="5" min="1" max="10"><span class="field__hint">6 rooms or more must be made as a group reservation (RS-14) – the New Reservation screen stops at this number</span>',
  '<label class="field__label" for="f1882">Rooms treated as a group (from)</label>\n                    <input class="field__input num" id="f1882" type="number" value="6" min="2" max="20"><span class="field__hint">A booking with this many rooms or more is a group reservation (RS-14); New Reservation (RS-05) takes up to one room less</span>')
R(p, '<div class="field" data-fw="x"><label class="field__label">Most rooms in one individual booking</label><div class="field__wrap"><input aria-label="Most rooms in one individual booking" class="field__input num" type="number" value="5"></div><span class=field__hint>More rooms are made as a group reservation (RS-14)</span></div>', '')
R(p, 'Turn the booking into a group when a 6th room is added', 'Turn the booking into a group when the group size (Rooms treated as a group) is reached')
R('reservation/rs-05-new-reservation/rs05-calc.js', 'For 6 rooms or more pick “6 or more”: the group booking form opens.', 'For 6 rooms or more (Rooms treated as a group, Reservation Parameters RSS-14) pick “6 or more”: the group booking form opens.')
