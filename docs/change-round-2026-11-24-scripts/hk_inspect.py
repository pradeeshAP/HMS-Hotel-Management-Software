"""Client notes 85, 86, 106-108.
* HK-08: no "Release without inspection" and no "Assign" (row buttons, header buttons, their pop-ups). A room is Ready to Sell
  only after the supervisor inspects it; the inspector can send it back (redo).
* HKS-02: the "Release without inspection allowed for" setting is removed; rule text: only inspected rooms are ready to sell.
* HKS-11: the "Release without inspection" reason list is removed.
* HK-09: weightage removed from the checklist; Escalate to the higher housekeeping authority (Executive / Deputy Housekeeper, HKS-17)."""
import re
from cr import *

# HK-08
f = 'housekeeping/hk-08-inspection-queue/index.html'
s = rd(f)
s = s.replace('<a class="btn" href="#hk08-rel" data-flow="opener">Release without inspection</a><a class="btn" href="#hk08-asg" data-flow="opener">Assign inspection to a supervisor</a>', '')
s = re.sub(r' <a class="btn btn--sm" href="#rel-\d+">Release without inspection</a> <a class="btn btn--sm" href="#asg-\d+">Assign</a>', '', s)
for mid in ('hk08-rel', 'hk08-asg'):
    i = s.find(f'id="{mid}"')
    if i > 0:
        a = s.rfind('<div class="modal', 0, i)
        b = s.find('</form></div>', i) + len('</form></div>')
        s = s[:a] + s[b:]
s = s.replace('<h2 class="hkx-card__t">Release without inspection</h2>', '')
wr(f, s)
print('hk08 release left', s[s.find('<main'):].count('Release without'), 'assign btn', s.count('href="#asg-'))

# HKS-02
f = 'housekeeping-setup/hks-02-housekeeping-status-rules/index.html'
s = rd(f)
i = s.find('<legend class="field__label">Release without inspection allowed for</legend>')
if i > 0:
    a = s.rfind('<fieldset', 0, i); b = s.find('</fieldset>', i) + len('</fieldset>')
    note = ('<div class="s-note s-note--ok field--wide">' + ic('check-circle', 18) + '<span><strong>Ready to sell = inspected only.</strong> The attendant marks the room Ready on the phone app, '
            'the supervisor inspects it, and only then is it Ready to sell. No room is released without inspection; the inspector can send it back for a redo.</span></div>')
    s = s[:a] + note + s[b:]
    wr(f, s)
print('hks02 ok')

# HKS-11 list row
f = 'housekeeping-setup/hks-11-housekeeping-codes/index.html'
s = rd(f)
s2 = re.sub(r'<tr[^>]*>(?:(?!</tr>).)*?>Release without inspection</td>(?:(?!</tr>).)*</tr>', '', s, flags=re.S)
if s2 != s:
    wr(f, s2); print('hks11 row removed')

# HK-09: weightage and Escalate
f = 'housekeeping/hk-09-room-inspection/index.html'
s = rd(f)
t = re.sub(r'<svg.*?</svg>', '', s[s.find('<main'):])
print('weight mentions', len(re.findall(r'[Ww]eight', t)), sorted(set(re.findall(r'[^<>]{0,50}[Ww]eight[^<>]{0,40}', t)))[:10])
