"""rec(dict) - add / replace several STATUS entries at once: {ref: (kind, where, note)}"""
import os
P = os.path.join(os.path.dirname(__file__), '..', 'status.py')


def rec(entries):
    s = open(P, encoding='utf8').read()
    ns = {}
    exec(s, ns)
    st = ns['STATUS']
    st.update(entries)
    head = s[:s.find('STATUS = {')]
    body = 'STATUS = {\n' + ''.join(f'    {k}: ({v[0]!r}, {v[1]!r},\n          {v[2]!r}),\n' for k, v in sorted(st.items())) + '}\n'
    open(P, 'w', encoding='utf8').write(head + body)
    print(len(st), 'items recorded')
