"""Round 2026-11-14 C, second pass on the #rep-filters sheets: From / To first;
drop filters the period already covers (As on, Period, Year, Month)."""
import os, re
DROP = {'as on', 'period', 'year', 'month'}
n = 0
for top in sorted(os.listdir('.')):
    if not os.path.isdir(top) or top.startswith('.'):
        continue
    for d in os.listdir(top):
        p = os.path.join(top, d, 'index.html')
        if not os.path.exists(p):
            continue
        s = open(p, encoding='utf-8').read()
        m = re.search(r'(<div class="rep-filters rep-f2">\n)(.*?)(\n\s*</div></div>\s*<div class="modal__foot">)', s, re.S)
        if not m or 'id="rep-filters"' not in s:
            continue
        fields = m.group(2).split('\n')
        def lab(f):
            x = re.search(r'class="field__label"[^>]*>(.*?)</label>', f)
            return x.group(1).strip().lower() if x else ''
        fields = [f for f in fields if f.strip() and lab(f) not in DROP]
        fields.sort(key=lambda f: {'from': 0, 'to': 1}.get(lab(f), 2))
        new = m.group(1) + '\n'.join(fields) + m.group(3)
        if new != m.group(0):
            s = s[:m.start()] + new + s[m.end():]
            open(p, 'w', encoding='utf-8', newline='\n').write(s)
            n += 1
print('sheets tidied:', n)
