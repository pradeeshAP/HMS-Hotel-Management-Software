import glob,os,re,sys
ROOT='D:/PMS (OR) HMS/live screens'
def rd(p): return open(os.path.join(ROOT,p),encoding='utf8',errors='surrogateescape',newline='').read()
def wr(p,s): open(os.path.join(ROOT,p),'w',encoding='utf8',errors='surrogateescape',newline='').write(s)
def R(p,old,new,n=None,regex=False):
    """replace in file p (glob allowed); n = expected total count (None = at least 1)"""
    files=sorted(glob.glob(os.path.join(ROOT,p),recursive=True)) if any(c in p for c in '*?[') else [os.path.join(ROOT,p)]
    tot=0
    for f in files:
        s=open(f,encoding='utf8',errors='surrogateescape',newline='').read()
        c=len(re.findall(old,s)) if regex else s.count(old)
        if c:
            s=re.sub(old,new,s) if regex else s.replace(old,new)
            open(f,'w',encoding='utf8',errors='surrogateescape',newline='').write(s)
        tot+=c
    ok = (tot>0) if n is None else (tot==n)
    print(('OK ' if ok else '!! ')+f'{tot}x {p}: {old[:70]!r}')
    return tot


def span(t, i, tag=None):
    """(start, end) of the element that opens at index i (balanced on its tag name)."""
    import re as _re
    if tag is None:
        tag = _re.match(r'<([a-zA-Z0-9]+)', t[i:]).group(1)
    d = 0
    for q in _re.finditer(r'<%s\b|</%s>' % (tag, tag), t[i:]):
        d += -1 if q.group(0).startswith('</') else 1
        if d == 0:
            return i, i + q.end()
    raise ValueError('unbalanced ' + tag)


def cut(t, needle, tag=None, before=True):
    """remove the element that contains the attribute text `needle` in its start tag (all occurrences)."""
    n = 0
    while True:
        k = t.find(needle)
        if k < 0:
            return t, n
        i = t.rfind('<', 0, k)
        a, b = span(t, i, tag)
        # eat the preceding newline / whitespace
        while a > 0 and t[a - 1] in ' \t':
            a -= 1
        t = t[:a] + t[b:]
        n += 1


def fix_tiles(t, icons=('layers', 'clock', 'alert', 'check-circle', 'send', 'list')):
    """turn simple tiles <div class="st-tile..."><span class="st-tile__l">L</span><span class="st-tile__v">N</span></div>
    into the project's tile markup (icon, label, number + unit)."""
    import re as _re
    n = [0]

    def one(m):
        ic = icons[n[0] % len(icons)]; n[0] += 1
        return ('%s<span class="st-tile__ic"><svg class="icon" width="18" height="18" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#%s"/></svg></span>'
                '<span class="st-tile__l">%s</span><span class="st-tile__v"><b class="st-tile__n">%s</b><small class="st-tile__u">%s</small></span>'
                % (m.group(1), ic, m.group(2), m.group(3), m.group(4) or ''))
    return _re.sub(r'(<(?:div|a) class="st-tile[^"]*"[^>]*>)<span class="st-tile__l">([^<]*)</span><span class="st-tile__v">([^<]*)</span>(?:<small class="st-tile__u">([^<]*)</small>)?', one, t)
