"""Item 27: cost prices in Laundry Setup.
LAS-03 Items & price list: every item has a cost price in the in-house laundry and outside (vendor), where it is done,
and an optional custom price; a new section sets the cost of hotel linen and staff uniforms (in-house e.g. ₹40,
outside e.g. ₹100) – used for the department and HR cost reports (LA-R10 … R12) and when laundry is given outside.
LAS-06 Vendors & rate cards: each rate card shows our in-house cost beside the vendor rate. Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

P = 'laundry-setup/las-03-items-and-price-list/index.html'
s = rd(P)
VEND = {'Suit (2 pc)': 420, 'Blazer': 250, 'Saree': 280, 'Shirt': 120, 'Trousers': 140, 'Jacket': 300}
r5 = lambda v: int(round(v / 5.0) * 5)
CH = '<svg class="icon field__chevron" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#chevron-down"/></svg>'

if 'name="cost_in"' not in s:
    def pop(m):
        blk = m.group(0)
        name = re.search(r'name="item" type="text" value="([^"]*)"', blk)
        name = name.group(1) if name else ''
        reg = re.search(r'name="price_REG"[^>]*value="(\d+)"', blk)
        dry = re.search(r'name="price_DRY"[^>]*value="(\d+)"', blk)
        dco = 'name="dry_clean_only" checked' in blk or (not reg and dry)
        base = int(reg.group(1)) if reg else (int(dry.group(1)) if dry else 0)
        cin = r5(base * 0.27) if base else 0
        cout = VEND.get(name, r5(base * 0.65) if base else 0)
        at = 'Outside – Kochi Dry Cleaners' if dco else 'In-house laundry'
        pid = re.search(r'id="(las-p02-[^"]+)"', blk).group(1)
        add = ('<fieldset class="field fd-fieldset field--wide"><legend class="field__label">Cost price (₹) – what one wash costs the hotel</legend><div class="pl-prices">'
               '<label class="pl-pr"><span>In-house laundry</span><input class="field__input num" type="number" name="cost_in" min="0" step="1" value="%d" aria-label="Cost in the in-house laundry"></label>'
               '<label class="pl-pr"><span>Outside laundry</span><input class="field__input num" type="number" name="cost_out" min="0" step="1" value="%d" aria-label="Cost at the outside laundry"></label>'
               '<label class="pl-pr"><span>Custom price</span><input class="field__input num" type="number" name="price_custom" min="0" step="1" placeholder="–" aria-label="Custom price"></label>'
               '<p class="pl-calc">Outside cost comes from the vendor rate card (LAS-06). Custom price is optional – it replaces the list price for a special agreement.</p></div></fieldset>'
               '<div class="field"><label class="field__label" for="%s-at">Done at <span class="field__req" title="Required">*</span></label><div class="field__wrap"><select class="field__input field__input--select" id="%s-at" name="done_at" required>'
               '<option%s>In-house laundry</option><option%s>Outside – Kochi Dry Cleaners</option><option>Outside – Sparkle Linen Services</option></select>%s</div>'
               '<span class="field__hint">Where this item is normally washed – the matching cost is used</span></div>') % (
            cin, cout, pid, pid, ' selected' if at == 'In-house laundry' else '', ' selected' if at != 'In-house laundry' else '', CH)
        k = blk.find('</fieldset>') + len('</fieldset>')
        return blk[:k] + add + blk[k:]
    s = re.sub(r'<div class="modal modal--lg" id="las-p02-[^"]+".*?</form></div>', pop, s, flags=re.S)

    # cost column in the price table
    s = s.replace('<th scope="col" class="dt__th--right">Dry clean<br><small>DRY</small></th><th scope="col"><span class="sr-only">Edit</span></th>',
                  '<th scope="col" class="dt__th--right">Dry clean<br><small>DRY</small></th><th scope="col" class="dt__th--right">Cost<br><small>in-house · outside</small></th><th scope="col"><span class="sr-only">Edit</span></th>', 1)

    def row(m):
        tr = m.group(0)
        name = re.search(r'<strong>([^<]*)</strong>', tr)
        name = name.group(1) if name else ''
        vals = [int(float(x.replace(',', ''))) for x in re.findall(r'data-label="(?:Wash &amp; press REG|Dry clean DRY)"[^>]*>₹([\d,\.]+)', tr)]
        base = vals[0] if vals else 0
        cell = ('<td class="dt__td dt__td--right num" data-label="Cost in-house · outside" data-w2>₹%d · ₹%d</td>' % (r5(base * 0.27), VEND.get(name, r5(base * 0.65)))) if base else '<td class="dt__td dt__td--right num" data-label="Cost" data-w2>–</td>'
        k = tr.rfind('<td class="dt__td nw" data-a>')
        return tr[:k] + cell + tr[k:]
    s = re.sub(r'<tr id="it-[^"]+">.*?</tr>', row, s, flags=re.S)

    # hotel linen and staff uniform cost section
    COST = [('Bed sheet king', 'Hotel unit · rooms', 40, 100, 'In-house laundry'), ('Bed sheet single', 'Hotel unit · rooms', 30, 80, 'In-house laundry'),
            ('Duvet cover', 'Hotel unit · rooms', 45, 110, 'In-house laundry'), ('Pillow case', 'Hotel unit · rooms', 10, 25, 'In-house laundry'),
            ('Bath towel', 'Hotel unit · rooms', 20, 45, 'In-house laundry'), ('Bathrobe', 'Hotel unit · rooms', 45, 120, 'In-house laundry'),
            ('Table cloth', 'Hotel unit · F&amp;B, banquets', 35, 90, 'In-house laundry'), ('Napkin', 'Hotel unit · F&amp;B, banquets', 6, 15, 'In-house laundry'),
            ('Chair cover', 'Hotel unit · banquets', 25, 60, 'Outside – Sparkle Linen Services'), ('Pool towel', 'Hotel unit · pool', 20, 45, 'In-house laundry'),
            ('Housekeeping tunic', 'Staff unit · uniform', 25, 70, 'In-house laundry'), ('Front office saree', 'Staff unit · uniform', 60, 150, 'Outside – Kochi Dry Cleaners'),
            ('Front office blazer', 'Staff unit · uniform', 80, 250, 'Outside – Kochi Dry Cleaners'), ('Chef coat', 'Staff unit · uniform', 30, 80, 'In-house laundry'),
            ('F&amp;B shirt', 'Staff unit · uniform', 25, 70, 'In-house laundry'), ('Engineering coverall', 'Staff unit · uniform', 35, 90, 'In-house laundry')]
    rows = ''.join('<tr><td class="dt__td" data-label="Item"><strong>%s</strong></td><td class="dt__td" data-label="Used by">%s</td>'
                   '<td class="dt__td dt__td--right num" data-label="Cost in-house">₹%d.00</td><td class="dt__td dt__td--right num" data-label="Cost outside">₹%d.00</td>'
                   '<td class="dt__td" data-label="Done at">%s</td><td class="dt__td" data-a><a class="btn btn--sm" href="#las-cost-edit">Edit</a></td></tr>' % c for c in COST)
    sec = ('<section class="la-card las-cost" id="sec-cost" data-code="LAS-03-COST" aria-labelledby="las-cost-t"><div class="rps-sechead"><div><h2 class="fd-sec__t" id="las-cost-t">Hotel linen &amp; staff uniform – cost price</h2>'
           '<p class="fd-sec__d">What one wash costs in the in-house laundry and outside. The cost is booked to the department (hotel unit) or to HR (staff uniforms) – see the cost reports LA-R10 to LA-R12.</p></div>'
           '<a class="btn btn--primary" href="#las-cost-edit"><svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#plus"/></svg>Add cost item</a></div>'
           '<div class="pgw"><div class="s-scroll"><table class="dt__table dt--hug" data-mc><caption class="sr-only">Cost prices of hotel linen and staff uniforms</caption><thead><tr><th scope="col">Item</th><th scope="col">Used by</th>'
           '<th scope="col" class="dt__th--right">Cost in-house</th><th scope="col" class="dt__th--right">Cost outside</th><th scope="col">Done at</th><th scope="col"><span class="sr-only">Edit</span></th></tr></thead><tbody>'
           + rows + '</tbody></table></div></div></section>')
    form = ('<div class="modal" id="las-cost-edit" data-code="LAS-P05" role="dialog" aria-modal="true" aria-labelledby="las-cost-edit-t"><a class="modal__backdrop" href="#main" aria-label="Close without saving" tabindex="-1"></a>'
            '<form class="modal__box" action="/laundry-setup/las-03-items-and-price-list/#saved-item" method="get"><div class="modal__head"><div><h2 class="modal__title" id="las-cost-edit-t">Cost item</h2><p class="modal__desc">Hotel linen or staff uniform – cost per wash</p></div>'
            '<a class="modal__close" href="#main" aria-label="Close"><svg class="icon" width="18" height="18" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#x"/></svg></a></div><div class="modal__body"><div class="s-grid2">'
            '<div class="field"><label class="field__label" for="lc-n">Item <span class="field__req" title="Required">*</span></label><input class="field__input" id="lc-n" type="text" value="Bed sheet king" required maxlength="40"></div>'
            '<div class="field"><label class="field__label" for="lc-u">Used by <span class="field__req" title="Required">*</span></label><div class="field__wrap"><select class="field__input field__input--select" id="lc-u" required><option>Hotel unit · rooms</option><option>Hotel unit · F&amp;B, banquets</option><option>Hotel unit · pool, spa, gym</option><option>Staff unit · uniform</option></select>' + CH + '</div><span class="field__hint">Staff uniforms are booked to HR</span></div>'
            '<div class="field"><label class="field__label" for="lc-ci">Cost in-house (₹) <span class="field__req" title="Required">*</span></label><input class="field__input num" id="lc-ci" type="number" min="0" value="40" required></div>'
            '<div class="field"><label class="field__label" for="lc-co">Cost outside (₹) <span class="field__req" title="Required">*</span></label><input class="field__input num" id="lc-co" type="number" min="0" value="100" required><span class="field__hint">Vendor rate (LAS-06)</span></div>'
            '<div class="field"><label class="field__label" for="lc-at">Done at <span class="field__req" title="Required">*</span></label><div class="field__wrap"><select class="field__input field__input--select" id="lc-at" required><option>In-house laundry</option><option>Outside – Kochi Dry Cleaners</option><option>Outside – Sparkle Linen Services</option></select>' + CH + '</div></div>'
            '<div class="field"><label class="field__label" for="lc-cp">Custom price (₹)</label><input class="field__input num" id="lc-cp" type="number" min="0" placeholder="–"><span class="field__hint">Optional – a special rate agreed for this item</span></div>'
            '</div></div><div class="modal__foot"><a class="btn" href="#main">Cancel</a><button class="btn btn--primary" type="submit">Save</button></div></form></div>')
    k = s.find('<details class="helpbox"', s.find('<main'))
    s = s[:k] + sec + '\n' + form + '\n' + s[k:]
    wr(P, s)
    print('LAS-03 cost prices added')

P = 'laundry-setup/las-06-laundry-vendors-and-rate-cards/index.html'
s = rd(P)
if 'las06-cost' not in s:
    s = s.replace("<td class='dt__td dt__td--right num' data-label=\"Rate\">₹120.00</td>", "<td class='dt__td dt__td--right num' data-label=\"Rate\">₹120.00<span class=\"fd-sub las06-cost\">in-house ₹40.00</span></td>", 1)
    s = re.sub(r"(<caption class='sr-only'>Rates of ([^<]*)</caption>)", r"\1", s)
    note = ('<p class="fd-muted las06-cost">Cost comparison: each vendor rate is the <strong>outside cost</strong> of the item; the in-house cost is set per item in '
            '<a class="fd-link" href="/laundry-setup/las-03-items-and-price-list/#sec-cost" data-leads-to="LAS-03">Items &amp; price list</a> (e.g. shirt ₹40 in-house, ₹120 at Kochi Dry Cleaners). '
            'Rate cards can cover guest items, hotel linen and staff uniforms.</p>')
    k = s.find('</header>', s.find('<main')) + len('</header>')
    s = s[:k] + '\n' + note + s[k:]
    wr(P, s)
    print('LAS-06 note added')
