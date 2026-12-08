"""addst.py REF KIND WHERE NOTE  – add/replace one entry in status.py (keeps the file readable)."""
import sys, os, re, ast
P = os.path.join(os.path.dirname(__file__), 'status.py')
ref, kind, where, note = int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
s = open(P, encoding='utf8').read()
ns = {}; exec(s, ns); st = ns['STATUS']
st[ref] = (kind, where, note)
head = s[:s.find('STATUS = {')]
body = 'STATUS = {\n' + ''.join(f'    {k}: ({v[0]!r}, {v[1]!r},\n          {v[2]!r}),\n' for k, v in sorted(st.items())) + '}\n'
open(P, 'w', encoding='utf8').write(head + body)
print(len(st), 'items recorded')
