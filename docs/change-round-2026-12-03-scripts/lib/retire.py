"""Retire screens in one pass over every page: sidebar items to them are removed, other links are repointed to a
replacement or (no replacement) buttons / cards are removed and text links unwrapped; form actions go to the
replacement or '#flow-done'; js/core nav registries drop them; the folders move to ../live screens_ARCHIVE/removed-<tag>/."""
import os, re, glob, shutil
from ed import ROOT, rd, wr, span

SKIP = ('node_modules', '.git')


def pages():
    for f in glob.glob(ROOT + '/**/*.html', recursive=True):
        if not any(x in f for x in SKIP):
            yield f


def retire(mapping, tag='2026-12-04', move=True):
    """mapping: {'/laundry/la-04-production-board/': '/laundry/la-02-guest-laundry-orders/' or None}"""
    olds = list(mapping)
    pat = re.compile('|'.join(re.escape(o) for o in olds))
    changed = 0
    for f in pages():
        rel = os.path.relpath(f, ROOT).replace(os.sep, '/')
        if any(('/' + rel).startswith(o) for o in olds):
            continue                                  # a page that is being retired
        s = open(f, encoding='utf8', errors='surrogateescape', newline='').read()
        if not pat.search(s):
            continue
        o = s
        # 1. sidebar items
        s = re.sub(r'[ \t]*<a class="nav__item[^"]*" href="(?:%s)[^"]*"[^>]*>.*?</a>[ \t]*\r?\n?' % '|'.join(re.escape(x) for x in olds), '', s, flags=re.S)
        # 2. other anchors
        out, pos = [], 0
        for m in re.finditer(r'<a\b[^>]*\bhref="(%s)([^"]*)"[^>]*>' % '|'.join(re.escape(x) for x in olds), s):
            if m.start() < pos:
                continue
            a, b = span(s, m.start(), 'a')
            el = s[a:b]
            rep = mapping[m.group(1)]
            if rep:
                el = el.replace('href="%s%s"' % (m.group(1), m.group(2)), 'href="%s"' % rep, 1)
            else:
                tagtxt = m.group(0)
                if re.search(r'class="[^"]*\b(btn|card|tile|st-tile|hks-card|fds-card|nav__)', tagtxt):
                    el = ''
                else:
                    inner = el[len(tagtxt):-len('</a>')]
                    el = '<span>%s</span>' % inner
            out.append(s[pos:a]); out.append(el); pos = b
        out.append(s[pos:]); s = ''.join(out)
        # 3. form actions
        s = re.sub(r'(formaction|action)="(%s)[^"]*"' % '|'.join(re.escape(x) for x in olds),
                   lambda m: '%s="%s"' % (m.group(1), mapping[m.group(2)] or '#flow-done'), s)
        if s != o:
            open(f, 'w', encoding='utf8', errors='surrogateescape', newline='').write(s)
            changed += 1
    # js registries
    for js in glob.glob(ROOT + '/js/core/*.js'):
        t = open(js, encoding='utf8').read(); o = t
        t = ''.join(l for l in t.splitlines(True) if not any(x in l for x in olds))
        if t != o:
            open(js, 'w', encoding='utf8').write(t)
    if move:
        dst = os.path.join(ROOT, '..', 'live screens_ARCHIVE', 'removed-' + tag)
        os.makedirs(dst, exist_ok=True)
        for o in olds:
            src = os.path.join(ROOT, o.strip('/'))
            if os.path.isdir(src):
                shutil.move(src, os.path.join(dst, os.path.basename(o.strip('/'))))
                print('archived', o)
    print('pages changed', changed)
