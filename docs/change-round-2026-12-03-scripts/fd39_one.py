"""Item 278: one Shift Handover (FD-39) for the whole Front Desk – Front Office, Guest Relations, Cashier and Night Audit
write and read the same handover; no other Front Desk / Guest Relations handover in the menu (the Reputation one goes,
item 17, in menu.py). Idempotent."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import R, rd
P = 'front-desk/fd-39-shift-handover/index.html'
if 'one handover for the whole Front Desk' not in rd(P):
    R(P, 'Department</span><div class="fd-display">Front Desk <span class="fd-muted">· your department</span></div><span class="field__hint">Only Front Desk staff can read it',
      'Department</span><div class="fd-display">Front Desk <span class="fd-muted">· Front Office, Guest Relations, Cashier &amp; Night Audit</span></div><span class="field__hint">One handover for the whole Front Desk – only Front Desk staff can read it', 1)
    R(P, 'with the people who must act tagged, acknowledged and escalated if nobody does.</p>',
      'with the people who must act tagged, acknowledged and escalated if nobody does. This is one handover for the whole Front Desk – Front Office, Guest Relations, Cashier and Night Audit.</p>', 1)
