"""Room assignment leaves the Reservation module (user 2026-11-30). Rooms are allocated at the Front Desk (FD-40 Room Allocation).
* reservation/ pages: every link / button to RS-09 goes; the Room number selects (RS-05, RS-08) go; RS-07 'Room no. Assign' and
  the RS-26 'Allocate' links become plain text.
* other modules: links to RS-09 point to FD-40 instead (Front Desk keeps its room allocation).
* RS-09 itself is archived by hand (../live screens_ARCHIVE/rs-09-room-assignment-2026-11-30/).
Run:  python docs/change-round-2026-11-30-scripts/assign_room.py      (safe to re-run)
"""
import re, os, glob, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SKIP = ('docs', 'dev-tools', 'PMS_Claude_Code_Build_Prompts', 'tools', 'assets', 'css', 'js', 'node_modules', '.git')

RS09 = '/reservation/rs-09-room-assignment/'
A_RS09 = re.compile(r'[ \t]*<a\b[^>]*href="%s[^"]*"[^>]*>(?:(?!</a>).)*</a>[ \t]*(?:\r?\n)?' % re.escape(RS09), re.S)
CODE_LINK = r'<a href="%s[^"]*">RS-09</a>' % re.escape(RS09)
LI_NOTIF = re.compile(r'[ \t]*<li>\s*<a class="notif__item" href="%s"[^>]*>(?:(?!</a>).)*</a>\s*</li>[ \t]*(?:\r?\n)?' % re.escape(RS09), re.S)
ROOM_FIELD = re.compile(r'[ \t]*<div class="field"[^>]*>\s*<label class="field__label" for="[^"]+">Room number</label>\s*<div class="field__wrap">\s*'
                        r'<select[^>]*>(?:(?!</select>).)*</select>\s*<svg(?:(?!</svg>).)*</svg>\s*</div>\s*</div>[ \t]*(?:\r?\n)?', re.S)
ALLOC_LINK = re.compile(r'<a class="arl-assign" href="/front-desk/fd-40-room-allocation/"[^>]*>(?:(?!</a>).)*</a>', re.S)


def drop_code(h):
    """remove 'RS-09' from a comma list of screen codes"""
    h = re.sub(r',\s*' + CODE_LINK, '', h)
    h = re.sub(CODE_LINK + r',\s*', '', h)
    return re.sub(CODE_LINK, '', h)


def fix_reservation(h, rel):
    h = drop_code(h)
    h = LI_NOTIF.sub('', h)
    h = A_RS09.sub('', h)
    if rel.startswith(('reservation/rs-05-', 'reservation/rs-08-')):
        h = ROOM_FIELD.sub('', h)
    if rel.startswith('reservation/rs-07-'):
        h = h.replace('<dt>Room no.</dt><dd>Assign</dd>', '<dt>Room no.</dt><dd>Not allocated</dd>')
    if rel.startswith('reservation/rs-26-'):
        h = ALLOC_LINK.sub('<span class="field__hint">Not allocated</span>', h)
    return h


def fix_other(h, rel):
    if 'rs-09' not in h and 'RS-09' not in h:
        return h
    if rel.startswith('front-desk/fd-40-'):
        return drop_code(h)
    h = re.sub(r'href="%s[^"]*" data-leads-to="RS-09"' % re.escape(RS09), 'href="/front-desk/fd-40-room-allocation/" data-leads-to="FD-40"', h)
    h = re.sub(r'<a href="%s[^"]*">RS-09</a>' % re.escape(RS09), '<a href="/front-desk/fd-40-room-allocation/">FD-40</a>', h)
    h = h.replace('Room Assignment (RS-09)', 'Room Allocation (FD-40)').replace('Re-assign a room', 'Re-allocate a room')
    h = h.replace('use Room Assignment (RS-09)', 'use Room Allocation (FD-40)')
    return h


if __name__ == '__main__':
    only = sys.argv[1:]
    files = [os.path.join(ROOT, x) for x in only] if only else glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True)
    n = 0
    for fp in files:
        rel = os.path.relpath(fp, ROOT).replace(os.sep, '/')
        if rel.split('/')[0] in SKIP or rel.startswith('reservation/rs-09-'):
            continue
        with open(fp, encoding='utf8', errors='surrogateescape', newline='') as f:
            s = f.read()
        if 'rs-09' not in s and 'RS-09' not in s and 'Room number' not in s and 'Room no.</dt><dd>Assign' not in s and 'arl-assign' not in s:
            continue
        t = fix_reservation(s, rel) if rel.startswith('reservation/') else fix_other(s, rel)
        if t != s:
            with open(fp, 'w', encoding='utf8', errors='surrogateescape', newline='') as f:
                f.write(t)
            n += 1
            print(rel)
    print('pages changed', n)
