"""Client notes 89, 105, 106, 127 – remove every housekeeping credit-points feature (v2).
Workload is shown in standard minutes (HKS-05 already defines 1 credit = about 30 minutes):
* "Credits" table columns and credit-only fields are removed; the "By credits" allocation method is removed.
* HKS-05 becomes "Task Types & Times": the matrix keeps the standard minutes only; extra credits become extra minutes.
* Figures such as "3.0 / 4.0 credits" become "90 / 120 min"; credit sentences are reworded.
Prints what is still left for a manual pass."""
import re, glob, os, subprocess, sys
from cr import *
from hk_credits import drop_columns, balanced_div, text_of, CRED

F = 30  # minutes per credit (HKS-05 hotel setting)


def mins(x):
    m = int(round(float(x) * F))
    if m >= 120:
        return f'{m // 60} h {m % 60:02d} min'
    return f'{m} min'


def mnum(x):
    return int(round(float(x) * F))


NUM = r'(\d+(?:\.\d+)?)'
RULES = [
    (NUM + r' of ' + NUM + r' credits done', lambda m: f'{mnum(m[1])} of {mnum(m[2])} min done'),
    (r'now ' + NUM + r' of ' + NUM + r' credits', lambda m: f'now {mnum(m[1])} of {mnum(m[2])} min'),
    (NUM + r' / ' + NUM + r' credits', lambda m: f'{mnum(m[1])} / {mnum(m[2])} min'),
    (r'/ ' + NUM + r' credits', lambda m: f'/ {mnum(m[1])} min'),
    (NUM + r' room credits \+ ' + NUM + r' floor travel', lambda m: f'{mins(m[1])} + {mins(m[2])} floor travel'),
    (NUM + r' room credits', lambda m: mins(m[1])),
    (NUM + r' credits incl\. ' + NUM + r' travel', lambda m: f'{mins(m[1])} incl. {mins(m[2])} travel'),
    (r'credits of the section (re)?calculated: ' + NUM, lambda m: f'standard time of the section {m[1] or ""}calculated: {mins(m[2])}'),
    (NUM + r' full-house credits', lambda m: f'{mins(m[1])} standard time at full house'),
    (NUM + r' credits for ' + r'(\d+) attendants', lambda m: f'{mins(m[1])} of work for {m[2]} attendants'),
    (r'(?<![\w.])' + NUM + r' credits?\b', lambda m: mins(m[1])),
    (r'Maximum (\d+) credits', lambda m: f'Maximum {mins(m[1])}'),
    (r'maximum (\d+) credits', lambda m: f'maximum {mins(m[1])}'),
    (r'max (\d+) credits', lambda m: f'max {mins(m[1])}'),
]
PHRASES = [
    ('Task Types &amp; Credits', 'Task Types &amp; Times'), ('Task types &amp; credits', 'Task types &amp; times'), ('Task types & credits', 'Task types & times'),
    ('Task Types & Credits', 'Task Types & Times'),
    ('B · Credits matrix', 'B · Standard times'), ('Credits matrix', 'Standard times'),
    ('Credits and standard minutes by room type and task type', 'Standard minutes by room type and task type'),
    ('Credits and standard minutes for each room type and task. 1 credit = about 30 minutes (hotel setting).', 'Standard minutes for each room type and task.'),
    ('Type credits and minutes into the matrix', 'Type the minutes into the matrix'),
    ('Copies every credit and minute of one room type to another.', 'Copies every standard time of one room type to another.'),
    ('Extra credits added to a task (all room types)', 'Extra minutes added to a task (all room types)'),
    ('Extra credits for', 'Extra minutes for'),
    ('the LCH credits are added to the stayover', 'the LCH minutes are added to the stayover'),
    ('No credits yet', 'No times yet'), ('credits not set', 'time not set'),
    ('Credits for tomorrow’s forecast with the values in the ma', 'Minutes for tomorrow’s forecast with the values in the ma'),
    ('Credit calculator &amp; allocation engine', 'Time calculator &amp; allocation engine'), ('Credit calculator & allocation engine', 'Time calculator & allocation engine'),
    ('Balance credits', 'Balance the minutes'), ('Even out credits across attendants.', 'Even out the minutes across attendants.'),
    ('Credits shown are before the move.', 'Minutes shown are before the move.'),
    ('credits recalculated', 'times recalculated'), ('Credits recalculated', 'Times recalculated'),
    ('and credits recalculated', 'and times recalculated'), ('and credits are updated', 'and times are updated'), ('and credits updated', 'and times updated'),
    ('Ring = credits done of planned', 'Ring = minutes done of planned'),
    ('with their credits and rooms left', 'with their minutes and rooms left'),
    ('times and credits go to productivity', 'times go to productivity'),
    ('Credits done / planned', 'Minutes done / planned'), ('Credits (morning)', 'Minutes (morning)'),
    ('Credits needed', 'Minutes needed'), ('credits needed', 'minutes needed'),
    ('by credits balances the workload', 'by rooms balances the workload'),
    ('Credits of the section are recalculated when you sa', 'The standard time of the section is recalculated when you sa'),
    ('Save – credits of the section are recalculated.', 'Save – the standard time of the section is recalculated.'),
    ('(credits for Deluxe Suite approved by', '(times for Deluxe Suite approved by'),
    ('the old credits stay in use', 'the old times stay in use'),
    ('room credits', 'standard minutes'),
]


def hks05(s):
    s = re.sub(r'<input class="field__input num" type="number" name="cr_[A-Z]+_[A-Z]+"[^>]*>', '', s)
    s = re.sub(r'data-label="([A-Z]{3} [^"]*?) credits · min"', r'data-label="\1 min"', s)
    s = s.replace('credits · min', 'min')

    def extra(m):
        v = float(m.group(1))
        return f'value="{int(round(v * F))}" min="0" max="150" step="5"'
    s = re.sub(r'value="(\d+(?:\.\d+)?)" min="0" max="5" step="0\.1"', extra, s)
    return s


def drop_fields(s):
    n = 0
    while True:
        m = re.search(r'<label class="field__label"[^>]*>[^<]*\b[Cc]redits?\b[^<]*', s[s.find('<main'):])
        if not m:
            break
        base = s.find('<main')
        st = s.rfind('<div class="field', 0, base + m.start())
        en = balanced_div(s, st)
        if st < 0 or en < 0:
            break
        s = s[:st] + s[en:]; n += 1
    s, k = re.subn(r'<label class="check(?: check--radio)?"><input[^>]*value="(?:credits|By credits|Credits)"[^>]*>.*?</label>', '', s, flags=re.S)
    return s, n + k


def convert(s, rel):
    head, main = s[:s.find('<main')], s[s.find('<main'):]
    if 'hks-05' in rel:
        main = hks05(main)
    for a, b in PHRASES:
        main = main.replace(a, b)
    for pat, fn in RULES:
        main = re.sub(pat, fn, main)
    head = head.replace('Task Types &amp; Credits', 'Task Types &amp; Times').replace('Task Types & Credits', 'Task Types & Times')
    return head + main


if __name__ == '__main__':
    touched = []
    for fp in glob.glob(os.path.join(ROOT, 'housekeeping*', '**', '*.html'), recursive=True):
        rel = os.path.relpath(fp, ROOT).replace(os.sep, '/')
        s = rd(rel)
        if not CRED.search(s[s.find('<main'):]):
            continue
        t, a = drop_columns(s)
        # tables with colspan rows: drop the Credits header and its cells by label
        main_i = t.find('<main')
        t = t[:main_i] + re.sub(r'<th scope="col"[^>]*>(?:(?!</th>).)*?Credits \(full house\)(?:(?!</th>).)*</th>', '', t[main_i:], flags=re.S)
        t = re.sub(r'<td class="[^"]*" data-label="Credits[^"]*"[^>]*>.*?</td>', '', t, flags=re.S)
        t, b = drop_fields(t)
        t = convert(t, rel)
        if t != s:
            wr(rel, t); touched.append(rel)
            print(rel, 'columns', a, 'fields', b)
    for rel in touched:
        subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'add-table-sort.py'), rel, '--refresh'], cwd=ROOT, capture_output=True)
        subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'add-mobile-cards.py'), rel, '--refresh'], cwd=ROOT, capture_output=True)
    # what is left
    for rel in touched:
        s = rd(rel); s = s[s.find('<main'):]
        s = re.sub(r'<svg.*?</svg>', '', s)
        left = set(m.group(0).strip()[:120] for m in re.finditer(r'[^<>]{0,60}\b[Cc]redits?\b[^<>]{0,50}', s))
        if left:
            print('LEFT', rel, len(left)); [print('     ', x) for x in sorted(left)[:12]]
    print('pages', len(touched))
