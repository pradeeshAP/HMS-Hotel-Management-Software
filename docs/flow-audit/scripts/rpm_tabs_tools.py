"""Reputation design round 2026-11-16 F (user).

1. View tabs `nav.rpm-tabs > a.rpm-tab` become the project's standard page-link tabs
   (`nav.ltabs > .ltabs__list > a[aria-current]` + `.ltabs__n`, full-width tiles from refresh.css).
2. The list tool row that sat under the tabs (`.s-toolbar.rps-listbar`: "60 reviews" + Columns + Export)
   moves into the tab row (`.rpm-tabtools`); the bare count is dropped (the tab already shows it).
3. Cases (RPM-13): the Board / List switch is removed, the list becomes the index page, list.html is deleted.
4. Setup sections: a tool row under a section title (`h2.fd-sec__t` [+ p.fd-sec__d] + .rps-listbar)
   is wrapped with the title in `.rps-sechead`, so Columns / Export sit on the heading row.

Run from the project root:  python docs/flow-audit/scripts/rpm_tabs_tools.py [--dry]
Idempotent: pages already converted are left alone.
"""
import glob
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf8')
DRY = '--dry' in sys.argv


def read(p):
    with open(p, encoding='utf8', newline='') as f:
        return f.read()


def write(p, t):
    if not DRY:
        with open(p, 'w', encoding='utf8', newline='') as f:
            f.write(t)


def div_end(t, start):
    """index just after the </div> that closes the <div ...> opening at start"""
    depth = 0
    for m in re.compile(r'<(/?)div\b[^>]*>').finditer(t, start):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return m.end()
    raise ValueError('unbalanced div')


COUNT = re.compile(r'<span class="fd-muted(?: rpm-cnt)?">\s*[\d,]+ [a-z][a-z ]*</span>')


def tabs(t):
    n = 0
    while True:
        m = re.search(r'<nav class="rpm-tabs"([^>]*)>(.*?)</nav>', t, re.S)
        if not m:
            return t, n
        attrs, inner = m.group(1), m.group(2)
        inner = re.sub(r'<a class="rpm-tab(?: is-on)?"\s*', '<a ', inner)
        inner = inner.replace('class="tabs__count"', 'class="ltabs__n"')
        end = m.end()
        tools = ''
        # tool rows straight after the tabs
        while True:
            rest = t[end:]
            lead = len(rest) - len(rest.lstrip())
            s = end + lead
            if t.startswith('<div class="s-toolbar"><span class="rpm-vsw">', s):
                end = div_end(t, s)          # Board / List switch: removed
                continue
            if t.startswith('<div class="s-toolbar rps-listbar"', s):
                e = div_end(t, s)
                body = t[s:e]
                body = body[body.index('>') + 1:-len('</div>')]
                body = COUNT.sub('', body).strip()
                tools += body
                end = e
                continue
            break
        nav = '<nav class="ltabs"%s><div class="ltabs__list">%s</div>' % (attrs, inner)
        if tools:
            nav += '<div class="rpm-tabtools">%s</div>' % tools
        nav += '</nav>'
        t = t[:m.start()] + nav + t[end:]
        n += 1


def sechead(t):
    n = 0
    pat = re.compile(r'(<h2 class="fd-sec__t"[^>]*>.*?</h2>(?:<p class="fd-sec__d"[^>]*>.*?</p>)?)(<div class="s-toolbar rps-listbar")', re.S)
    pos = 0
    while True:
        m = pat.search(t, pos)
        if not m:
            return t, n
        # the title must not contain another section (guard against long matches)
        if '<section' in m.group(1) or '</section>' in m.group(1):
            pos = m.start() + 10
            continue
        s = m.start(2)
        e = div_end(t, s)
        new = '<div class="rps-sechead"><div class="rps-sechead__t">%s</div>%s</div>' % (m.group(1), t[s:e])
        t = t[:m.start()] + new + t[e:]
        pos = m.start() + len(new)
        n += 1


def cases():
    d = 'reputation-manager/rpm-13-cases/'
    lst = d + 'list.html'
    if not os.path.exists(lst):
        return
    t = read(lst)
    t = t.replace('rpm13listhtml', 'rpm13indexhtml')
    t = t.replace('href="/reputation-manager/rpm-13-cases/list.html"', 'href="/reputation-manager/rpm-13-cases/"')
    t = t.replace('<title>Cases – List', '<title>Cases – All')
    t = t.replace('Cases – List</caption>', 'Cases – All</caption>')
    write(d + 'index.html', t)
    if not DRY:
        os.remove(lst)
    print('RPM-13: list.html is now index.html (board removed)')


def main():
    cases()
    files = sorted(glob.glob('reputation-manager*/**/*.html', recursive=True))
    tot = [0, 0, 0]
    for f in files:
        t0 = read(f)
        t = t0.replace('href="/reputation-manager/rpm-13-cases/list.html"', 'href="/reputation-manager/rpm-13-cases/"')
        t, a = tabs(t)
        t, b = sechead(t)
        if t != t0:
            write(f, t)
            tot[0] += 1
            tot[1] += a
            tot[2] += b
            print(f, 'tabs', a, 'sechead', b)
    left = [f for f in files if 'rps-listbar' in read(f) and 'rps-sechead' not in read(f)]
    print('changed %d pages, %d tab strips, %d section heads%s' % (tot[0], tot[1], tot[2], ' (dry run)' if DRY else ''))
    print('pages still with a free-standing tool row:', len(left))
    for f in left:
        print('  ', f)


main()
