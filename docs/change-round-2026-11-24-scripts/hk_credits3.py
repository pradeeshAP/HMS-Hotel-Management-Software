"""Last pass of the credit removal (client notes 127): the spots the general rules could not change safely."""
import re, glob, os
from cr import *

F = 30


def m(x):
    return int(round(float(x) * F))


def fix(rel, s):
    head, t = s[:s.find('<main')], s[s.find('<main'):]
    # dt Credits / dd value  -> standard time
    t = re.sub(r'<div><dt>Credits</dt><dd>(\d+(?:\.\d+)?)</dd></div>', lambda x: f'<div><dt>Standard time</dt><dd>{m(x.group(1))} min</dd></div>', t)
    t = re.sub(r'<div><dt>Credits</dt><dd class="num">(\d+(?:\.\d+)?)</dd></div>', lambda x: f'<div><dt>Minutes</dt><dd class="num">{m(x.group(1)):,}</dd></div>', t)
    # hero numbers "3.0/4.0 credits" -> minutes
    t = re.sub(r'<b class="num">(\d+(?:\.\d+)?)<small>/(\d+(?:\.\d+)?)</small></b><span>credits</span>',
               lambda x: f'<b class="num">{m(x.group(1))}<small>/{m(x.group(2))}</small></b><span>min of work</span>', t)
    # HK-04 method + max
    t = re.sub(r'<label><input type="radio" name="method" value="credits" required><span>By credits</span></label>', '', t)
    t = re.sub(r'<div class="ap-f ap-f--n"><span>Max credits</span><b class="num">16\.0</b><small>HKS-10 · trainee 10</small></div>',
               '<div class="ap-f ap-f--n"><span>Max work a day</span><b class="num">8 h</b><small>HKS-10 · trainee 5 h</small></div>', t)
    t = t.replace('Credits GDLX / PDLX 1.0 dep · 0.6 stay · DLXS 2.0 / 1.2 (HKS-05)', 'Standard times GDLX / PDLX 30 min dep · 18 min stay · DLXS 60 / 36 min (HKS-05)')
    t = re.sub(r'credits incl\. (\d+(?:\.\d+)?) travel', lambda x: f'min incl. {m(x.group(1))} min travel', t)
    t = t.replace('Both columns and credits are recalculated.', 'Both columns and times are recalculated.')
    t = t.replace('decides each room’s task type, credits and order', 'decides each room’s task type, standard time and order')
    t = t.replace('The credits of the sheet are recalculated', 'The standard time of the sheet is recalculated')
    # HKS-01
    t = t.replace('7 task types · credits set for 3 of 4 room types', '7 task types · standard times set for 3 of 4 room types')
    t = t.replace('Credits for Deluxe Suite approved (departure 2.0, stayover 1.2)', 'Standard times for Deluxe Suite approved (departure 60 min, stayover 36 min)')
    t = t.replace('>Enter credits →<', '>Enter standard times →<')
    t = t.replace('Every room type has credits and a checklist', 'Every room type has standard times and a checklist')
    t = t.replace('Premium Suite: no credits and no departure checklist', 'Premium Suite: no standard times and no departure checklist')
    t = t.replace('data-leads-to="HKS-05">Credits</a>', 'data-leads-to="HKS-05">Standard times</a>')
    t = t.replace('every room type has credits and a checklist', 'every room type has standard times and a checklist')
    t = t.replace('title="Premium Suite (PRMS) has no credits yet"', 'title="Premium Suite (PRMS) has no standard times yet"')
    # HKS-05
    t = t.replace('<span class="fd-sub">credits</span>', '<span class="fd-sub">minutes</span>')
    t = t.replace('<th scope="col" class="dt__th--right">Credits</th>', '<th scope="col" class="dt__th--right">Minutes</th>')
    t = t.replace('Premium Suite (PRMS) has no credits yet.', 'Premium Suite (PRMS) has no standard times yet.')
    t = t.replace('Premium Suite credits (7 tasks) wait for', 'Premium Suite standard times (7 tasks) wait for')
    t = t.replace('is left out of the workload until its credits are entered', 'is left out of the workload until its standard times are entered')
    t = t.replace('Saved – credit changes sent for approval', 'Saved – time changes sent for approval')
    t = t.replace('Credits 0.1–10 with one decimal, minutes 5–240.', 'Minutes 5–240.')
    t = t.replace('The cleaning task types, the credits and standard minutes of each task', 'The cleaning task types, the standard minutes of each task')
    t = t.replace('The credit changes wait for', 'The time changes wait for')
    t = t.replace('well under the maximum of 16.0. Premium Suite room 517 is not included (no credits).', 'well under the maximum of 8 hours. Premium Suite room 517 is not included (no standard times).')
    t = t.replace('The allocation uses credits to share the work fairly.', 'The allocation uses the standard minutes to share the work fairly.')
    t = t.replace('Credit changes wait for approval (DA-03)', 'Time changes wait for approval (DA-03)')
    t = t.replace('Press Save matrix – credit changes go to', 'Press Save matrix – time changes go to')
    t = re.sub(r'(\d+(?:\.\d+)?) credits \(48 Garden Deluxe \+ 40 Pool Deluxe × 1\.0, 3 Deluxe Suites × 2\.0\)',
               lambda x: f'{m(x.group(1)) // 60} h {m(x.group(1)) % 60:02d} min (48 Garden Deluxe + 40 Pool Deluxe × 30 min, 3 Deluxe Suites × 60 min)', t)
    t = re.sub(r'(<td[^>]*data-label="Credits"[^>]*>)', r'\1', t)
    # turndown
    t = t.replace('<div><dt>Credits</dt><dd>0.2 per standard room, 0.4 per Deluxe Suite (Premium Suite: not entered yet)',
                  '<div><dt>Standard time</dt><dd>6 min per standard room, 12 min per Deluxe Suite (Premium Suite: not entered yet)')
    # HKS-10, HKS-O01, HK-18, HK-20, HK-R02, HK-R10, HK-O02
    t = t.replace('credits for the extra floor.', 'minutes for the extra floor.')
    t = t.replace('7 task types · credits for 3 of 4 room types (Premium Suite missing)', '7 task types · standard times for 3 of 4 room types (Premium Suite missing)')
    t = t.replace('Credits Deluxe Suite (departure / stayover)', 'Standard times Deluxe Suite (departure / stayover)')
    t = t.replace('Default method / maximum credits', 'Default method / maximum work a day')
    t = t.replace('Floor travel credit / maximum floors', 'Floor travel time / maximum floors')
    t = t.replace('max credits 10', 'max 5 h a day')
    t = t.replace('departures × 1.0 + stayovers × 0.6 (+ deep clean planned); attendants needed = credits ÷ 16 (HKS-10), rounded up.',
                  'departures × 30 min + stayovers × 18 min (+ deep clean planned); attendants needed = minutes ÷ 480 (8 h, HKS-10), rounded up.')
    t = t.replace('Credits = departures × 1.0 + stayovers × 0.6 + deep clean', 'Minutes = departures × 30 + stayovers × 18 + deep clean')
    t = t.replace('needed = credits ÷ 16, rounded up.', 'needed = minutes ÷ 480 (8 h), rounded up.')
    t = t.replace('credits / shift', 'min / shift')
    t = re.sub(r'>credits<', '>min<', t)
    t = re.sub(r'>Credits<', '>Minutes<', t)
    return head + t


if __name__ == '__main__':
    for fp in glob.glob(os.path.join(ROOT, 'housekeeping*', '**', '*.html'), recursive=True):
        rel = os.path.relpath(fp, ROOT).replace(os.sep, '/')
        s = rd(rel)
        t = fix(rel, s)
        if t != s:
            wr(rel, t)
    import sys
    sys.stdout.reconfigure(encoding='utf-8')
    for fp in sorted(glob.glob(os.path.join(ROOT, 'housekeeping*', '**', '*.html'), recursive=True)):
        rel = os.path.relpath(fp, ROOT).replace(os.sep, '/')
        s = rd(rel); s = s[s.find('<main'):]
        s = re.sub(r'<svg.*?</svg>', '', s)
        left = sorted(set(x.group(0).strip()[:140] for x in re.finditer(r'[^<>]{0,70}\b[Cc]redits?\b[^<>]{0,60}', s)
                          if 'hks-05-task-types-and-credits' not in x.group(0) and 'HKS-05-credits' not in x.group(0)))
        if left:
            print('LEFT', rel); [print('    ', y) for y in left]
