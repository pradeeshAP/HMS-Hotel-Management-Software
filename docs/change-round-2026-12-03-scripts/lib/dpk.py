"""The project's CSS-only calendar field (<div class="dpk">), copied from a page and given a new id and a date.
Pick-only: there is no text box to type in. Use: dpk(page_html, 'sl06-from', '2026-04-01')."""
import re


def block(t):
    i = t.index('<div class="dpk">')
    depth, pos = 0, i
    for m in re.finditer(r'<div\b|</div>', t[i:]):
        depth += 1 if m.group(0) != '</div>' else -1
        if depth == 0:
            pos = i + m.end()
            break
    return t[i:pos]


def dpk(t, fid, date=None, label=None):
    b = block(t)
    old = re.search(r'class="dpk-f field__input" id="([^"]+)"', b).group(1)
    b = re.sub(r'(\b(?:id|name|for)=")%s(-month|-year)?(")' % re.escape(old), lambda m: m.group(1) + fid + (m.group(2) or '') + m.group(3), b)
    b = b.replace(' checked', '').replace(' selected', '')
    b = re.sub(r'(<input type="radio" name="%s" value="\d+")' % re.escape(fid), r'\1', b)
    if date:
        y, mo, d = date.split('-')
        b = b.replace('<option value="%s">' % mo, '<option value="%s" selected>' % mo, 1)
        b = re.sub(r'(<option value="%s"(?: class="lp")?)>' % y, r'\1 selected>', b, count=1)
        b = b.replace('<input type="radio" name="%s" value="%s">' % (fid, d), '<input type="radio" name="%s" value="%s" checked>' % (fid, d), 1)
    if label:
        b = b.replace('aria-haspopup="dialog">', 'aria-haspopup="dialog" aria-label="%s">' % label, 1)
    return b
