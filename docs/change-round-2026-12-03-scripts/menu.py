"""Site-wide menu and link changes of the client notes 26-28 Nov 2026 (round started 2026-12-03).
Every operation is idempotent; re-run after adding pages:  python docs/change-round-2026-12-03-scripts/menu.py [glob]
Horizontal-menu categories live in js/theme/theme-studio.js (CATS) and are edited there by hand.
"""
import re, os, glob, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SKIP = ('docs', 'dev-tools', 'PMS_Claude_Code_Build_Prompts', 'tools', 'assets', 'css', 'js', 'node_modules', '.git')

# --- 1. menu items removed from the sidebar (data-nav, optional href fragment) -------------------------
REMOVE = [
    ('RS-17', None),                                  # 210 Room Calendar moves to Front Desk (FD-41)
]
# --- 2. links redirected (old href prefix -> new href prefix, old code -> new code) ---------------------
REDIRECT = [
    ('/reservation/rs-17-room-calendar-tape-chart/', '/front-desk/fd-41-room-calendar/', 'RS-17', 'FD-41'),  # 210
]
# --- 3. sidebar labels renamed (data-nav, optional href fragment, new label, new title or None) ---------
RENAME = [
    ('RV-03', None, 'Pickup Pace', 'Pickup Pace'),                                   # 244
    ('RV-11', None, 'Groups &amp; Recommendations', 'Groups &amp; Recommendations'),  # 262
]
# --- 3b. sidebar items swapped for another screen (data-nav, new href, new code, new label, new icon) -------
SWAP = [
    ('RV-09', '/revenue-management/rv-13-channel-manager/', 'RV-13', 'Channel Manager', 'globe'),  # 260 / 268: Parity lives in the Channel Manager
]
# --- 4. group headings renamed (data-group, new summary label) ------------------------------------------
GROUP_RENAME = []


def item_re(code, frag):
    h = r'[^"]*' + (re.escape(frag) + r'[^"]*' if frag else '')
    return re.compile(r'[ \t]*<a class="nav__item[^"]*" href="%s" data-nav="%s"[^>]*>.*?</a>\r?\n' % (h, re.escape(code)), re.S)


def fix(h):
    o = h
    a = h.find('<aside'); b = h.find('</aside>', a)
    nav = h[a:b] if a >= 0 and b > a else ''
    if nav:
        n2 = nav
        for code, frag in REMOVE:
            n2 = item_re(code, frag).sub('', n2)
        for code, frag, label, title in RENAME:
            def rn(m):
                t = re.sub(r'(<span class="nav__label">)[^<]*', lambda q: q.group(1) + label, m.group(0), count=1)
                if title is not None:
                    t = re.sub(r' title="[^"]*"', ' title="%s"' % title, t, count=1)
                return t
            n2 = item_re(code, frag).sub(rn, n2)
        for code, href, ncode, label, icon in SWAP:
            def sw(m):
                t = m.group(0)
                t = re.sub(r' href="[^"]*"', ' href="%s"' % href, t, count=1)
                t = t.replace('data-nav="%s"' % code, 'data-nav="%s"' % ncode, 1)
                t = re.sub(r' title="[^"]*"', ' title="%s"' % label, t, count=1)
                t = re.sub(r'(<span class="nav__label">)[^<]*', lambda q: q.group(1) + label, t, count=1)
                t = re.sub(r'sprite\.svg#[\w-]+', 'sprite.svg#' + icon, t, count=1)
                return t
            n2 = item_re(code, None).sub(sw, n2)
        for g, label in GROUP_RENAME:
            m = re.search(r'(<details class="nav__sub" data-group="%s"[^>]*>\s*<summary.*?<span class="nav__label">)([^<]*)' % re.escape(g), n2, re.S)
            if m and m.group(2) != label:
                n2 = n2[:m.start(2)] + label + n2[m.end(2):]
        h = h[:a] + n2 + h[b:]
    for old, new, c1, c2 in REDIRECT:
        if old in h:
            h = re.sub(r'href="%s([^"]*)"((?:\s+[\w-]+="[^"]*")*?)(\s+data-(?:leads-to|nav|opens)=")%s"' % (re.escape(old), re.escape(c1)),
                       lambda m: 'href="%s%s"%s%s%s"' % (new, m.group(1), m.group(2), m.group(3), c2), h)
            h = h.replace('href="%s' % old, 'href="%s' % new)
    return h


def pages(pat=None):
    if pat:
        yield from glob.glob(os.path.join(ROOT, pat), recursive=True)
        return
    for d, ds, fs in os.walk(ROOT):
        rel = os.path.relpath(d, ROOT).replace('\\', '/')
        if rel.split('/')[0] in SKIP:
            ds[:] = []
            continue
        for f in fs:
            if f.endswith('.html'):
                yield os.path.join(d, f)


if __name__ == '__main__':
    n = 0
    for p in pages(sys.argv[1] if len(sys.argv) > 1 else None):
        s = open(p, encoding='utf8', errors='surrogateescape', newline='').read()
        t = fix(s)
        if t != s:
            open(p, 'w', encoding='utf8', errors='surrogateescape', newline='').write(t)
            n += 1
    print('pages changed', n)
