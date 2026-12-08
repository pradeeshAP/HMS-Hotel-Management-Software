"""Item 245: Pickup Pace – rows with no data are not shown (pace by segment and channel), and the same for the other
tables of Revenue Management: a body row whose every figure is zero / dash is removed. Usage: rv_empty_rows.py [--dry]. Idempotent."""
import os, re, sys, glob
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr, ROOT

DRY = '--dry' in sys.argv
EMPTY = re.compile(r'^(?:[+−-]?\s*₹?\s*0(?:[.,]0+)?\s*%?|—|–|-|n/a|)$')
tot = 0
for f in sorted(glob.glob(os.path.join(ROOT, 'revenue-management', '*', '*.html'))):
    rel = os.path.relpath(f, ROOT).replace(os.sep, '/')
    s = rd(rel)
    main = s.find('<main'); end = s.find('</main>')
    if main < 0:
        continue
    body = s[main:end]
    out = []

    def row(m):
        r = m.group(0)
        if '<th scope="col"' in r or 'input' in r or 'select' in r:
            return r
        cells = re.findall(r'<td\b[^>]*>(.*?)</td>', r, re.S)
        if len(cells) < 3:
            return r
        vals = [re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', c).replace('&nbsp;', ' ')).strip() for c in cells[1:]]
        if all(EMPTY.match(v) for v in vals):
            out.append(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', cells[0])).strip())
            return ''
        return r
    nb = re.sub(r'<tr\b[^>]*>(?:(?!<tr\b).)*?</tr>\s*', row, body, flags=re.S)
    if out:
        tot += len(out)
        print(rel, out)
        if not DRY:
            wr(rel, s[:main] + nb + s[end:])
print('rows', tot)
