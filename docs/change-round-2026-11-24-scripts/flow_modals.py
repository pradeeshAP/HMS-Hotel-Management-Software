"""Add the standard #flow-done / #flow-filter / #flow-file pop-ups to every page that links to one it does not have (no dead clicks)."""
import re, os, glob
from cr import *

TXT = {'flow-done': ('Done', 'The action is recorded with your name and the time. In the live system this saves the entry and updates the screens that read it.'),
       'flow-filter': ('Filter applied', 'In the live system the list now shows only what matches your choices. The demo rows stay as they are until the system is connected.'),
       'flow-file': ('File ready', 'In the live system your file opens here to print or save, and the export is logged with your name and the time.')}
n = 0
for fp in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    rel = os.path.relpath(fp, ROOT).replace(os.sep, '/')
    if rel.split('/')[0] in ('docs', 'dev-tools'):
        continue
    s = rd(rel)
    if '</main>' not in s:
        continue
    add = ''
    for k, (t, d) in TXT.items():
        if f'href="#{k}"' in s and f'id="{k}"' not in s:
            add += (f'<div class="modal modal--sm" id="{k}" data-flow="{k}" role="dialog" aria-modal="true" aria-labelledby="{k}-t"><a class="modal__backdrop" href="#" aria-label="Close" tabindex="-1"></a>'
                    f'<div class="modal__box"><div class="modal__head"><div><h2 class="modal__title" id="{k}-t">{t}</h2></div><a class="modal__close" href="#" aria-label="Close"></a></div>'
                    f'<div class="modal__body"><p class="field__hint">{d}</p></div><div class="modal__foot"><a class="btn btn--primary" href="#">OK</a></div></div></div>')
    if add:
        i = s.rfind('</main>')
        wr(rel, s[:i] + add + s[i:]); n += 1
print('pages fixed', n)
