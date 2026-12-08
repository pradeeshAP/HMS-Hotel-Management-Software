"""Round 2026-11-14 C (user): Download as PDF / Word / Excel / Print sit BELOW the report;
the bar above keeps only back / Change filters / period. RS-21 previews and the module report pages."""
import os, re

def split_bar(bar_html):
    """return (top_bar, bottom_bar) from one bar holding both parts"""
    k = bar_html.index('<span class="s-spacer"></span>')
    head = bar_html[:k]
    tail = bar_html[k + len('<span class="s-spacer"></span>'):]
    tail = tail[:tail.rindex('</div>')]
    cls = re.match(r'<div class="([^"]+)">', head).group(1)
    top = head + '</div>'
    bottom = f'<div class="{cls} rep-dl"><span class="field__hint">Download as</span>' + tail.replace('<span class="field__hint">Download as</span>', '') + '</div>'
    return re.sub(r'<div class="[^"]+">', f'<div class="{cls} rep-top">', top, count=1), bottom

n = 0
# RS-21: 26 preview modals
p = 'reservation/rs-21-reservation-reports/index.html'
s = open(p, encoding='utf-8').read()
if 'rep-dl' not in s:
    def pv(m):
        body = m.group(0)
        b = re.search(r'<div class="paper-bar rep-pv__bar">.*?</div>(?=<article)', body, re.S)
        top, bottom = split_bar(b.group(0))
        body = body[:b.start()] + top + body[b.end():]
        k = body.index('</article>') + len('</article>')
        return body[:k] + bottom + body[k:]
    s, c = re.subn(r'<div class="modal modal--full rep-pv".*?</article>', pv, s, flags=re.S)
    open(p, 'w', encoding='utf-8', newline='\n').write(s); n += c
# module report pages
for top in sorted(os.listdir('.')):
    if not os.path.isdir(top) or top.startswith('.'):
        continue
    for d in os.listdir(top):
        p = os.path.join(top, d, 'index.html')
        if not os.path.exists(p):
            continue
        s = open(p, encoding='utf-8').read()
        if 'rep-bar' not in s or 'rep-dl' in s:
            continue
        b = re.search(r'<div class="paper-bar no-print rep-bar">.*?</div>(?=\s*<)', s, re.S)
        topb, bottom = split_bar(b.group(0))
        s = s[:b.start()] + topb + s[b.end():]
        am = re.compile('<article class="(?:[^"]* )?paper[ "]').search(s, b.start())
        if not am:
            print('no paper article:', p); continue
        k = s.index('</article>', am.start()) + len('</article>')
        s = s[:k] + '\n          ' + bottom + s[k:]
        open(p, 'w', encoding='utf-8', newline='\n').write(s); n += 1
print('bars split:', n)
