"""Writes docs/CLIENT_NOTES_2026-11-26_CHECK_FLOW.md from items.txt + status.py (where each change is, how to check it)."""
import os, re, sys
sys.stdout.reconfigure(encoding='utf8')
here = os.path.dirname(__file__)
ns = {}
exec(open(os.path.join(here, 'status.py'), encoding='utf8').read(), ns)
S = ns['STATUS']
items = {}
section = ''
sections = []
for line in open(os.path.join(here, 'items.txt'), encoding='utf8').read().split('\n'):
    p = [x.strip() for x in line.split('|')]
    if len(p) >= 3 and p[0].isdigit() and len(p) == 3 and not line.startswith(p[0] + ' | ') is False and int(p[0]) <= 307 and p[2] in (
            'Open', 'Later', 'Done', 'done', 'No need editing') or (len(p) == 3 and p[0].isdigit() and not p[2].isdigit()):
        items[int(p[0])] = (p[1], p[2], section)
    elif len(p) == 1 and p[0] and not p[0].startswith('Ref'):
        section = p[0]
        sections.append(section)

WORD = {'C': 'Completed', 'CF': 'Completed (UI) + Functionality', 'F': 'Functionality'}
out = ['# Client discussion notes 26-28 Nov 2026 – where each change is and how to check it', '',
       'Built 2026-12-03 … 2026-12-06. Run the site (`node tools/fast-serve.mjs 5533`, or VS Code Live Server) and open the paths below.',
       'Status words are the same as in the Word file `PMS. Client Discussion Notes 26-28 Nov 2026.docx` (copy with statuses: `docs/PMS. Client Discussion Notes 26-28 Nov 2026 - status.docx`):',
       '**Completed** = done on the screens · **Completed (UI) + Functionality** = screens done, the backend must add the behaviour named in the note · **Functionality** = backend only.', '',
       'Scripts used: `docs/change-round-2026-12-03-scripts/` (one idempotent script per item group; `status.py` holds this table, `docx_status.py` writes the Word file, `check_flow.py` writes this file).',
       'Removed screens are archived in `../live screens_ARCHIVE/removed-2026-12-0x…/`. Items that were already Later / Done / No need editing in the Word file are not listed.', '',
       '**Still Open (needs input from the client):** 144 (Zimya login – no access or information given), 165 (Revenue Flash Report “needs modification” – no detail given).', '']
last = None
for k in sorted(S):
    kind, where, note = S[k]
    req, st, sec = items.get(k, ('', '', ''))
    if sec != last:
        out += ['', '## ' + (sec or 'Other'), '', '| # | Status | Where | What changed / how to check |', '|---|---|---|---|']
        last = sec
    esc = lambda t: t.replace('|', '/').replace('\n', ' ')
    out.append('| %d | %s | %s | %s |' % (k, WORD[kind], esc(where), esc(note)))
dst = os.path.join(here, '..', 'CLIENT_NOTES_2026-11-26_CHECK_FLOW.md')
open(dst, 'w', encoding='utf8').write('\n'.join(out) + '\n')
print(len(S), 'items written to', os.path.abspath(dst))
