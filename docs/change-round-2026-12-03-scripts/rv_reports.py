"""Items 244, 262, 266, 267 – Revenue Management names and reports.
244 – RV-03 'Pickup & Pace' → 'Pickup Pace' (page title, heading, links that name it; sidebar by menu.py).
262 – RV-11 'Recommendation(s)' → 'Groups & Recommendations'.
266 – RV-R09 'Top Accounts Production' → 'Productivity Report'.
267 – RV-R08 Denials & Regrets removed: page archived to ../live screens_ARCHIVE/, its rows taken out of RV-12, AN-01 and ANS-01.
Idempotent."""
import os, re, sys, shutil, glob
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr, ROOT

# 267
src = os.path.join(ROOT, 'revenue-management/rv-r08-denials-and-regrets')
dst = os.path.join(ROOT, '..', 'live screens_ARCHIVE', 'archived-2026-12-03', 'rv-r08-denials-and-regrets')
if os.path.isdir(src):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.move(src, dst)
    print('RV-R08 archived')
for p, pat in (('revenue-management/rv-12-revenue-reports/index.html', r'\s*<article class="rep-row" data-code="RV-R08-tile">.*?</article>'),
               ('analytics-and-reports/an-01-report-library/index.html', r'\s*<article class="an-card[^"]*" data-code="RV-R08-card">.*?</article>'),
               ('analytics-and-reports-setup/ans-01-report-registry/index.html', r'\s*<tr class="gl-row rg-revenue">(?:(?!</tr>).)*?<b class="num">RV-R08</b>.*?</tr>')):
    s = rd(p)
    s2, n = re.subn(pat, '', s, count=1, flags=re.S)
    if n:
        wr(p, s2)
    print(p, 'removed', n, 'left', s2.count('RV-R08'))

# renames inside pages (not the sidebar – menu.py does that)
REN = [('revenue-management/rv-03-pickup-and-pace/index.html', [('Pickup &amp; Pace', 'Pickup Pace'), ('Pickup & Pace', 'Pickup Pace')]),
       ('revenue-management/rv-11-pricing-recommendations/index.html', []),
       ('revenue-management/rv-r09-top-accounts-production/index.html', [('Top Accounts Production', 'Productivity Report'), ('Top accounts production', 'Productivity report')])]


def outside_nav(s, pairs):
    a = s.find('<aside')
    b = s.find('</aside>', a)
    head, nav, tail = (s[:a], s[a:b], s[b:]) if a >= 0 else (s, '', '')
    for o, n in pairs:
        head = head.replace(o, n)
        tail = tail.replace(o, n)
    return head + nav + tail


for p, pairs in REN:
    s = rd(p)
    o = s
    s = outside_nav(s, pairs)
    if 'rv-11' in p:
        s = re.sub(r'<title>[^<]*</title>', '<title>Groups &amp; Recommendations · Aviv PMS</title>', s, count=1)
        s = re.sub(r'(<h1 class="page-header__title">)[^<]*', r'\1Groups &amp; Recommendations', s, count=1)
        s = re.sub(r'(<span aria-current="page">)[^<]*(</span>)', r'\1Groups &amp; Recommendations\2', s, count=1)
    if s != o:
        wr(p, s)
    print(p, re.search(r'<title>([^<]*)', s).group(1), '|', re.search(r'page-header__title">([^<]*)', s).group(1))

# links elsewhere that name these screens
n = 0
for f in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    rel = os.path.relpath(f, ROOT).replace(os.sep, '/')
    if rel.split('/')[0] in ('docs', 'dev-tools', 'MY WORK', 'PMS_Claude_Code_Build_Prompts', 'node_modules'):
        continue
    s = rd(rel)
    if 'Top Accounts Production' not in s and 'Pickup &amp; Pace' not in s and 'Pickup & Pace' not in s and 'Pricing Recommendations' not in s:
        continue
    t = outside_nav(s, [('Top Accounts Production', 'Productivity Report'), ('Pickup &amp; Pace', 'Pickup Pace'), ('Pickup & Pace', 'Pickup Pace'),
                        ('Pricing Recommendations', 'Groups &amp; Recommendations')])
    if t != s:
        wr(rel, t)
        n += 1
print('pages with renamed links', n)
