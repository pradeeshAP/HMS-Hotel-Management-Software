"""Items 215–220: RS-14b New group.
215 / 217 – a meal selling price per guest that staff type (e.g. room rate incl. breakfast ₹7,500 + meals ₹1,500 = ₹9,000);
216 / 218 / 219 – the meal element of the plan (RSS-05) stays fixed and is shown and kept apart from the selling price
                  (meal element value vs selling value); the selling price never changes the plan;
220 – a group is completed only after revenue approval: the form saves a draft and sends it for approval (RV-10).
rs14-new-calc.js reads the new .mp-sell inputs. Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

P = 'reservation/rs-14-group-reservation/new-group.html'
J = 'reservation/rs-14-group-reservation/rs14-new-calc.js'
s = rd(P)
if 'mp-sell' not in s:
    s = s.replace('<th scope="col" class="dt__th--right">Per guest</th><th scope="col" class="dt__th--right">Meal cost</th><th scope="col" class="dt__th--right">Added to the bill</th>',
                  '<th scope="col" class="dt__th--right">Meal element / guest</th><th scope="col" class="dt__th--right">Selling price / guest</th>'
                  '<th scope="col" class="dt__th--right">Meal element value</th><th scope="col" class="dt__th--right">Selling value (added to the bill)</th>', 1)

    def cell(m):
        n = m.group(1)
        return (m.group(0) + '<td class="dt__td dt__td--right" data-label="Selling price / guest" data-w2><input class="field__input num mp-sell" type="number" step="1" value="0" '
                'aria-label="Meal selling price per guest on night %s"></td>' % n)
    s = re.sub(r'(?<=aria-label="Default meal plan on night )(\d+)(?=")', lambda m: m.group(1), s)
    s, k = re.subn(r'<td class="dt__td dt__td--right num mp-pp" data-label="Per guest" data-w2>[^<]*</td>(?=<td class="dt__td dt__td--right num mp-cost")', lambda m: m.group(0), s)
    rows = re.split(r'(?=<tr data-night=")', s)
    out = []
    for r in rows:
        mm = re.match(r'<tr data-night="(\d+)"', r)
        if mm and 'mp-pp' in r:
            r = re.sub(r'(<td class="dt__td dt__td--right num mp-pp" data-label=")Per guest(" data-w2>[^<]*</td>)',
                       lambda q: q.group(1) + 'Meal element / guest' + q.group(2) +
                       '<td class="dt__td dt__td--right" data-label="Selling price / guest" data-w2><input class="field__input num mp-sell" type="number" step="1" value="0" '
                       'aria-label="Meal selling price per guest on night %s"></td>' % mm.group(1), r, count=1)
            r = r.replace('data-label="Meal cost" data-w2>', 'data-label="Meal element value" data-w2>', 1)
            r = r.replace('data-label="Added to the bill" data-w2>', 'data-label="Selling value" data-w2>', 1)
        out.append(r)
    s = ''.join(out)
    s = s.replace('<td class="dt__td dt__td--right num" data-label="Guest nights"><b class="mp-sumg">0</b></td><td class="dt__td" data-e></td>',
                  '<td class="dt__td dt__td--right num" data-label="Guest nights"><b class="mp-sumg">0</b></td><td class="dt__td" data-e></td><td class="dt__td" data-e></td>', 1)
    s = s.replace('<td class="dt__td dt__td--right num" data-label="Meal cost"><b class="mp-sumcost">', '<td class="dt__td dt__td--right num" data-label="Meal element value"><b class="mp-sumcost">', 1)
    s = s.replace('<td class="dt__td dt__td--right num" data-label="Added to the bill"><b class="mp-sumadd">', '<td class="dt__td dt__td--right num" data-label="Selling value"><b class="mp-sumadd">', 1)
    s = s.replace('The room rates already include the CP breakfast, so only the difference to CP is added to (or taken off) the bill.',
                  'The meal element of each plan comes from Meal plans (RSS-05) and never changes here – it is the value booked to F&amp;B. '
                  'The selling price per guest is what the group pays for meals on top of the room rate (which already holds the CP breakfast); '
                  'it starts at the plan difference to CP and can be typed – for example room rate ₹7,500 incl. breakfast + meals ₹1,500 = ₹9,000 a guest.')
# 220 – complete only after approval
if 'rs14-afterappr' not in s:
    s = s.replace('<a class="btn btn--primary" href="/reservation/rs-14-group-reservation/#flow-done">Save group</a>',
                  '<span class="field__hint rs14-afterappr">The group is booked after the Revenue Manager approves it (RV-10); you then confirm it from the group list.</span>'
                  '<a class="btn" href="/reservation/rs-14-group-reservation/#flow-done">Save as draft</a>'
                  '<a class="btn btn--primary" href="#g-appr-sent">Send for revenue approval</a>', 1)
wr(P, s)
print('rows with selling price', s.count('class="field__input num mp-sell"'))

j = rd(J)
if 'mp-sell' not in j:
    j = j.replace("""    let mealCost = 0, mealAdded = 0, guestNights = 0;
    mpRows.forEach((tr, k) => {
      const plan = /** @type {keyof typeof MEAL} */ ($('.mp-def', tr).value), g = guests[k] || 0;
      const cost = r2(g * (MEAL[plan] ?? 0)), added = r2(cost - g * INCLUDED);
      mealCost += cost; mealAdded += added; guestNights += g;
      put($('.mp-g', tr), String(g)); put($('.mp-pp', tr), rup(MEAL[plan] ?? 0)); put($('.mp-cost', tr), rup(cost)); put($('.mp-add', tr), rup(added));
    });""", """    // meal element (fixed, from the plan) and meal selling price (typed) are kept apart (client notes 215–219)
    let mealCost = 0, mealAdded = 0, guestNights = 0;
    mpRows.forEach((tr, k) => {
      const plan = /** @type {keyof typeof MEAL} */ ($('.mp-def', tr).value), g = guests[k] || 0;
      const sell = /** @type {HTMLInputElement | null} */ ($('.mp-sell', tr));
      const dflt = (MEAL[plan] ?? 0) - INCLUDED;
      if (sell && (!sell.dataset.touched || sell.dataset.plan !== plan)) { sell.value = String(dflt); sell.dataset.plan = plan; delete sell.dataset.touched; }
      const price = sell ? num(sell.value) : dflt;
      const cost = r2(g * (MEAL[plan] ?? 0)), added = r2(g * price);
      mealCost += cost; mealAdded += added; guestNights += g;
      put($('.mp-g', tr), String(g)); put($('.mp-pp', tr), rup(MEAL[plan] ?? 0)); put($('.mp-cost', tr), rup(cost)); put($('.mp-add', tr), rup(added));
    });""")
    j = j.replace("""    if (t && t.name === 'blockRooms' && e.isTrusted) t.dataset.touched = '1';""",
                  """    if (t && t.name === 'blockRooms' && e.isTrusted) t.dataset.touched = '1';
    if (t && t.classList && t.classList.contains('mp-sell') && e.isTrusted) t.dataset.touched = '1';""")
    j = j.replace("row('meals', mealAdded, mealTax, `Meals cost ${rup(mealCost)}; ${rup(guestNights * INCLUDED)} of it is the CP breakfast already in the room rate`);",
                  "row('meals', mealAdded, mealTax, `Meal selling price over ${guestNights} guest nights · meal element ${rup(mealCost)} (plans, unchanged)`);")
    assert j.count('mp-sell') >= 2
    wr(J, j)
    print('calc updated')
