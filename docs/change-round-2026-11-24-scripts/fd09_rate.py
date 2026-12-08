"""FD-09 Room move (client notes 115-116): a move to another room type takes the new room type's rate from Revenue Management
(rate grid RV-06) with an override (e.g. now ₹7,000, new room ₹10,000, the hotel charges ₹8,000); same room type – no change."""
import re
from cr import *

f = 'front-desk/fd-09-room-move/index.html'
s = rd(f)
OLD = re.compile(r'<fieldset class="field fd-fieldset">\s*<legend class="field__label">Rate <span class="field__req" title="Required">\*</span>\s*</legend>.*?</fieldset>', re.S)
k = [0]


def new(m):
    k[0] += 1
    i = k[0]
    hint_same = 'Same room type – the rate does not change' in m.group(0)
    return ('<fieldset class="field fd-fieldset field--wide fd09-rate"><legend class="field__label">Rate <span class="field__req" title="Required">*</span></legend><div class="row fd-multi">'
            f'<label class="check check--radio"><input class="check__input" type="radio" name="rate-{i}" value="keep"{" checked" if hint_same else ""} required><span class="check__box"></span>Keep current rate</label>'
            f'<label class="check check--radio"><input class="check__input" type="radio" name="rate-{i}" value="rm"{"" if hint_same else " checked"} required><span class="check__box"></span>New room type rate from Revenue Management</label>'
            f'<label class="check check--radio"><input class="check__input" type="radio" name="rate-{i}" value="ovr" required><span class="check__box"></span>Override the rate</label></div>'
            '<dl class="s-kv fd09-rate__kv"><dt>Current rate</dt><dd class="num">₹7,999.00</dd><dt>New room type (RV-06)</dt><dd class="num">₹8,499.00</dd></dl>'
            '<div class="fd09-rate__ovr"><div class="field" data-fw="s"><label class="field__label" for="fd09-ovr-' + str(i) + '">Override rate</label>'
            '<div class="field__wrap field__wrap--money"><span class="field__prefix">₹</span><input class="field__input num" id="fd09-ovr-' + str(i) + '" inputmode="decimal" placeholder="e.g. 8,000"></div></div>'
            '<div class="field"><label class="field__label" for="fd09-ovrr-' + str(i) + '">Reason for the override</label><input class="field__input" id="fd09-ovrr-' + str(i) + '" placeholder="e.g. complimentary partial upgrade"></div></div>'
            '<span class="field__hint">Moving within the same room type keeps the rate. A different room type takes the rate of the rate grid (Revenue Management, RV-06); override it when the hotel decides a different price (needs the rate-override limit, RSS-25).</span></fieldset>')


s2 = OLD.sub(new, s)
print('fieldsets', k[0])
wr(f, s2)
css = 'front-desk/fd-09-room-move/fd-09-room-move.css'
c = rd(css)
if 'fd09-rate' not in c:
    wr(css, c + '\n/* 2026-11-24 rate on a room-type move (client notes 115) */\n.fd09-rate__kv { margin: 8px 0; }\n.fd09-rate__ovr { display: none; gap: 12px; grid-template-columns: auto minmax(0, 1fr); }\n.fd09-rate:has(input[value="ovr"]:checked) .fd09-rate__ovr { display: grid; }\n')
