"""Item 90 – RT-13 KOT list: the Items column is removed, items open from a View button (pop-up per KOT).
Item 84 (KOT side): RT-O01 shows a Complimentary / Non-chargeable KOT. Item 85: KOT on a screen = Kitchen display link."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr
import tbl
from ui import modal, svg

P = 'restaurant-pos/rt-13-kot-list/index.html'
s = rd(P)
if 'rt13-v-' not in s:
    m = tbl.TABLE.search(s)
    t = tbl.plain(m.group(0))
    mods = []

    def row(r, cs):
        kot = re.sub(r'<[^>]+>', '', cs[0][3]).strip()
        chk = re.sub(r'<[^>]+>', '', cs[1][3]).strip()
        where = re.sub(r'<[^>]+>', '', cs[2][3]).strip()
        kit = re.sub(r'<[^>]+>', '', cs[3][3]).strip()
        items = [x.strip() for x in re.sub(r'<[^>]+>', '', cs[4][3]).split(',')]
        sent = re.sub(r'<[^>]+>', '', cs[5][3]).strip()
        mid = 'rt13-v-' + kot[-3:]
        body = ('<div class="pr field--wide"><span class="pr__no">%s</span><span class="pr__t"><b>%s · check %s</b><small>%s · %s · sent %s</small></span></div>'
                '<ul class="ol-items">%s</ul>' % (svg('utensils', 18), kot, chk, where, kit, sent, ''.join('<li>%s</li>' % i for i in items)))
        mods.append(modal(mid, 'KOT ' + kot, 'Items on this KOT', body, foot='<a class="btn" href="#main">Close</a>', size='modal--sm'))
        r = r.replace(cs[4][0], '', 1)
        a = cs[-1][0]
        e = a.find('>') + 1
        r = r.replace(a, a[:e] + '<a class="btn btn--xs" href="#%s">View</a> ' % mid + a[e:].lstrip(), 1)
        return r
    t = tbl.map_rows(t, row)
    # header: drop the Items column
    hd = tbl.cells(tbl.ROW.search(t).group(0))
    t = t.replace(hd[4][0], '', 1) if 'Items' in hd[4][3] else t
    s = s[:m.start()] + t + s[m.end():]
    k = s.rfind('</main>'); s = s[:k] + ''.join(mods) + s[k:]
    s = s.replace(' style="--srt-cols', ' data-x style="--srt-cols') if False else s
    wr(P, s)
    tbl.tool_run(P)

# --- KOT print: complimentary KOT --------------------------------------------------------------------------
P2 = 'restaurant-pos/rt-o01-kot-bot/index.html'
s = rd(P2)
if 'Non-chargeable' not in s:
    art = ('<article class="kot kot--comp" data-code="RT-O01"><b>KOT HOT-261022-052</b><strong class="kot__comp">COMPLIMENTARY / NON-CHARGEABLE</strong>'
           '<span>Travancore · table T10 · 2 covers</span><span>Steward Vipin R · 09:48</span><hr>'
           '<span>2 × Masala omelette</span><span>2 × South Indian filter coffee</span><hr>'
           '<span>Authorised by: General Manager</span><span>Reason: service recovery – breakfast delayed by 25 minutes</span>'
           '<hr><small>Station: hot kitchen · KDS-HOT / KP-01 · no charge on the check</small></article>')
    k = s.rfind('</article></div></div>')
    assert k > 0
    s = s[:k + len('</article>')] + art + s[k + len('</article>'):]
    wr(P2, s)
    css = 'restaurant-pos/rt-o01-kot-bot/rt-o01-kot-bot.css'
    c = rd(css)
    if '.kot__comp' not in c:
        wr(css, c + """
.kot__comp { display: block; padding: 3px 6px; border: 1px dashed currentColor; text-align: center; font-size: 11px; letter-spacing: .04em; margin: 4px 0; }
""")
css = 'restaurant-pos/rt-13-kot-list/rt-13-kot-list.css'
c = rd(css)
if '.ol-items' not in c:
    wr(css, c + """
.ol-items { margin: 10px 0 0; padding-left: 18px; display: grid; gap: 4px; }
""")
print('KOT list and KOT print done')
