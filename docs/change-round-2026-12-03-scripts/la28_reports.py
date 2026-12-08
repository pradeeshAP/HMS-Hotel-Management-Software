"""Items 23, 28, 29, 30 (Laundry reports) and the last production / machine leftovers.
- New reports LA-R10 Staff uniform washing cost (booked to HR), LA-R11 House linen process – department-wise cost,
  LA-R12 Total laundry cost by head (sort option) – cloned from LA-R09; costs from the LAS-03 cost prices.
- LA-R05 gets a cost column (item and department); LAS-03 cost list gets hand towel, face towel, bath mat, kitchen duster.
- LA-11: Machines tab and Machine filter removed; new report rows; House linen / Staff uniforms / Cost tabs.
- LA-01: three-step guest laundry (received -> ready -> delivered & billed), no production board.
Idempotent: pages are rebuilt from LA-R09 every run; other edits check before changing."""
import os, re, sys, shutil
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import ROOT, rd, wr


def inr(n, dec=True):
    n = int(round(n))
    s = str(abs(n))
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:]); head = head[:-2]
        if head:
            parts.insert(0, head)
        s = ','.join(parts) + ',' + tail
    return ('-' if n < 0 else '') + '₹' + s + ('.00' if dec else '')


def num(n):
    return inr(n, False)[1:]


SVG = '<svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#%s"/></svg>'

# ---------------------------------------------------------------- data (1–21 Oct 2026, closed days)
RATE = {'Bed sheet king': (40, 100), 'Bed sheet single': (30, 80), 'Duvet cover': (45, 110), 'Pillow case': (10, 25),
        'Bath towel': (20, 45), 'Hand towel': (12, 30), 'Face towel': (8, 20), 'Bath mat': (15, 35), 'Bathrobe': (45, 120),
        'Table cloth': (35, 90), 'Napkin': (6, 15), 'Chair cover': (25, 60), 'Pool towel': (20, 45), 'Kitchen duster': (5, 12),
        'Housekeeping tunic': (25, 70), 'Front office saree': (60, 150), 'Front office blazer': (80, 250), 'Chef coat': (30, 80),
        'F&amp;B shirt': (25, 70), 'Engineering coverall': (35, 90)}
# uniforms: (item, department, pieces, where)  where: 'in' in-house, 'out' Kochi Dry Cleaners
UNI = [('Housekeeping tunic', 'Housekeeping', 420, 'in'), ('Chef coat', 'Kitchen', 300, 'in'), ('F&amp;B shirt', 'F&amp;B service', 360, 'in'),
       ('Engineering coverall', 'Engineering', 96, 'in'), ('Front office saree', 'Front office', 24, 'out'), ('Front office blazer', 'Front office', 12, 'out')]
# house linen by department: dept -> [(item, pieces, where)]
LIN = [('Rooms (floor pantries)', 'Housekeeping', [('Bed sheet king', 1890, 'in'), ('Bed sheet single', 450, 'in'), ('Duvet cover', 585, 'in'),
                                                   ('Pillow case', 3780, 'in'), ('Bath towel', 2655, 'in'), ('Bathrobe', 248, 'in')]),
       ('Travancore Restaurant', 'F&amp;B', [('Table cloth', 300, 'in'), ('Napkin', 1500, 'in')]),
       ('Banquets – Periyar, Meenachil', 'Banquets', [('Table cloth', 240, 'in'), ('Napkin', 1200, 'in'), ('Chair cover', 96, 'out')]),
       ('Pool', 'Recreation', [('Pool towel', 540, 'in')])]


def cost(item, pcs, where):
    return pcs * RATE[item][0 if where == 'in' else 1]


uni_in = sum(cost(i, p, w) for i, d, p, w in UNI if w == 'in')
uni_out = sum(cost(i, p, w) for i, d, p, w in UNI if w == 'out')
lin = [(d, ch, sum(cost(i, p, w) for i, p, w in it if w == 'in'), sum(cost(i, p, w) for i, p, w in it if w == 'out'), sum(p for i, p, w in it), it) for d, ch, it in LIN]
GUEST_IN, GUEST_OUT, FO_IN = 37440, 5160, 6300
HEADS = [('House linen – rooms', 'Housekeeping', lin[0][2], lin[0][3]),
         ('F&amp;B linen – restaurant', 'F&amp;B', lin[1][2], lin[1][3]),
         ('Banquet linen', 'Banquets', lin[2][2], lin[2][3]),
         ('Pool towels', 'Recreation', lin[3][2], lin[3][3]),
         ('Staff uniforms', 'HR – staff welfare', uni_in, uni_out),
         ('Guest laundry (washing cost)', 'Rooms – cost of guest laundry sales', GUEST_IN, GUEST_OUT),
         ('Front office – lobby and bell desk linen', 'Front office', FO_IN, 0)]
H_IN = sum(h[2] for h in HEADS); H_OUT = sum(h[3] for h in HEADS); H_TOT = H_IN + H_OUT
ACT_IN = 336960   # LA-R09 in-house plant cost for the same days

# ---------------------------------------------------------------- page builder
T = rd('laundry/la-r09-cost-per-kg/index.html')
TCSS = rd('laundry/la-r09-cost-per-kg/la-r09-cost-per-kg.css')


def field(rid, i, label, opts):
    return ('<div class="field" data-fw="m"><label class="field__label" for="rf-%s-%d">%s</label><select class="field__input field__input--select" id="rf-%s-%d" name="f%d">%s</select></div>\n'
            % (rid, i, label, rid, i, i, ''.join('<option>%s</option>' % o for o in opts)))


def page(slug, code, title, sum_html, body, foot, extra_filters, run_meta):
    s = T
    rid = code.lower()
    s = s.replace('la-r09-cost-per-kg', slug).replace('LA-R09', code).replace('rf-la-r09', 'rf-' + rid).replace('Cost per kg', title)
    a = s.find('<ul class="o3-sum'); b = s.find('</article>', a)
    s = s[:a] + sum_html + body + '<p class="o3-foot">%s</p>\n          ' % foot + s[b:]
    s = re.sub(r'(<div class="paper__meta"><strong>[^<]*</strong><br>)[^<]*', lambda m: m.group(1) + run_meta, s, count=1)
    # filters: From / To + extras
    k = s.find('id="rf-%s-1"' % rid); k = s.find('</div>', k) + 6
    s = s[:k] + '\n' + ''.join(field(rid, n + 2, l, o) for n, (l, o) in enumerate(extra_filters)) + s[k:]
    d = os.path.join(ROOT, 'laundry', slug)
    os.makedirs(d, exist_ok=True)
    wr('laundry/%s/index.html' % slug, s)
    css = TCSS.replace('la-r09-cost-per-kg', slug).replace('LA-R09 Cost per kg', '%s %s' % (code, title))
    css += ('\n/* bars of the cost reports */\n.lr-bar{display:block;height:8px;min-width:60px;border-radius:999px;background:color-mix(in srgb,var(--em-600) 12%,#fff);overflow:hidden}\n'
            '.lr-bar i{display:block;height:100%;border-radius:999px;background:var(--em-600)}\n.o3 .lr-tot td{font-weight:700;border-top:1.5px solid var(--ink-3)}\n')
    wr('laundry/%s/%s.css' % (slug, slug), css)


def table(cap, heads, rows, right=()):
    th = ''.join('<th%s>%s</th>' % (' class="dt__th--right"' if n in right else '', h) for n, h in enumerate(heads))
    trs = ''
    for r in rows:
        cls = ''
        if r and r[0] == '__tot':
            cls, r = ' class="lr-tot"', r[1:]
        trs += '<tr%s>' % cls + ''.join('<td data-label="%s"%s%s>%s</td>' % (re.sub('<[^>]+>', '', heads[n]), ' data-t' if n == 0 else ' data-w2', ' class="num dt__td--right"' if n in right else '', c)
                                         for n, c in enumerate(r)) + '</tr>'
    return '<h2>%s</h2><table data-mc><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (cap, th, trs)


def summ(items):
    return '<ul class="o3-sum rp-sum" style="grid-template-columns:repeat(%d,minmax(0,1fr))">%s</ul>\n            ' % (len(items), ''.join('<li><b>%s</b>%s</li>' % x for x in items))


def bar(p):
    return '<span class="lr-bar" title="%.1f %%"><i style="width:%.1f%%"></i></span>' % (p, p)


META = 'October 2026 · 1–21 Oct (closed days)<br>Run by Anita Mohan, 22 Oct 2026 09:44'

# ---- LA-R10 staff uniform washing cost
rows, depts = [], {}
for i, d, p, w in UNI:
    c = cost(i, p, w)
    rows.append([i, d, num(p), 'In-house laundry' if w == 'in' else 'Outside – Kochi Dry Cleaners', inr(RATE[i][0 if w == 'in' else 1]), inr(c)])
    depts.setdefault(d, [0, 0, 0]); depts[d][0] += p; depts[d][1 if w == 'in' else 2] += c
U_TOT = uni_in + uni_out
rows.append(['__tot', 'Total', '', num(sum(p for *_, p, w in [(0, 0, u[2], u[3]) for u in UNI])), '', '', inr(U_TOT)])
b1 = table('By uniform item', ['Item', 'Department', 'Pieces', 'Done at', 'Cost / piece', 'Cost'], rows, right=(2, 4, 5))
drows = [[d, num(v[0]), inr(v[1]), inr(v[2]), inr(v[1] + v[2]), bar((v[1] + v[2]) * 100 / U_TOT)] for d, v in sorted(depts.items(), key=lambda x: -(x[1][1] + x[1][2]))]
drows.append(['__tot', 'Total', num(sum(v[0] for v in depts.values())), inr(uni_in), inr(uni_out), inr(U_TOT), ''])
b2 = table('By department – booked to HR', ['Department', 'Pieces', 'In-house', 'Outside', 'Total', 'Share'], drows, right=(1, 2, 3, 4))
b3 = table('Posting', ['Account', 'Cost centre', 'Amount'], [['Staff welfare – uniform washing (HR &amp; Payroll)', 'HR', inr(U_TOT)]], right=(2,))
page('la-r10-staff-uniform-washing-cost', 'LA-R10', 'Staff uniform washing cost',
     summ([(num(sum(u[2] for u in UNI)), 'uniform pieces washed'), (inr(uni_in), 'in-house laundry'), (inr(uni_out), 'outside (dry cleaning)'), (inr(U_TOT), 'booked to HR')]),
     b1 + b2 + b3,
     'Cost per piece from the cost prices in Laundry Setup (LAS-03). Uniforms are sent through Laundry Management (LA-12, Staff unit). The whole cost is booked to HR – staff welfare, not to the departments.',
     [('Department', ['All departments', 'Housekeeping', 'Kitchen', 'F&amp;B service', 'Engineering', 'Front office']), ('Done at', ['In-house and outside', 'In-house laundry', 'Outside'])], META)

# ---- LA-R11 house linen process – department-wise cost
irows = []
L_IN = sum(x[2] for x in lin); L_OUT = sum(x[3] for x in lin); L_TOT = L_IN + L_OUT; L_PCS = sum(x[4] for x in lin)
drows = [[d, ch, num(pcs), inr(ci), inr(co), inr(ci + co), bar((ci + co) * 100 / L_TOT)] for d, ch, ci, co, pcs, it in sorted(lin, key=lambda x: -(x[2] + x[3]))]
drows.append(['__tot', 'Total', '', num(L_PCS), inr(L_IN), inr(L_OUT), inr(L_TOT), ''])
b1 = table('By department', ['Department', 'Charged to', 'Pieces', 'In-house', 'Outside', 'Total', 'Share'], drows, right=(2, 3, 4, 5))
for d, ch, ci, co, pcs, it in lin:
    for i, p, w in it:
        irows.append([i, d, num(p), 'In-house' if w == 'in' else 'Outside – Sparkle Linen', inr(RATE[i][0 if w == 'in' else 1]), inr(cost(i, p, w))])
b2 = table('By item and department', ['Item', 'Department', 'Pieces', 'Done at', 'Cost / piece', 'Cost'], irows, right=(2, 4, 5))
page('la-r11-house-linen-process-cost', 'LA-R11', 'House linen process – department cost',
     summ([(num(L_PCS), 'pieces processed'), (str(len(lin)), 'departments'), (inr(L_IN), 'in-house'), (inr(L_OUT), 'outside'), (inr(L_TOT), 'total cost')]),
     b1 + b2,
     'Pieces from House Linen Exchange (LA-06) and the send orders of Laundry Management (LA-12); cost per piece from Laundry Setup (LAS-03). Each department is charged its own linen cost.',
     [('Department', ['All departments'] + [x[0] for x in lin]), ('Item', ['All items'] + sorted({i for _, _, it in LIN for i, p, w in it}))], META)

# ---- LA-R12 total laundry cost by head
hrows = [[h, ch, inr(ci), inr(co), inr(ci + co), '%.1f %%' % ((ci + co) * 100 / H_TOT), bar((ci + co) * 100 / H_TOT)] for h, ch, ci, co in sorted(HEADS, key=lambda x: -(x[2] + x[3]))]
hrows.append(['__tot', 'Total', '', inr(H_IN), inr(H_OUT), inr(H_TOT), '100 %', ''])
b1 = table('By head – sorted by total cost, high to low', ['Head', 'Charged to', 'In-house', 'Outside', 'Total', 'Share', ''], hrows, right=(2, 3, 4, 5))
WL = [('Chemicals (Stores issues)', 38880), ('Water (meter)', 22680), ('Electricity (sub-meter)', 51840), ('Steam / LPG', 29160), ('Labour – laundry team', 194400)]
wrows = [[n, inr(a), '%d %%' % round(a * 100 / ACT_IN)] for n, a in WL] + [['__tot', 'Actual in-house cost (LA-R09)', inr(ACT_IN), '100 %']]
b2 = table('Washing cost – what the in-house laundry actually cost', ['Cost line', 'Amount', 'Share'], wrows, right=(1, 2))
var = H_IN - ACT_IN
page('la-r12-laundry-cost-by-head', 'LA-R12', 'Total laundry cost by head',
     summ([(inr(H_TOT), 'total laundry cost'), (inr(H_IN), 'in-house at cost price'), (inr(H_OUT), 'outside laundries'), (inr(ACT_IN), 'actual washing cost')]),
     b1 + b2,
     'Heads: house linen, F&amp;B and banquet linen, pool, staff uniforms (HR), guest laundry and front office. In-house work at the LAS-03 cost prices is %s; the actual washing cost of the same days (LA-R09) is %s – %s (%.1f %%) %s the cost prices. Change the order with <b>Sort by</b> in the filters or by clicking a column title.'
     % (inr(H_IN), inr(ACT_IN), inr(abs(var)), abs(var) * 100 / ACT_IN, 'below' if var > 0 else 'above'),
     [('Head', ['All heads'] + [h[0] for h in HEADS]), ('Sort by', ['Total cost – high to low', 'Total cost – low to high', 'Head A–Z', 'In-house cost', 'Outside cost', 'Charged to']),
      ('Done at', ['In-house and outside', 'In-house laundry', 'Outside'])], META)
print('R10', inr(U_TOT), 'R11', inr(L_TOT), 'R12', inr(H_TOT), 'variance', var)

# ---------------------------------------------------------------- LA-R05 cost column
P = 'laundry/la-r05-house-linen-processed/index.html'
s = rd(P)
if 'data-cost5' not in s:
    def item_row(m):
        r = m.group(0)
        name = re.search(r'<td[^>]*>([^<]*)</td>', r).group(1)
        out = re.findall(r'<td[^>]*>([^<]*)</td>', r)[3]
        c = int(out) * RATE[name][0]
        return r.replace('</tr>', '<td data-label="Cost" class="num dt__td--right">%s</td></tr>' % inr(c))
    a = s.find('<h2>By item</h2>'); b = s.find('</table>', a)
    blk = s[a:b].replace('<th>Owed</th></tr>', '<th>Owed</th><th class="dt__th--right">Cost</th></tr>')
    blk = re.sub(r'<tr><td[^>]*>[^<]*</td>.*?</tr>', item_row, blk[blk.find('<tbody>'):], flags=re.S)
    blk = s[a:b][:s[a:b].find('<tbody>')].replace('<th>Owed</th></tr>', '<th>Owed</th><th class="dt__th--right">Cost</th></tr>') + blk
    items = re.findall(r'<tr><td[^>]*>([^<]*)</td>(?:<td[^>]*>[^<]*</td>){2}<td[^>]*>(\d+)</td>', s[a:b])
    s = s[:a] + blk + s[b:]
    DEP = {'Rooms (floor pantries)': ['Bed sheet king', 'Bed sheet single', 'Duvet cover', 'Pillow case', 'Bath towel', 'Hand towel', 'Face towel', 'Bath mat', 'Bathrobe'],
           'Travancore Restaurant': ['Table cloth', 'Napkin'], 'Kitchen': ['Chef coat', 'Kitchen duster'], 'Pool': ['Pool towel']}
    ic = {n: int(o) * RATE[n][0] for n, o in items}
    a = s.find('<h2>By department</h2>'); b = s.find('</table>', a)
    blk = s[a:b].replace('<th>Clean out</th></tr>', '<th>Clean out</th><th class="dt__th--right">Cost</th><th class="dt__th--right">Charged to</th></tr>')
    CH = {'Rooms (floor pantries)': 'Housekeeping', 'Travancore Restaurant': 'F&amp;B', 'Kitchen': 'Kitchen', 'Pool': 'Recreation'}
    def dep_row(m):
        r = m.group(0); d = re.search(r'<td[^>]*>([^<]*)</td>', r).group(1)
        return r.replace('</tr>', '<td data-label="Cost" class="num dt__td--right">%s</td><td data-label="Charged to">%s</td></tr>' % (inr(sum(ic[i] for i in DEP[d])), CH[d]))
    blk = blk[:blk.find('<tbody>')] + re.sub(r'<tr><td[^>]*>[^<]*</td>.*?</tr>', dep_row, blk[blk.find('<tbody>'):], flags=re.S)
    s = s[:a] + blk + s[b:]
    tot = sum(ic.values())
    s = s.replace('style="grid-template-columns:repeat(4,minmax(0,1fr))"><li><b>889</b>', 'style="grid-template-columns:repeat(5,minmax(0,1fr))"><li><b>889</b>', 1)
    s = s.replace('kg washed in house</li></ul>', 'kg washed in house</li><li><b>%s</b>cost at cost price</li></ul>' % inr(tot), 1)
    s = s.replace('From House Linen Exchange (LA-06) and Washing Batches (LA-07).',
                  'From House Linen Exchange (LA-06) and Laundry Management (LA-12). Cost = clean pieces × the in-house cost price of Laundry Setup (LAS-03); the month by department is in LA-R11.')
    s = s.replace('<article class="paper" data-code="LA-R05">', '<article class="paper" data-code="LA-R05" data-cost5>', 1)
    wr(P, s)
    print('R05 cost', inr(tot))

# ---------------------------------------------------------------- LAS-03 four more cost rows
P = 'laundry-setup/las-03-items-and-price-list/index.html'
s = rd(P)
if '<strong>Hand towel</strong>' not in s:
    add = [('Hand towel', 'Hotel unit · rooms', 12, 30), ('Face towel', 'Hotel unit · rooms', 8, 20), ('Bath mat', 'Hotel unit · rooms', 15, 35), ('Kitchen duster', 'Hotel unit · kitchen', 5, 12)]
    rows = ''.join('<tr><td class="dt__td" data-label="Item"><strong>%s</strong></td><td class="dt__td" data-label="Used by">%s</td>'
                   '<td class="dt__td dt__td--right num" data-label="Cost in-house">₹%d.00</td><td class="dt__td dt__td--right num" data-label="Cost outside">₹%d.00</td>'
                   '<td class="dt__td" data-label="Done at">In-house laundry</td><td class="dt__td" data-a><a class="btn btn--sm" href="#las-cost-edit">Edit</a></td></tr>' % c for c in add)
    k = s.find('<strong>Table cloth</strong>'); k = s.rfind('<tr', 0, k)
    s = s[:k] + rows + s[k:]
    wr(P, s)
    print('LAS-03 4 cost rows added')

# ---------------------------------------------------------------- LA-11 report library
P = 'laundry/la-11-laundry-reports/index.html'
s = rd(P)
if 'LA-R12-tile' not in s:
    tpl = re.search(r'<article class="rep-row" data-code="LA-R09-tile">.*?</article>', s, re.S).group(0)
    def tile(code, slug, name):
        return (tpl.replace('LA-R09', code).replace('/laundry/la-r09-cost-per-kg/', '/laundry/%s/' % slug)
                .replace('>Cost per kg<', '>%s<' % name))
    R = {k: re.search(r'<article class="rep-row" data-code="%s-tile">.*?</article>' % k, s, re.S).group(0) for k in ('LA-R01', 'LA-R02', 'LA-R03', 'LA-R04', 'LA-R05', 'LA-R06', 'LA-R09')}
    R['LA-R10'] = tile('LA-R10', 'la-r10-staff-uniform-washing-cost', 'Staff uniform washing cost')
    R['LA-R11'] = tile('LA-R11', 'la-r11-house-linen-process-cost', 'House linen process – department cost')
    R['LA-R12'] = tile('LA-R12', 'la-r12-laundry-cost-by-head', 'Total laundry cost by head')
    TABS = [('All reports', ['LA-R01', 'LA-R02', 'LA-R03', 'LA-R04', 'LA-R05', 'LA-R06', 'LA-R09', 'LA-R10', 'LA-R11', 'LA-R12']),
            ('Guest laundry', ['LA-R01', 'LA-R02', 'LA-R03']), ('Quality', ['LA-R04']), ('House linen', ['LA-R05', 'LA-R11']),
            ('Vendors', ['LA-R06']), ('Staff uniforms', ['LA-R10']), ('Cost', ['LA-R09', 'LA-R10', 'LA-R11', 'LA-R12'])]
    ind = '              '
    radios = ''.join('            <input type="radio" name="rp" id="rp-%d"%s aria-label="%s">\n' % (n + 1, ' checked' if n == 0 else '', t) for n, (t, _) in enumerate(TABS))
    labels = ''.join('%s<label for="rp-%d">%s<span class="stabs__n">%d</span></label>\n' % (ind, n + 1, t, len(c)) for n, (t, c) in enumerate(TABS))
    panels = ''.join('%s<section class="stabs__panel" aria-label="%s">\n%s  <div class="rep-list" role="list">\n%s%s  </div>\n%s</section>\n'
                     % (ind, t, ind, ''.join('%s    %s\n' % (ind, R[c]) for c in cs), ind, ind) for t, cs in TABS)
    new = ('<div class="stabs rep-tabs">\n' + radios + '            <div class="stabs__list" role="tablist">\n' + labels + '              </div>\n'
           '            <div class="stabs__panels">\n' + panels + '              </div>\n          </div>')
    a = s.find('<div class="stabs rep-tabs">'); b = s.find('<div class="modal modal--sm" id="flow-filter"', a)
    b = s.rfind('</div>', a, b) + 6
    s = s[:a] + new + s[b:]
    s = re.sub(r'<label class="hf-f"><span class="hf-f__l">Machine</span><select class="hf-f__c" name="machine">.*?</select>.*?</label>', '', s, count=1, flags=re.S)
    wr(P, s)
    print('LA-11 tabs rebuilt; machine left:', s.lower().count('machine'))

# ---------------------------------------------------------------- LA-R04, LA-03 text
P = 'laundry/la-r04-rewash-and-damage/index.html'
s = rd(P); o = s
s = s.replace('order back to Washing on the production board', 'order back to washing (status stays Laundry received)')
if s != o: wr(P, s)
P = 'laundry/la-03-guest-laundry-order/index.html'
s = rd(P); o = s
s = s.replace('the production board shows it as On hold.', 'the order list shows it as On hold.')
if s != o: wr(P, s)

# ---------------------------------------------------------------- LA-01 dashboard: three steps, no production board
P = 'laundry/la-01-laundry-dashboard/index.html'
s = rd(P)
if 'data-flow3' not in s:
    REC, RDY, DLV, DEP, CLM = 12, 4, 7, 2, 2
    s = re.sub(r'<a class="btn " href="/laundry/la-02-guest-laundry-orders/" data-leads-to="LA-04">(?:<svg.*?</svg>)?Production board</a>\s*', '', s, flags=re.S)
    s = s.replace('<p class="hkh__lead"><b>18</b> guest orders are open.', '<p class="hkh__lead"><b>%d</b> guest orders are open – %d being washed, %d ready to deliver.' % (REC + RDY, REC, RDY), 1)
    tot = REC + RDY + DLV
    p1, p2 = REC * 100 / tot, (REC + RDY) * 100 / tot
    s = re.sub(r'<div class="lad-ring" style="[^"]*" role="img" aria-label="[^"]*"><span><b class="num">18</b>open orders</span></div>',
               '<div class="lad-ring" style="background:conic-gradient(#2b6cb0 0%% %.2f%%, #2f855a %.2f%% %.2f%%, #0f766e %.2f%% 100%%)" role="img" aria-label="%d orders today by status"><span><b class="num">%d</b>open orders</span></div>'
               % (p1, p1, p2, p2, tot, REC + RDY), s, count=1)
    leg = ('<ul class="lad-leg"><li><a href="/laundry/la-02-guest-laundry-orders/#v-recv" data-leads-to="LA-02"><i style="--c:#2b6cb0"></i>Laundry received<b class="num">%d</b></a></li>'
           '<li><a href="/laundry/la-02-guest-laundry-orders/#v-ready" data-leads-to="LA-02"><i style="--c:#2f855a"></i>Ready<b class="num">%d</b></a></li>'
           '<li><a href="/laundry/la-02-guest-laundry-orders/#v-dlv" data-leads-to="LA-02"><i style="--c:#0f766e"></i>Delivered &amp; billed<b class="num">%d</b></a></li></ul>') % (REC, RDY, DLV)
    s = re.sub(r'<ul class="lad-leg">.*?</ul>', leg, s, count=1, flags=re.S)
    ic = lambda n: '<span class="lad-st__i">' + SVG.replace('16', '18') % n + '</span>'
    flow = ('<nav class="lad-flow" aria-label="Today\'s orders by status" data-flow3>'
            '<a class="lad-st lo--recv" href="/laundry/la-02-guest-laundry-orders/#v-recv" data-leads-to="LA-02">%s<span class="lad-st__k">1 · Laundry received</span><b class="num">%d</b><small>being washed and pressed</small></a>'
            '<a class="lad-st lo--ready" href="/laundry/la-02-guest-laundry-orders/#v-ready" data-leads-to="LA-02">%s<span class="lad-st__k">2 · Ready</span><b class="num">%d</b><small>laundry associate told to collect</small></a>'
            '<a class="lad-st lo--billed" href="/laundry/la-02-guest-laundry-orders/#v-dlv" data-leads-to="LA-02">%s<span class="lad-st__k">3 · Delivered &amp; billed</span><b class="num">%d</b><small>posted to the guest folio</small></a>'
            '<a class="lad-st lo--pick" href="/laundry/la-02-guest-laundry-orders/#v-dep" data-leads-to="LA-02">%s<span class="lad-st__k">Departing today</span><b class="num">%d</b><small>guests leaving with laundry open</small></a>'
            '<a class="lad-st lo--late" href="/laundry/la-02-guest-laundry-orders/#v-claim" data-leads-to="LA-02">%s<span class="lad-st__k">Damage claims</span><b class="num">%d</b><small>open, waiting for a decision</small></a></nav>'
            ) % (ic('inbox'), REC, ic('check'), RDY, ic('receipt'), DLV, ic('clock'), DEP, ic('alert'), CLM)
    s = re.sub(r'<nav class="lad-flow" aria-label="Today\'s orders by status">.*?</nav>', lambda m: flow, s, count=1, flags=re.S)
    s = re.sub(r'<span class="pill hk-pill lo--proc">In process[^<]*</span>', '<span class="pill hk-pill lo--recv">Laundry received</span>', s)
    s = s.replace('<span class="pill hk-pill lo--recv">Received</span>', '<span class="pill hk-pill lo--recv">Laundry received</span>')
    s = s.replace('href="/laundry/la-02-guest-laundry-orders/#v-due"', 'href="/laundry/la-02-guest-laundry-orders/#v-open"')
    s = re.sub(r'<a class="la-card lad-fig" href="/laundry/la-02-guest-laundry-orders/" data-leads-to="LA-05">.*?</a>',
               lambda m: ('<a class="la-card lad-fig" href="/laundry/la-02-guest-laundry-orders/#v-ready" data-leads-to="LA-02">'
                          '<span class="lad-fig__i lo--ready">' + SVG.replace('16', '20') % 'check' + '</span>'
                          '<span class="lad-fig__t"><span>Ready to deliver</span><b class="num">%d</b><small>the laundry associate collects, bills to the guest folio and delivers</small></span></a>' % RDY), s, count=1, flags=re.S)
    wr(P, s)
    c = rd('laundry/la-01-laundry-dashboard/la-01-laundry-dashboard.css')
    c = c.replace('.lad-flow {\n  display: grid;\n  grid-template-columns: repeat(6, minmax(0, 1fr));', '.lad-flow {\n  display: grid;\n  grid-template-columns: repeat(5, minmax(0, 1fr));')
    wr('laundry/la-01-laundry-dashboard/la-01-laundry-dashboard.css', c)
    print('LA-01 updated; production left:', len(re.findall(r'[Pp]roduction board', s)))

# pills with an icon inside (second pass, safe to repeat)
P = 'laundry/la-01-laundry-dashboard/index.html'
s = rd(P); o = s
s = re.sub(r'<span class="pill hk-pill lo--proc">(<svg.*?</svg>)?In process[^<]*</span>', lambda m: '<span class="pill hk-pill lo--recv">%sLaundry received</span>' % (m.group(1) or ''), s, flags=re.S)
s = re.sub(r'<span class="pill hk-pill lo--recv">(<svg.*?</svg>)?Received</span>', lambda m: '<span class="pill hk-pill lo--recv">%sLaundry received</span>' % (m.group(1) or ''), s, flags=re.S)
if s != o:
    wr(P, s)
print('LA-01 pills left:', s.count('In process'))
