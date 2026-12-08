"""Item 179: Modify opens the booking with its details – RS-08 date pickers pre-filled (arrival / departure) for every
booking variant, and every Modify button in RS-07 carries the booking number (#FKnnnnn). Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
import bk
B = {b['id']: b for b in bk.load()}
import json, datetime as _dt
for _k, _v in json.load(open(os.path.join(os.path.dirname(__file__), 'lib/rs07_extra.json'), encoding='utf8')).items():
    if _k not in B:
        _d = lambda t: _dt.date(2026 if bk.MON[t.split()[1]] >= 9 else 2027, bk.MON[t.split()[1]], int(t.split()[0]))
        B[_k] = {'arr': _d(_v['arr']), 'dep': _d(_v['dep'])}
P = os.path.join(bk.ROOT, 'reservation/rs-08-modify-reservation/index.html')
s = open(P, encoding='utf8', newline='').read()


def set_date(block, fid, date):
    block = re.sub(r'(<select class="dpk-m" name="%s-month"[^>]*>)(.*?)(</select>)' % fid,
                   lambda m: m.group(1) + re.sub(r' selected', '', m.group(2)).replace(f'value="{date.month:02d}"', f'value="{date.month:02d}" selected', 1) + m.group(3), block, count=1, flags=re.S)
    block = re.sub(r'(<select class="dpk-y" name="%s-year"[^>]*>)(.*?)(</select>)' % fid,
                   lambda m: m.group(1) + re.sub(r' selected', '', m.group(2)).replace(f'value="{date.year}"', f'value="{date.year}" selected', 1) + m.group(3), block, count=1, flags=re.S)
    block = re.sub(r'(<input type="radio" name="%s" value="\d+")( checked)?' % fid, r'\1', block)
    block = block.replace(f'<input type="radio" name="{fid}" value="{date.day:02d}"', f'<input type="radio" name="{fid}" value="{date.day:02d}" checked', 1)
    return block


n = 0
parts = re.split(r'(<div class="variant v-FK\d{5}[^"]*">)', s)
for k in range(1, len(parts), 2):
    bid = re.search(r'FK\d{5}', parts[k]).group(0)
    b = B.get(bid)
    if not b:
        continue
    v = parts[k + 1]
    ids = re.findall(r'<label class="field__label" for="(f\d+)">(Arrival|Departure)</label>\s*<div class="dpk[^"]*">', v)
    for fid, lab in ids:
        v = set_date(v, fid, b['arr'] if lab == 'Arrival' else b['dep'])
        n += 1
    parts[k + 1] = v
s = ''.join(parts)
open(P, 'w', encoding='utf8', newline='').write(s)
print('date pickers filled', n)

P7 = os.path.join(bk.ROOT, 'reservation/rs-07-reservation-details/index.html')
t = open(P7, encoding='utf8', newline='').read()
parts = re.split(r'(<div class="variant[^"]*v-FK\d{5}[^>]*>)', t)
m = 0
for k in range(1, len(parts), 2):
    bid = re.search(r'FK\d{5}', parts[k]).group(0)
    new = parts[k + 1].replace('href="/reservation/rs-08-modify-reservation/"', f'href="/reservation/rs-08-modify-reservation/#{bid}"')
    m += parts[k + 1].count('href="/reservation/rs-08-modify-reservation/"')
    parts[k + 1] = new
t = ''.join(parts)
open(P7, 'w', encoding='utf8', newline='').write(t)
print('RS-07 Modify links given a booking number', m, '; left without:', t.count('href="/reservation/rs-08-modify-reservation/"'))
