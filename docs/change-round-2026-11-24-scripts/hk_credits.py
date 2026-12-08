"""Client notes 89, 105, 106, 127: remove every housekeeping credit-points feature.
* Table columns whose title says Credits are removed (header + cells), then sort / phone cards are refreshed.
* Form fields whose label says credits, and the "By credits" allocation method, are removed.
* Text fragments such as "3.0 / 4.0 credits", "0.6 credits" and "credits done of planned" are reworded (rooms / minutes).
Prints what is still left, for a manual pass."""
import re, glob, os, subprocess, sys
from cr import *

CRED = re.compile(r'\bcredits?\b', re.I)
SKIP = re.compile(r'credit (?:card|note|limit)|credit[- ]card', re.I)


def text_of(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'<svg.*?</svg>', '', h, flags=re.S))).strip()


def cells(row):
    return list(re.finditer(r'<t([hd])\b[^>]*>.*?</t\1>', row, re.S))


def drop_columns(s):
    changed = 0

    def fix_table(m):
        nonlocal changed
        t = m.group(0)
        if '<table' in t[6:]:
            return t
        head = re.search(r'<thead\b.*?</thead>', t, re.S)
        if not head:
            return t
        hrow = re.search(r'<tr\b.*?</tr>', head.group(0), re.S)
        if not hrow:
            return t
        ths = cells(hrow.group(0))
        idx = [i for i, c in enumerate(ths) if CRED.search(text_of(c.group(0))) and not SKIP.search(text_of(c.group(0)))]
        if not idx or re.search(r'colspan', t):
            return t

        def strip_row(row):
            cs = cells(row)
            if len(cs) != len(ths):
                return row
            out, last = '', 0
            for i, c in enumerate(cs):
                out += row[last:c.start()]
                if i not in idx:
                    out += c.group(0)
                last = c.end()
            return out + row[last:]
        t2 = re.sub(r'<tr\b.*?</tr>', lambda r: strip_row(r.group(0)), t, flags=re.S)
        if t2 != t:
            changed += 1
        return t2
    s = re.sub(r'<table\b.*?</table>', fix_table, s, flags=re.S)
    return s, changed


def balanced_div(s, start):
    depth, i = 0, start
    while True:
        a = s.find('<div', i); b = s.find('</div>', i)
        if b < 0:
            return -1
        if a != -1 and a < b:
            depth += 1; i = a + 4
        else:
            depth -= 1; i = b + 6
            if depth == 0:
                return i


def drop_fields(s):
    n = 0
    while True:
        m = re.search(r'<label class="field__label"[^>]*>[^<]*\b[Cc]redits?\b[^<]*', s)
        if not m:
            break
        st = s.rfind('<div class="field', 0, m.start())
        en = balanced_div(s, st)
        if st < 0 or en < 0 or en < m.end():
            break
        s = s[:st] + s[en:]; n += 1
    # radio / check options for credits
    s, k = re.subn(r'<label class="check(?: check--radio)?"><input[^>]*value="(?:credits|By credits|Credits)"[^>]*>.*?</label>', '', s, flags=re.S)
    return s, n + k


TEXT = [
    (r' · \d+(?:\.\d)? / \d+(?:\.\d)? credits', ''),
    (r'\d+(?:\.\d)? / \d+(?:\.\d)? credits', ''),
    (r' · \d+(?:\.\d)? of \d+(?:\.\d)? credits done', ''),
    (r'\d+(?:\.\d)? of \d+(?:\.\d)? credits done · ', ''),
    (r' · \d+(?:\.\d)? credits', ''),
    (r'\(\+?\d+(?:\.\d)? credits?\)', ''),
    (r'Ring = credits done of planned', 'Ring = rooms done of planned'),
    (r'credits incl\. \d+(?:\.\d)? travel', 'rooms'),
    (r'(\d+(?:\.\d)?) full-house credits', r'\1 rooms'),
    (r' · \d+(?:\.\d)? full-house credits', ''),
    (r'Task [Tt]ypes &amp; [Cc]redits', 'Task Types &amp; Times'),
    (r'Task types &amp; credits', 'Task types &amp; times'),
    (r'Task types & credits', 'Task types & times'),
    (r'Credits matrix', 'Standard times'),
    (r'Max(?:imum)? (\d+) credits', r'Max \1 rooms'),
    (r'maximum (\d+) credits', r'maximum \1 rooms'),
    (r'max (\d+) credits', r'max \1 rooms'),
    (r'by credits balances the workload', 'by rooms balances the workload'),
    (r'Credits needed', 'Room cleans needed'),
    (r'credits needed', 'room cleans needed'),
    (r' credits set for \d of \d room types ·', ' standard times set for every room type ·'),
    (r'(\d+(?:\.\d)?) credits', r'\1 rooms'),
    (r'\bcredits\b', 'rooms'),
    (r'\bCredits\b', 'Rooms'),
    (r'\bcredit\b', 'room'),
]


def reword(s):
    head, main = s[:s.find('<main')], s[s.find('<main'):]
    for a, b in TEXT:
        main = re.sub(a, b, main)
    return head + main


if __name__ == '__main__':
    files = [f for f in glob.glob(os.path.join(ROOT, 'housekeeping*', '**', '*.html'), recursive=True)]
    touched = []
    for fp in files:
        rel = os.path.relpath(fp, ROOT).replace(os.sep, '/')
        s = rd(rel)
        if not CRED.search(s[s.find('<main'):]):
            continue
        t, a = drop_columns(s)
        t, b = drop_fields(t)
        t = reword(t)
        if t != s:
            wr(rel, t); touched.append(rel)
            print(rel, 'columns', a, 'fields', b)
    for rel in touched:
        subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'add-table-sort.py'), rel, '--refresh'], cwd=ROOT, capture_output=True)
        subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'add-mobile-cards.py'), rel, '--refresh'], cwd=ROOT, capture_output=True)
    open(os.path.join(ROOT, 'docs', 'change-round-2026-11-24-scripts', 'hk_credits_touched.txt'), 'w').write('\n'.join(touched))
    print('pages', len(touched))
