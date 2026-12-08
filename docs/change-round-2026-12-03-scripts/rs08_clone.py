"""Item 179: give the 19 bookings shown in RS-07 but missing in RS-08 their own Modify variant.
Clones a template variant of the same kind (Confirmed / Guaranteed / channel), renames ids, fills the
booking's details, price example and night table, adds the :target anchor and CSS rule. Idempotent."""
import os, re, sys, json, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
import bk
ROOT = bk.ROOT
P = os.path.join(ROOT, 'reservation/rs-08-modify-reservation/index.html')
C = os.path.join(ROOT, 'reservation/rs-08-modify-reservation/rs-08-modify-reservation.css')
X = json.load(open(os.path.join(os.path.dirname(__file__), 'lib/rs07_extra.json'), encoding='utf8'))
s = open(P, encoding='utf8', newline='').read()
css = open(C, encoding='utf8', newline='').read()
OTA = {'Booking.com', 'Agoda', 'Expedia', 'MakeMyTrip / Goibibo', 'EaseMyTrip', 'Trip.com'}
RT = {'GDLX': 'Garden Deluxe Room', 'PDLX': 'Pool Deluxe Room', 'DLXS': 'Deluxe Suite', 'PRMS': 'Premium Suite'}
DOW = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']


def variant(bid):
    i = s.find(f'<div class="variant v-{bid}')
    if i < 0:
        return None
    j = s.find('<div class="variant v-', i + 10)
    k = s.find('</div>\n          </div>', i)  # end of last variant fallback
    return s[i:j if j > 0 else k]


def money(p):  # paise -> ₹1,23,456.78
    r, ps = divmod(round(p), 100)
    return bk.money(r) + f'.{ps:02d}'


def date(t):
    d, m = t.split()
    y = 2026 if bk.MON[m] >= 9 else 2027
    return dt.date(y, bk.MON[m], int(d))


def pick(v, label, text):
    fid = re.search(r'for="(f\d+)">%s</label>' % re.escape(label), v).group(1)
    m = re.search(r'(<select[^>]*id="%s">)(.*?)(</select>)' % fid, v, re.S)
    body = m.group(2).replace(' selected', '')
    body, n = re.subn(r'(<option[^>]*?)(>%s)' % re.escape(text), r'\1 selected\2', body, count=1)
    assert n, (label, text)
    return v[:m.start(2)] + body + v[m.end(2):]


def val(v, label, text):
    fid = re.search(r'for="(f\d+)">%s</label>' % re.escape(label), v).group(1)
    return re.sub(r'(id="%s" type="\w+" value=")[^"]*"' % fid, lambda m: m.group(1) + text + '"', v, count=1)


fmax = max(int(x) for x in re.findall(r'id="f(\d+)"', s))
smax = max(int(x) for x in re.findall(r'name="strs(\d+)"', s))
added = []
for bid, b in X.items():
    if f'<div class="variant v-{bid}' in s:
        continue
    ota = b['source'] in OTA
    tpl = 'FK10194' if b['status'] == 'Confirmed' else ('FK10246' if ota else 'FK10014')
    if b['status'] == 'Confirmed' and ota:
        tpl = 'FK10188'
    v = variant(tpl)
    # unique ids
    ids = sorted(set(re.findall(r'\bf(\d{3,4})\b', v)), key=int)
    mp = {}
    for x in ids:
        fmax += 1; mp[x] = fmax
    v = re.sub(r'\bf(\d{3,4})\b', lambda m: 'f%d' % mp[m.group(1)], v)
    for x in sorted(set(re.findall(r'strs(\d{4})', v))):
        smax += 1; v = v.replace('strs' + x, 'strs%04d' % smax)
    v = v.replace(tpl, bid)
    a, d = date(b['arr']), date(b['dep'])
    n = (d - a).days
    hint = (f'{a.day} – {d.day} {bk.MN[d.month]}' if a.month == d.month else f'{a.day} {bk.MN[a.month]} – {d.day} {bk.MN[d.month]}') + f' · 1 × {b["rt"]}'
    v = re.sub(r'(<span class="field__hint">)\d[^<]*(</span>)', lambda m: m.group(1) + hint + m.group(2), v, count=1)
    v = re.sub(r'(rs-18-guest-profile/)gp-\d+\.html("[^>]*><strong>)[^<]*', lambda m: m.group(1) + b['gp'] + m.group(2) + b['guest'], v, count=1)
    v = pick(v, 'Room type', RT[b['rt']])
    v = pick(v, 'Rate plan', b['plan'] + ' ')
    v = pick(v, 'Status', b['status'])
    v = val(v, 'Adults', b['adults'])
    v = val(v, 'Children (11 and under)', b['child'])
    v = val(v, 'Guest', re.sub(r'^(Mr|Mrs|Ms|Dr|Miss) ', '', b['guest']))
    v = val(v, 'Mobile', b['mobile'])
    if b['plan'] in ('CORP', 'AGENT'):
        try:
            v = pick(v, 'Bill to', 'Company')
        except AssertionError:
            pass
    rate = round(bk.num(re.search(r'₹([\d,]+\.\d\d) \+\+', b['head']).group(1)) * 100)
    adv = re.search(r'Advance received\|₹([\d,.]+)', b['head'])
    adv = round(bk.num(adv.group(1)) * 100) if adv else 0
    gst = 0.05 if rate <= 750000 else 0.18
    now_r, new_r = rate * n, rate * (n + 1)
    now_g, new_g = round(now_r * gst), round(new_r * gst)
    d2 = d + dt.timedelta(days=1)
    v = re.sub(r'(<li>Departure <span class="chip">)[^<]*(</span> → <span class="chip chip--new">)[^<]*',
               lambda m: m.group(1) + f'{d.day} {bk.MN[d.month]}' + m.group(2) + f'{d2.day} {bk.MN[d2.month]}', v, count=1)
    v = re.sub(r'(<li>Nights <span class="chip">)\d+(</span> → <span class="chip chip--new">)\d+',
               lambda m: m.group(1) + str(n) + m.group(2) + str(n + 1), v, count=1)
    rows = {'Nights': (str(n), str(n + 1)), 'Room': (money(now_r), money(new_r)), 'GST': (money(now_g), money(new_g)),
            '<strong>Total</strong>': ('<strong>%s</strong>' % money(now_r + now_g), '<strong>%s</strong>' % money(new_r + new_g)),
            'Advance': (money(adv), money(adv))}
    for item, (x1, x2) in rows.items():
        v = re.sub(r'(data-t>%s</td>\s*<td[^>]*>)[^\n]*?(</td>\s*<td[^>]*>)[^\n]*?(</td>)' % re.escape(item),
                   lambda m: m.group(1) + x1 + m.group(2) + x2 + m.group(3), v, count=1)
    # nights of the rate pop-up
    m = re.search(r'(<tbody>)(\s*<tr[^>]*>\s*<td class="dt__td" data-label="Night".*?</tr>)+(\s*</tbody>)', v, re.S)
    if m:
        tr = re.search(r'<tr[^>]*>\s*<td class="dt__td" data-label="Night".*?</tr>', m.group(0), re.S).group(0)
        out = ''
        for k in range(n):
            nd = a + dt.timedelta(days=k)
            t = re.sub(r'(data-label="Night"[^>]*>)[^<]*', lambda q: q.group(1) + f'{DOW[nd.weekday()]} {nd.day} {bk.MN[nd.month]}', tr)
            t = re.sub(r'(data-label="(?:Original|Current) rate"[^>]*>)[^<]*', lambda q: q.group(1) + money(rate), t)
            out += '\n                          ' + t
        v = v[:m.start()] + '<tbody>' + out + m.group(3) + v[m.end():]
    added.append((bid, v))

if added:
    # insert variants before the closing of .variants (after last variant)
    pos = s.find('<div class="variant v-FK10013">')  # right after the default variant
    s = s[:pos] + ''.join(v for _, v in added) + s[pos:]
    # anchors
    anc = ''.join(f'</span><span class="va" id="{bid}">\n            ' for bid, _ in added)
    s = re.sub(r'(<span class="va" id="FK\d{5}">\s*)(?![\s\S]*<span class="va")', lambda m: m.group(1) + anc, s, count=1)
    for bid, _ in added:
        rule = f'#{bid}:target ~ .v-{bid} {{\n  display: block;\n}}\n\n'
        if rule not in css:
            css = css.replace('#FK10006:target ~ .v-FK10006 {', rule + '#FK10006:target ~ .v-FK10006 {', 1)
    open(P, 'w', encoding='utf8', newline='').write(s)
    open(C, 'w', encoding='utf8', newline='').write(css)
print('variants added', len(added), [b for b, _ in added])
