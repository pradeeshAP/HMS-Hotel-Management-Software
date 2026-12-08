"""Item 12 (and 11): the Competitor report (RPM-R05) and the Owner pack (RPM-R06) are not required – removed from
Reports (RPM-15: list, filter sheets, previews, history, schedules) and from Reports & distribution setup (RPS-13);
their pages are moved to the archive. Idempotent."""
import os, re, sys, glob, shutil
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr, cut, span, ROOT

FILES = sorted(glob.glob(ROOT + '/reputation-manager/**/*.html', recursive=True) +
               glob.glob(ROOT + '/reputation-manager-setup/**/*.html', recursive=True))
FILES = [f for f in FILES if '/rpm-r05-' not in f.replace('\\', '/') and '/rpm-r06-' not in f.replace('\\', '/')]


def drop_rows(s, words):
    """remove <tr> rows that name one of the reports"""
    n = 0
    for w in words:
        while True:
            k = s.find(w, s.find('<main'))
            if k < 0:
                break
            i = s.rfind('<tr', 0, k)
            j = s.rfind('</tr>', 0, k)
            if i < 0 or j > i:
                break
            a, b = span(s, i, 'tr')
            s = s[:a] + s[b:]
            n += 1
    return s, n


for f in FILES:
    p = os.path.relpath(f, ROOT).replace('\\', '/')
    s = rd(p); o = s
    s = re.sub(r'<option value="RPM-R0[56] [^"]*"[^>]*>[^<]*</option>', '', s)
    s = s.replace('PDF or Excel (the Competitor report and Owner pack are PDF only).', 'PDF or Excel.')
    for needle in ('data-code="RPM-R05-tile"', 'data-code="RPM-R06-tile"', 'id="sheet-RPM-R05"', 'id="pv-RPM-R05"',
                   'id="sheet-RPM-R06"', 'id="pv-RPM-R06"', 'id="rpm-d18-rpm-r05"', 'id="rpm-d18-rpm-r06"'):
        s, _ = cut(s, needle)
    if 'rps-13-' in p:
        s, _ = drop_rows(s, ['href="#rps-d06-3"'])
        s, _ = cut(s, 'id="rps-d06-3"')
        s, _ = cut(s, 'id="rps-p12-r3"')
    if 'rpm-15-' in p:
        s, _ = drop_rows(s, ['<td class="dt__td">Owner pack</td>', '<td class="dt__td">Competitor report</td>',
                             'href="#rpm-d18-rpm-r05"', 'href="#rpm-d18-rpm-r06"'])
    if s != o:
        wr(p, s)
        print('updated', p)

# archive the two report pages
dst = os.path.join(ROOT, '..', 'live screens_ARCHIVE', 'removed-2026-12-04')
os.makedirs(dst, exist_ok=True)
for d in ('rpm-r05-competitor-report', 'rpm-r06-owner-pack'):
    src = os.path.join(ROOT, 'reputation-manager', d)
    if os.path.isdir(src):
        shutil.move(src, os.path.join(dst, d))
        print('archived', d)

left = [os.path.relpath(f, ROOT) for f in glob.glob(ROOT + '/**/*.html', recursive=True)
        if re.search(r'RPM-R0[56]|rpm-r0[56]', open(f, encoding='utf8', errors='replace').read())]
print('pages still naming R05/R06:', left)

# scheduled list: the Owner pack schedule row
p = 'reputation-manager/rpm-15-reports/scheduled.html'
s = rd(p)
s2, n = drop_rows(s, ['<span class="fd-sub">RPM-R06</span>', '<span class="fd-sub">RPM-R05</span>'])
if n:
    wr(p, s2); print('schedule rows removed', n)
