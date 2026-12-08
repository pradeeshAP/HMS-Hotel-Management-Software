"""Linen items 33, 34, 35 (LN-03 Pantry issue, LN-O01 pantry slip, LN-R05 pantry issues report are retired in retire_batch2.py).
33  Linen & Amenities is renamed Housekeeping Inventory (titles, breadcrumbs, text; the menu label in the menu pass).
34  LN-01 shows the linen circulation flow: Purchase -> Central Store -> HK Store -> Issue to rooms -> Used linen -> Laundry
    -> Clean linen received -> HK Store -> Reissue to rooms.
35  Pantries are not stocked or segregated: one common stock, no pantry par, no issue limit; what goes to the laundry each
    day is reflected in the stock (LN-01 tile, LN-02 banner).
Idempotent."""
import os, re, sys, glob
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import ROOT, rd, wr, span

SVG = '<svg class="icon" width="18" height="18" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#%s"/></svg>'

# ---------------------------------------------------------------- 33 rename inside the two folders
for f in glob.glob(os.path.join(ROOT, 'linen-and-amenities', '*', '*.html')) + glob.glob(os.path.join(ROOT, 'linen-and-amenities-setup', '*', '*.html')):
    rel = os.path.relpath(f, ROOT).replace(os.sep, '/')
    if any(x in rel for x in ('ln-03-', 'ln-o01-', 'ln-r05-')):
        continue
    s = rd(rel); o = s
    s = re.sub(r'(?<![-/\w])Linen &amp; Amenities Setup', 'Housekeeping Inventory Setup', s)
    s = re.sub(r'(?<![-/\w])Linen &amp; Amenities', 'Housekeeping Inventory', s)
    s = re.sub(r'(?<![-/\w])Linen & Amenities', 'Housekeeping Inventory', s)
    s = re.sub(r'(<span class="hkh__kick">)Linen &amp; amenities', r'\1Housekeeping inventory', s)
    if s != o:
        wr(rel, s)

# ---------------------------------------------------------------- 34 + 35 LN-01
P = 'linen-and-amenities/ln-01-linen-and-amenities-dashboard/index.html'
s = rd(P); o = s
s = s.replace('all <b>5</b> pantries wait for the morning issue', '<b>889</b> soiled pieces went to the laundry today and are shown in the stock') \
     .replace('all  <b>5</b> pantries wait for the morning issue', '<b>889</b> soiled pieces went to the laundry today and are shown in the stock')
s = re.sub(r'all\s*<b>5</b>\s*pantries wait for the morning issue', '<b>889</b> soiled pieces went to the laundry today and are shown in the stock', s)
s = re.sub(r'<a class="lnd-t ls--pend" href="/linen-and-amenities/ln-03-pantry-par-issue/" data-leads-to="LN-03">(<span class="lnd-t__i">.*?</span>)<span class="lnd-t__k">Pantries below par</span><b class="num">5 of 5</b><small>[^<]*</small></a>',
           r'<a class="lnd-t ls--pend" href="/laundry/la-06-house-linen-exchange/" data-leads-to="LA-06">\1<span class="lnd-t__k">Sent to laundry today</span><b class="num">889 pcs</b><small>soiled linen moved from rooms to the laundry – 883 clean back to the HK store</small></a>', s, flags=re.S)
s = s.replace('rooms 1,296 · pantries 772 · laundry 890', 'rooms 1,296 · HK store and floor pantries 772 · laundry 890')
if 'ln-flow' not in s:
    steps = [('cart', 'Purchase', 'PR / PO'), ('box', 'Central store', 'Stores receive'), ('home', 'HK store', 'linen room + floor pantries'), ('bed', 'Issue to rooms', 'no pantry limit'),
             ('refresh', 'Used linen', 'collected from rooms'), ('droplet', 'Laundry', 'washed, counted'), ('check', 'Clean linen received', 'back in stock'), ('home', 'HK store', 'one common stock'), ('bed', 'Reissue to rooms', 'next change')]
    icons = set(re.findall(r'id="([a-z0-9-]+)"', rd('assets/icons/sprite.svg')))
    lis = ''.join('<li><span class="ln-flow__i">%s</span><b>%s</b><small>%s</small></li>' % (SVG % (ic if ic in icons else 'check'), t, d) for ic, t, d in steps)
    flow = ('<section class="la-card ln-flow-card" data-code="LN-01-flow" aria-labelledby="ln-flow-t"><h3 class="la-card__t" id="ln-flow-t">Linen inventory and circulation <small>one common stock – the HK store and the floor pantries are not counted separately</small></h3>'
            '<ol class="ln-flow">' + lis + '</ol></section>')
    k = s.find('<nav class="lnd-')
    if k < 0:
        k = s.find('</section>', s.find('<section class="hkh')) + len('</section>')
    s = s[:k] + flow + s[k:]
if s != o:
    wr(P, s); print('LN-01 updated; pantry tile left', s.count('Pantries below par'))
c = rd('linen-and-amenities/ln-01-linen-and-amenities-dashboard/ln-01-linen-and-amenities-dashboard.css')
if '.ln-flow' not in c:
    c += ('\n/* 2026-12-06 – linen circulation flow */\n.ln-flow-card{margin:0 0 16px}\n'
          '.ln-flow{list-style:none;margin:8px 0 0;padding:0;display:grid;grid-template-columns:repeat(9,minmax(0,1fr));gap:6px;counter-reset:f}\n'
          '.ln-flow li{position:relative;display:grid;justify-items:center;text-align:center;gap:4px;padding:10px 6px;border:1px solid var(--line);border-radius:12px;background:#fff;font-size:12px}\n'
          '.ln-flow li:not(:last-child)::after{content:"";position:absolute;right:-6px;top:50%;width:6px;height:1px;background:var(--ink-3)}\n'
          '.ln-flow b{font-size:12.5px;line-height:1.25}\n.ln-flow small{color:var(--ink-3);font-size:11px;line-height:1.3}\n'
          '.ln-flow__i{display:grid;place-items:center;width:32px;height:32px;border-radius:50%;background:color-mix(in srgb,var(--em-600) 10%,#fff);color:var(--em-600)}\n'
          '@media (max-width:1024px){.ln-flow{grid-template-columns:repeat(3,minmax(0,1fr))}.ln-flow li::after{display:none}}\n'
          '@media (max-width:420px){.ln-flow{grid-template-columns:repeat(2,minmax(0,1fr))}}\n')
    wr('linen-and-amenities/ln-01-linen-and-amenities-dashboard/ln-01-linen-and-amenities-dashboard.css', c)

# ---------------------------------------------------------------- 35 LN-02 stock by location
P = 'linen-and-amenities/ln-02-stock-by-location/index.html'
s = rd(P); o = s
for n in range(1, 6):
    s = s.replace('<option>Pantry – floor %d</option>' % n, '' if n > 1 else '<option>Floor pantries (common)</option>')
s = s.replace('<th scope="col" class="dt__th--right">Pantries</th>', '<th scope="col" class="dt__th--right">Floor pantries</th>')
s = s.replace('data-label="Pantries"', 'data-label="Floor pantries"')
if 'ln02-laundry' not in s:
    k = s.find('<div class="pgw">')
    if k < 0:
        k = s.find('<table')
    s = s[:k] + ('<div class="fd-banner fd-banner--info ln02-laundry"><div class="fd-banner__t"><strong>One common stock</strong>The floor pantries are not stocked or limited separately – '
                 'they are part of the HK store count. What went to the laundry today (889 soiled, 883 clean back, House Linen Exchange <a class="fd-link" href="/laundry/la-06-house-linen-exchange/" data-leads-to="LA-06">LA-06</a>) '
                 'is already in the Laundry soiled / Laundry clean columns.</div></div>') + s[k:]
if s != o:
    wr(P, s); print('LN-02 pantry floors left', len(re.findall(r'Pantry – floor \d', s)))

# ---------------------------------------------------------------- LN-04 / LN-06 / LN-R01
for P, reps in [('linen-and-amenities/ln-04-amenity-issues/index.html', [(r'Pantry Pantry – floor \d(?: \(suites\))?', 'Floor pantries (common)'), (r'Issue amenities to an attendant, a pantry or a VIP room', 'Issue amenities to an attendant, the floor pantries or a VIP room')]),
                ('linen-and-amenities/ln-06-physical-count/index.html', [(r'Pantries \(5\)', 'Floor pantries (one stock)')]),
                ('linen-and-amenities/ln-r01-linen-inventory-and-par/index.html', [(r'<th>Pantries</th>', '<th>Floor pantries</th>')])]:
    s = rd(P); o = s
    for a, b in reps:
        s = re.sub(a, b, s)
    if s != o:
        wr(P, s)

# ---------------------------------------------------------------- LNS-04 one pantry location
P = 'linen-and-amenities-setup/lns-04-stock-locations/index.html'
s = rd(P); o = s
rows = list(re.finditer(r'<tr><td class="dt__td nw" data-label="Location" data-w2 data-t><strong>Pantry – floor (\d)</strong>.*?</tr>', s, re.S))
if len(rows) > 1:
    first = rows[0].group(0)
    new = (first.replace('<strong>Pantry – floor 1</strong><span class="fd-sub">19 rooms</span>', '<strong>Floor pantries (common stock)</strong><span class="fd-sub">floors 1–5 · 92 rooms · one stock, no par</span>')
                .replace('data-label="Floor">1</td>', 'data-label="Floor">1–5</td>'))
    for m in reversed(rows[1:]):
        s = s[:m.start()] + s[m.end():]
    s = s.replace(first, new, 1)
s = s.replace('placeholder="e.g. Pantry – floor 6"', 'placeholder="e.g. Linen room 2"')
if s != o:
    wr(P, s); print('LNS-04 pantry rows', len(re.findall(r'Pantry – floor \d', s)))

# ---------------------------------------------------------------- LNS-05 no pantry par
P = 'linen-and-amenities-setup/lns-05-par-levels/index.html'
s = rd(P); o = s
m = re.search(r'<section class="fd-sec fd-sec--wide" id="pantry" data-code="LNS-05-pantry">', s)
if m:
    a, b = span(s, m.start(), 'section')
    s = s[:a] + ('<section class="fd-sec fd-sec--wide" id="pantry" data-code="LNS-05-pantry"><h2 class="fd-sec__t">C · Floor pantries</h2>'
                 '<p class="fd-sec__d">Pantries are common (one or two per floor) and are not stocked separately: no pantry par and no issue limit. '
                 'They are counted as part of the HK store – the room par above (sets per room) is the only par.</p></section>') + s[b:]
if s != o:
    wr(P, s); print('LNS-05 pantry par removed')

# ---------------------------------------------------------------- LNS-01 setup home
P = 'linen-and-amenities-setup/lns-01-linen-and-amenities-setup-home/index.html'
s = rd(P); o = s
s = s.replace('13 active locations · 5 floor pantries', '9 active locations · floor pantries as one stock')
s = re.sub(r'(<span class="fds-card__s">)5 pantries × 10 items', r'\1no pantry par – one common stock', s)
m = re.search(r'<li[^>]*>(?:(?!</li>).)*Every pantry has a par.*?</li>', s, re.S)
if m:
    s = s[:m.start()] + s[m.end():]
s = s.replace('>Pantry par<', '>Floor pantries<')
if s != o:
    wr(P, s); print('LNS-01 updated')

# second pass: movement history and transfer options of LN-02 name the common floor pantries
P = 'linen-and-amenities/ln-02-stock-by-location/index.html'
s = rd(P); o = s
s = re.sub(r'<option value="Pantry – floor 1">Pantry – floor 1</option>', '<option value="Floor pantries">Floor pantries (common)</option>', s)
s = re.sub(r'<option value="Pantry – floor [2-5]">Pantry – floor [2-5]</option>', '', s)
s = re.sub(r'(data-label="(?:From|To)"[^>]*>)Pantry – floor \d', r'\1Floor pantries', s)
if s != o:
    wr(P, s)
print('LN-02 pantry floors left', len(re.findall(r'Pantry – floor \d', s)))

# third pass: LN-04 issue rows / options, LN-R03 variance rows, LNS-04 last row
P = 'linen-and-amenities/ln-04-amenity-issues/index.html'
s = rd(P); o = s
s = re.sub(r'<span class="fd-sub">Pantry – floor \d(?: \(suites\))?</span>', '<span class="fd-sub">Floor pantries (common)</span>', s)
s = s.replace('<option>Pantry – floor 1</option>', '<option>Floor pantries (common)</option>')
s = re.sub(r'<option>Pantry – floor [2-5]</option>', '', s)
if s != o: wr(P, s)
P = 'linen-and-amenities/ln-r03-count-variance/index.html'
s = rd(P); o = s
s = re.sub(r'(data-label="Location"[^>]*>)Pantry – floor \d', r'\1Floor pantries', s)
if s != o: wr(P, s)
P = 'linen-and-amenities-setup/lns-04-stock-locations/index.html'
s = rd(P); o = s
s = re.sub(r'<tr><td class="dt__td nw" data-label="Location" data-w data-t><strong>Pantry – floor \d</strong>.*?</tr>', '', s, flags=re.S)
if s != o: wr(P, s)
for P in ['linen-and-amenities/ln-04-amenity-issues/index.html', 'linen-and-amenities/ln-r03-count-variance/index.html', 'linen-and-amenities-setup/lns-04-stock-locations/index.html']:
    print(P.split('/')[1][:6], len(re.findall(r'Pantry – floor \d', rd(P))))

# fourth pass: hero sentence
P = 'linen-and-amenities/ln-01-linen-and-amenities-dashboard/index.html'
s = rd(P); o = s
s = s.replace('all <b>5 pantries</b> wait for the morning issue', '<b>889</b> soiled pieces went to the laundry today and are shown in the stock')
if s != o: wr(P, s)
print('LN-01 hero pantries left', s.count('5 pantries'))
