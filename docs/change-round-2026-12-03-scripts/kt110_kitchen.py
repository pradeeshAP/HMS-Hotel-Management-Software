"""Items 110, 112, 113 (Kitchen).
110 Expo / Pass display (KT-03), All-day count (KT-04) and Recall (KT-07) are removed; the Expo station and the "also show at expo"
setting leave Kitchen Display Setup. 112 Banquet Production List says its data comes from the Function Prospects menu of each event.
113 Shift Handover note: each work line has an "Assigned to" person."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import ROOT, rd, wr
from retire import retire
import tbl

# --- setup --------------------------------------------------------------------------------------------
P = 'kitchen-display-setup/kts-01-stations-and-screens/index.html'
s = rd(P)
if 'KDS-EXPO' in s:
    s = re.sub(r'<tr><td class="dt__td nw" data-label="Station" data-w data-t><strong>Expo</strong>.*?</tr>', '', s, count=1, flags=re.S)
    s = re.sub(r'<option>Expo</option>', '', s)
    wr(P, s)
    tbl.tool_run(P)
P = 'kitchen-display-setup/kts-02-routing-rules/index.html'
s = rd(P)
if 'Also show at expo' in s:
    s = re.sub(r'\s*<div class="field field--toggle"><label class="sw" for="rt-x">.*?</label></div>', '', s, count=1, flags=re.S)
    s = s.replace('<option>Expo</option>', '')
    # table column
    m = re.search(r'<table\b[^>]*>.*?</table>', s, re.S)
    t = m.group(0)
    for tm in tbl.TABLE.finditer(s):
        t0 = tm.group(0)
        if 'Also show at expo' in t0:
            t = tbl.plain(t0)
            hd = tbl.cells(tbl.ROW.search(t).group(0))
            idx = [i for i, c in enumerate(hd) if 'Also show at expo' in c[3]]
            if idx:
                t = tbl.drop_col(t, idx[0])
            s = s[:tm.start()] + t + s[tm.end():]
            break
    wr(P, s)
    tbl.tool_run(P)

# --- KT-06 ----------------------------------------------------------------------------------------------
P = 'kitchen-display/kt-06-banquet-production-list/index.html'
s = rd(P)
s = s.replace('from the banquet event orders (BQ-05, Banquets module – next)', 'from the menu of each Function Prospects (FP) in the event booking (BQ-05) – no FP, no line on this list')
wr(P, s)

# --- CM-08: assigned person ---------------------------------------------------------------------------------
P = 'common/cm-08-shift-handover/index.html'
s = rd(P)
if 'name="assignee1"' not in s:
    def add(m):
        n = m.group(1)
        return m.group(0) + ('<div class="field" data-fw="s"><label class="field__label" for="hw%sa">Assigned to <span class="field__req" title="Required">*</span></label>'
                             '<input class="field__input" id="hw%sa" name="assignee%s" maxlength="40" list="hw-people" placeholder="Person who takes it over"></div>' % (n, n, n))
    s = re.sub(r'<div class="field" data-fw="s"><label class="field__label" for="hw(\d+)d">Due</label><input class="field__input" id="hw\d+d" name="due\d+" type="time"></div>', add, s)
    k = s.find('<div class="hw-row">')
    people = '<datalist id="hw-people"><option value="Executive Chef"><option value="Sous Chef"><option value="Banquet Manager"><option value="Duty Manager"><option value="Stores in-charge"><option value="Shift supervisor"></datalist>'
    s = s[:k] + people + s[k:]
    wr(P, s)

retire({'/kitchen-display/kt-03-expo-pass-display/': '/kitchen-display/kt-02-station-display/',
        '/kitchen-display/kt-04-all-day-count/': '/kitchen-display/kt-02-station-display/',
        '/kitchen-display/kt-07-recall/': '/kitchen-display/kt-02-station-display/'}, tag='2026-12-06') if os.path.isdir(os.path.join(ROOT, 'kitchen-display/kt-03-expo-pass-display')) else None
print('kitchen done')
