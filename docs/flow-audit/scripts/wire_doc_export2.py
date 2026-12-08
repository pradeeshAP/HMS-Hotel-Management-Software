"""Round 2026-11-16: a lone PDF / Word / Excel button (not inside a "Download as" bar) offers only one format.
Make it open the A4 preview, where PDF, Word, Excel and Print are all offered (data-doc="export").
Idempotent. Run from the project root."""
import os, re

SKIP = {'docs', 'tools', 'dev-tools', 'node_modules', '.git', 'assets', 'css', 'js', 'PMS_Claude_Code_Build_Prompts', '.claude'}
BAR = re.compile(r'<div class="[^"]*\b(?:paper-bar|rep-dl|rep-bar)\b[^"]*"[^>]*>.*?</div>', re.S)
CTL = re.compile(r'<(a|button) data-doc="(pdf|excel|word)"')
n = pages = 0
for top in sorted(os.listdir('.')):
    if top in SKIP or not os.path.isdir(top):
        continue
    for root, dirs, files in os.walk(top):
        for f in files:
            if not f.endswith('.html'):
                continue
            p = os.path.join(root, f)
            s = open(p, encoding='utf-8').read()
            if 'data-doc="' not in s:
                continue
            bars = [(m.start(), m.end()) for m in BAR.finditer(s)]
            out, last, changed = [], 0, 0
            for m in CTL.finditer(s):
                if any(a <= m.start() < b for a, b in bars):
                    continue
                out.append(s[last:m.start()])
                out.append('<%s data-doc="export"' % m.group(1))
                last = m.end()
                changed += 1
            if changed:
                out.append(s[last:])
                open(p, 'w', encoding='utf-8', newline='\n').write(''.join(out))
                n += changed
                pages += 1
print('lone format buttons now opening the preview:', n, 'on', pages, 'pages')
