"""RS-14b New group (client notes 75, 76, 83, 84):
* Group leader name (company or person) + mobile / email in Group details; the Contact and organiser section is removed.
* Company / travel agent is optional.
* Rooms and rates: each room category takes a split of single, double and triple rooms (e.g. 6 rooms = 1 single + 3 double
  + 2 triple); the price is worked out from the split (rs14-new-calc.js)."""
import re
from cr import *

F = 'reservation/rs-14-group-reservation/new-group.html'
J = 'reservation/rs-14-group-reservation/rs14-new-calc.js'
s = rd(F)

if 'rt-n1' not in s:
    # header
    s = once(s, '<th scope="col">Rooms a night</th><th scope="col">Guests a room</th>',
             '<th scope="col">Rooms a night</th><th scope="col">Single rooms</th><th scope="col">Double rooms</th><th scope="col">Triple rooms</th>', 'thead')
    split = {'GDLX': (1, 3, 2), 'PDLX': None, 'DLXS': None, 'PRMS': None}

    def row(m):
        tr = m.group(0)
        code = m.group(1)
        rooms = int(re.search(r'rt-rooms" type="number" min="0" value="(\d+)"', tr).group(1))
        occ = re.search(r'<option value="(\d)" selected>', tr)
        occ = int(occ.group(1)) if occ else 2
        n = split.get(code) or tuple(rooms if o == occ else 0 for o in (1, 2, 3))
        tot = sum(n)
        tr = re.sub(r'rt-rooms" type="number" min="0" value="\d+"', f'rt-rooms" type="number" min="0" value="{tot}" readonly tabindex="-1" title="Single + double + triple"', tr)
        cells = ''.join(f'<td class="dt__td" data-label="{lab} rooms" data-w2><input class="field__input num rg-in rt-n{o}" type="number" min="0" value="{n[o-1]}" aria-label="{code} {lab.lower()} rooms"></td>'
                        for o, lab in ((1, 'Single'), (2, 'Double'), (3, 'Triple')))
        tr = re.sub(r'<td class="dt__td" data-label="Guests in a room" data-w2>.*?</td>', cells, tr, count=1, flags=re.S)
        return tr
    s, k = re.subn(r'<tr data-cat="([A-Z]+)">.*?</tr>', row, s, flags=re.S)
    print('category rows', k)
    # total row: two more empty cells
    s = once(s, '<td class="dt__td num" data-label="Rooms a night"><b class="rt-sumrooms">0</b></td><td class="dt__td" data-e></td>',
             '<td class="dt__td num" data-label="Rooms a night"><b class="rt-sumrooms">0</b></td><td class="dt__td" data-e></td><td class="dt__td" data-e></td><td class="dt__td" data-e></td>', 'total')
    s = s.replace('The rate of each room is the one set above for its guests-in-a-room choice.',
                  'Each night\'s rooms keep the single / double / triple split set above.')

if 'name="leaderName"' not in s:
    lead = (inp('g-leader', 'Group leader name', 'Arjun Vijay', hint='Company name or the person who leads the group', req=True)
            + inp('g-leader-m', 'Leader mobile', '+91 98470 11223', 'tel', fw='m')
            + inp('g-leader-e', 'Leader email', 'arjun.vijay@mail.example', 'email', fw='l'))
    lead = lead.replace('id="g-leader"', 'id="g-leader" name="leaderName"')
    i = s.find('<label class="field__label" for="', s.find('Company / travel agent') - 300)
    j = s.rfind('<div class="field', 0, s.find('Company / travel agent'))
    s = s[:j] + lead + s[j:]
    # agent optional
    seg = s[j:s.find('</div>', s.find('Company / travel agent')) + 6]
    seg2 = seg.replace(' <span class="field__req" title="Required">*</span>', '').replace(' required', '')
    s = s.replace(seg, seg2, 1)
    s = s.replace('Company / travel agent</label>', 'Company / travel agent <span class="field__opt">(optional)</span></label>', 1)

# remove the Contact and organiser section and its link
if 'id="g-contact"' in s:
    a = s.find('<section', s.find('id="g-contact"') - 200)
    a = s.rfind('<section', 0, s.find('id="g-contact"') + 1)
    b = s.find('</section>', a) + len('</section>')
    s = s[:a] + s[b:]
    s = re.sub(r'<a[^>]*href="#g-contact"[^>]*>.*?</a>', '', s, count=1, flags=re.S)
wr(F, s)
print('html ok; contact left:', s.count('g-contact'))

js = rd(J)
if 'rt-n1' not in js:
    old_cats = js[js.find('    // per category: guests in a room, base rate, slab'):js.find('    // custom: copy the standard rooms')]
    new_cats = '''    // per category: single / double / triple split (client notes 84), base rate and slab of each
    const cats = catRows.map((tr) => {
      const code = tr.dataset.cat;
      const subs = [1, 2, 3].map((o) => {
        const i = $(`.rt-n${o}`, tr), price = num(($(`.rt-p${o}`, tr) || {}).value), base = r2(baseOf(price));
        return { occ: o, n: i ? Math.max(0, Math.floor(num(i.value))) : 0, base, slab: base <= SLAB ? LOW : HIGH };
      });
      const std = subs.reduce((t, x) => t + x.n, 0);
      return { tr, code, subs, std };
    });

'''
    js = js.replace(old_cats, new_cats)
    old_loop = js[js.find('    let base5 = 0, base18 = 0'):js.find("    put($('.rt-sumrooms'), String(peak));")]
    new_loop = '''    let base5 = 0, base18 = 0, roomBase = 0, roomNightsAll = 0, peak = 0, night1Incl = 0, night1Base = 0;
    /** @type {number[]} */ const guests = [], nightRooms = [];
    const perCat = cats.map((c) => ({ c, nights: 0, amt: 0, slabs: new Set() }));
    for (let k = 0; k < N; k++) {
      let rooms = 0, amt = 0, g = 0;
      perCat.forEach((p) => {
        const r = roomsOn(p.c, k);
        // the split of the category, scaled to the rooms of this night (a custom night may differ)
        const parts = p.c.std ? p.c.subs.map((x) => ({ x, n: x.n * r / p.c.std })) : [{ x: p.c.subs[1], n: r }];
        let a = 0;
        parts.forEach(({ x, n }) => {
          const v = r2(n * x.base); a += v; g += n * x.occ;
          if (n) p.slabs.add(x.slab);
          if (x.slab === LOW) base5 += v; else base18 += v;
          if (k === 0) { night1Base += v; night1Incl += v + r2(v * x.slab / 100); }
        });
        a = r2(a); rooms += r; amt += a;
        p.nights += r; p.amt += a;
      });
      guests.push(Math.round(g)); nightRooms.push(rooms); roomNightsAll += rooms; roomBase += amt;
      peak = Math.max(peak, rooms);
      const tr = nrRows[k];
      if (tr) { put($('.nr-sum', tr), String(rooms)); put($('.nr-amt', tr), rup(amt)); }
    }
    // category rows
    perCat.forEach((p) => {
      put($('.rt-rn', p.c.tr), String(p.nights));
      put($('.rt-gst', p.c.tr), p.slabs.size ? Array.from(p.slabs).sort((a, b) => a - b).join(' / ') + ' %' : '–');
      put($('.rt-tot', p.c.tr), rup(p.amt));
      const rooms = $('.rt-rooms', p.c.tr);
      if (rooms) rooms.value = String(custom ? Math.max(...Array.from({ length: N }, (_, k) => roomsOn(p.c, k))) : p.c.std);
    });
'''
    js = js.replace(old_loop, new_loop)
    js = js.replace("      return Math.max(0, Math.floor(num($('.rt-rooms', c.tr).value)));", '      return c.std;')
    js = js.replace("nrRows.forEach((tr) => $$('.nr-in', tr).forEach((i) => { const c = cats.find((x) => x.code === i.dataset.cat); if (c) i.value = $('.rt-rooms', c.tr).value; }));",
                    "nrRows.forEach((tr) => $$('.nr-in', tr).forEach((i) => { const c = cats.find((x) => x.code === i.dataset.cat); if (c) i.value = String(c.std); }));")
    js = js.replace("""    $$('.rt-rooms').forEach((i) => { i.value = '0'; });
    const g = $('.rs14-rt tr[data-cat="GDLX"] .rt-rooms'); if (g) g.value = String(want);""",
                    """    $$('.rt-n1, .rt-n2, .rt-n3').forEach((i) => { i.value = '0'; });
    const g = $('.rs14-rt tr[data-cat="GDLX"] .rt-n2'); if (g) g.value = String(want);""")
    js = js.replace("   Rooms (all nights the same, or custom for each night)", "   Rooms (single / double / triple split per category; all nights the same, or custom for each night)")
    wr(J, js)
print('js ok', 'rt-occ' in js, js.count('rt-n'))
