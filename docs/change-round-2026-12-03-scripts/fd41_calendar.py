"""Items 182 / 209 / 210: Front Desk room calendar FD-41 – occupied red, allocated green, key reads Occupied /
Allocated, the Guest and booking pop-up has no Assign room or Modify (Open booking only). Idempotent."""
import sys, os, re
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import R, rd, wr
P = 'front-desk/fd-41-room-calendar/index.html'
C = 'front-desk/fd-41-room-calendar/fd-41-room-calendar.css'
s = rd(P)
# pop-up buttons
s, n1 = re.subn(r'\s*<a class="btn" href="/reservation/rs-08-modify-reservation/#FK\d+" data-leads-to="RS-08">Modify</a>', '', s)
# Assign room inside booking pop-ups only (header "Assign rooms" stays)
s, n2 = re.subn(r'\s*<a class="btn" href="/front-desk/fd-40-room-allocation/" data-leads-to="FD-40">Assign room</a>', '', s)
s, n3 = re.subn(r'(<li class="rb-key--occ">\s*<i>\s*</i>)In house', r'\1Occupied', s)
s, n4 = re.subn(r'(<li class="rb-key--conf">\s*<i>\s*</i>)Confirmed', r'\1Allocated', s)
wr(P, s)
print('Modify removed', n1, '; Assign room removed', n2, '; key labels', n3, n4)
c = rd(C)
mark = '/* 2026-12-03 (client 209): occupied red, allocated green */'
if mark not in c:
    c += '\n' + mark + '''
.rs17-bar--occ { --b: #d64545; --b2: #a32626; }
.rs17-bar--conf { --b: #2f9a72; --b2: #1f6b4f; }
.rs17-bar--grp { --b: #7d62b8; --b2: #55398f; }
.rv-c--occ { background: linear-gradient(135deg, #d64545, #a32626); color: #fff; }
.rb-key li { --k: #c53030; }
.rb-key li.rb-key--conf { --k: #2f855a; }
.rb-key li.rb-key--grp { --k: #6a4fa3; }
'''
    wr(C, c)
