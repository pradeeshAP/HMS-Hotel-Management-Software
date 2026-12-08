"""Items 19, 20, 21, 22 (guest laundry, one simple process): the status flow is only
Laundry received -> Ready -> Delivered (billed to the guest folio on delivery). Production (LA-04) and Delivery & Billing
(LA-05) are removed; LA-02 is the one screen: received bags, Mark ready (the laundry associate in charge is told),
Mark delivered (the associate collects, bills the guest – posted to the folio – and delivers). Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr, span, cut

P = 'laundry/la-02-guest-laundry-orders/index.html'
CSS = 'laundry/la-02-guest-laundry-orders/la-02-guest-laundry-orders.css'
s = rd(P)
if 'data-flow="3"' not in s:
    REC, RDY, DLV = ('pick', 'recv', 'proc', 'hold'), ('ready', 'out'), ('dlv', 'billed')
    out, pos = [], 0
    for m in re.finditer(r'<tr class="lo-row st-([a-z]+)([^"]*)"', s):
        a, b = span(s, m.start(), 'tr')
        if a < pos:
            continue
        st, rest = m.group(1), m.group(2)
        row = s[a:b]
        oid = re.search(r'value="(LDY-[^"]+)"', row).group(1)
        if st == 'cxl':
            out.append(s[pos:a]); pos = b; continue
        amt = re.search(r'data-label="Amount"[^>]*>(₹[\d,\.]+)', row)
        amt = amt.group(1) if amt else ''
        if st in REC:
            new_st, pill, note = 'recv', '<span class="pill hk-pill lo--recv">Laundry received</span>', 'Being washed and pressed'
            act = '<a class="btn btn--sm btn--primary" href="#t-ready" data-leads-to="LA-X02">Mark ready</a>'
        elif st in RDY:
            new_st, pill, note = 'ready', '<span class="pill hk-pill lo--ready">Ready</span>', 'Laundry associate told – collect, bill and deliver'
            act = '<a class="btn btn--sm btn--primary" href="#t-dlv" data-leads-to="FD-X02">Mark delivered</a>'
        else:
            new_st, pill, note = 'dlv', '<span class="pill hk-pill lo--billed">Delivered</span>', ('Billed %s to the guest folio' % amt) if amt else 'Billed to the guest folio'
            act = ''
            if 'is-closed' not in rest:
                rest += ' is-closed'
        row = row.replace('class="lo-row st-%s%s"' % (st, m.group(2)), 'class="lo-row st-%s%s"' % (new_st, rest), 1)
        # status cell
        row = re.sub(r'(<td class="dt__td" data-label="Status">).*?(</td>)', lambda q: q.group(1) + pill + '<span class="fd-sub la-note">%s</span>' % note + q.group(2), row, count=1, flags=re.S)
        # actions cell
        row = re.sub(r'(<td class="dt__td" data-a>)(.*?)(</td>)', lambda q: q.group(1) + act + (' ' if act else '') +
                     re.search(r'<a class="btn btn--sm" href="/laundry/la-03-guest-laundry-order/[^"]*" data-leads-to="LA-03">Open</a>', q.group(2)).group(0) + q.group(3)
                     if re.search(r'data-leads-to="LA-03">Open</a>', q.group(2)) else q.group(0), row, count=1, flags=re.S)
        out.append(s[pos:a]); out.append(row); pos = b
    out.append(s[pos:]); s = ''.join(out)
    rows = re.findall(r'<tr class="lo-row st-([a-z]+)([^"]*)"', s)
    n = lambda st: sum(1 for x in rows if x[0] == st)
    nrec, nrdy, ndlv = n('recv'), n('ready'), n('dlv')
    ndep = sum(1 for x in rows if 'is-dep' in x[1] and x[0] != 'dlv')
    nclaim = sum(1 for x in rows if 'is-claim' in x[1])
    views = ('<nav class="hv la-views" aria-label="Views" data-flow="3"><a class="hv__v la-v--def" href="#v-open" data-v="v-open"><span>Open</span><b class="num">%d</b></a>'
             '<a class="hv__v" href="#v-recv" data-v="v-recv"><span>1 · Laundry received</span><b class="num">%d</b></a>'
             '<a class="hv__v" href="#v-ready" data-v="v-ready"><span>2 · Ready</span><b class="num">%d</b></a>'
             '<a class="hv__v" href="#v-dlv" data-v="v-dlv"><span>3 · Delivered &amp; billed</span><b class="num">%d</b></a>'
             '<a class="hv__v" href="#v-dep" data-v="v-dep"><span>Departing today</span><b class="num">%d</b></a>'
             '<a class="hv__v" href="#v-claim" data-v="v-claim"><span>Damage claims</span><b class="num">%d</b></a>'
             '<a class="hv__v" href="#v-all" data-v="v-all"><span>All</span><b class="num">%d</b></a></nav>') % (nrec + nrdy, nrec, nrdy, ndlv, ndep, nclaim, len(rows))
    s = re.sub(r'<nav class="hv la-views" aria-label="Views">.*?</nav>', views, s, count=1, flags=re.S)
    s = s.replace('class="hv__v" href="#v-dlv" data-v="v-dlv">', 'class="hv__v" href="#v-dlv" data-v="v-dlv">', 1)
    # header filter
    s = re.sub(r'<option>Open statuses</option>.*?<option>All statuses</option>',
               '<option>Open (received + ready)</option><option>Laundry received</option><option>Ready</option><option>Delivered &amp; billed</option><option>All statuses</option>', s, count=1, flags=re.S)
    # toasts for the two steps
    k = s.find('<div class="fd-toast" id="t-rcv"')
    toasts = ('<div class="fd-toast" id="t-ready" role="status" aria-live="polite"><div class="fd-toast__text">Marked ready<small>The laundry associate in charge is told to collect, bill and deliver (LA-X02).</small></div><a class="fd-toast__x" href="#main" aria-label="Dismiss"><svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#x"/></svg></a></div>\n'
              '<div class="fd-toast" id="t-dlv" role="status" aria-live="polite"><div class="fd-toast__text">Delivered and billed<small>The charge is posted to the guest folio (FD-X02, SAC 999711, GST 18 %) and the order is closed.</small></div><a class="fd-toast__x" href="#main" aria-label="Dismiss"><svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#x"/></svg></a></div>\n')
    s = s[:k] + toasts + s[k:]
    # flow strip under the hero
    k = s.find('<nav class="hv la-views"')
    s = s[:k] + ('<ol class="la-flow" aria-label="Guest laundry steps"><li><b>1</b>Laundry received<small>bag collected from the room, counted</small></li>'
                 '<li><b>2</b>Mark ready<small>the laundry associate in charge is told</small></li>'
                 '<li><b>3</b>Mark delivered<small>billed to the guest folio and delivered</small></li></ol>\n') + s[k:]
    # links to removed screens
    s = re.sub(r'<a class="btn[^"]*" href="/laundry/la-0[45]-[^"]*"[^>]*>.*?</a>', '', s, flags=re.S)
    wr(P, s)
    print('LA-02 flow', nrec, nrdy, ndlv, len(rows))

c = rd(CSS)
if '.la-flow' not in c:
    c += r'''
/* 2026-12-04 – three-step guest laundry flow */
.la-flow{list-style:none;margin:0 0 12px;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.la-flow li{position:relative;display:flex;align-items:center;gap:10px;padding:10px 14px;border:1px solid var(--line,#E7E3DA);border-radius:12px;background:#fff;font-weight:600;font-size:13px;flex-wrap:wrap}
.la-flow li small{flex-basis:100%;margin-left:36px;margin-top:-4px;font-weight:400;font-size:12px;color:var(--ink-3)}
.la-flow b{display:grid;place-items:center;width:26px;height:26px;border-radius:50%;background:var(--em-600);color:#fff;font-size:12.5px}
@media (max-width:760px){.la-flow{grid-template-columns:1fr}}
'''
    wr(CSS, c)
