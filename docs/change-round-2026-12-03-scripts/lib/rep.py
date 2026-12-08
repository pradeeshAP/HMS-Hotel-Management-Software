"""Report registry helpers: AN-01 (report library cards), ANS-01 (registry rows) and a module's own report library page."""
import re, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from ed import ROOT, rd, wr, span

AN01 = 'analytics-and-reports/an-01-report-library/index.html'
ANS01 = 'analytics-and-reports-setup/ans-01-report-registry/index.html'


def _card_span(s, code):
    k = s.find('data-code="%s-card"' % code)
    if k < 0:
        return None
    a = s.rfind('<article', 0, k)
    return span(s, a, 'article')


def _row_span(s, code):
    k = s.find('<b class="num">%s</b>' % code)
    if k < 0:
        return None
    a = s.rfind('<tr', 0, k)
    b = s.find('</tr>', k) + 5
    return a, b


def drop(code):
    """remove a report from AN-01, ANS-01 (and the 'registry' list of ANS-01 only)"""
    for P, fn in ((AN01, _card_span), (ANS01, _row_span)):
        s = rd(P)
        sp = fn(s, code)
        if sp:
            a, b = sp
            while a > 0 and s[a - 1] in ' \t':
                a -= 1
            if s[b:b + 2] == '\r\n':
                b += 2
            elif s[b:b + 1] == '\n':
                b += 1
            wr(P, s[:a] + s[b:])


def rename(old, new, code=None):
    """rename the visible name of a report in AN-01 / ANS-01 (link text)"""
    for P in (AN01, ANS01):
        s = rd(P)
        if code:
            if P == AN01:
                sp = _card_span(s, code)
            else:
                sp = _row_span(s, code)
            if not sp:
                continue
            a, b = sp
            seg = s[a:b].replace('>%s<' % old, '>%s<' % new)
            wr(P, s[:a] + seg + s[b:])
        else:
            wr(P, s.replace('>%s<' % old, '>%s<' % new))


def add(code, name, href, like):
    """new report: clone the card / row of report `like`"""
    for P, fn in ((AN01, _card_span), (ANS01, _row_span)):
        s = rd(P)
        if fn(s, code):
            continue
        sp = fn(s, like)
        if not sp:
            continue
        a, b = sp
        seg = s[a:b]
        old_name = re.search(r'<a class="fd-link" href="[^"]*">([^<]*)</a>', seg).group(1)
        old_href = re.search(r'<a class="fd-link" href="([^"]*)"', seg).group(1)
        seg = seg.replace(old_href, href).replace(like, code).replace(like.lower(), code.lower()).replace('>%s<' % old_name, '>%s<' % name)
        seg = re.sub(r'(id|for|name)="([a-z]+)-\d+"', lambda m: '%s="%s-%s"' % (m.group(1), m.group(2), code.lower()), seg)
        wr(P, s[:b] + '\n' + seg + s[b:])
