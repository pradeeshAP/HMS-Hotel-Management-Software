"""Minibar items 37, 38, 39, 42, 43, 50 (screens to retire – MB-03, MB-04, MB-O02, MB-R02, MB-R03, MB-R07 – go in the
combined retire pass retire_batch2.py).
37  no grace period: a saved count posts at once; a guest who delays payment -> Front Office passes an allowance.
38  no disputes (pills, buttons, tiles).
39  MB-02 room search + Remove minibar in Lock / unlock.
43  no Cart A / Cart B (columns, locations, filters).
50  MB-06 expiry write-off window: request -> Housekeeper -> GM -> discarded and reduced from stock.
Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr, span

SVG = '<svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#%s"/></svg>'


def drop_cols(s, names):
    """remove the columns whose header text is in names from every table that has them"""
    out, pos = [], 0
    for m in re.finditer(r'<table\b', s):
        if m.start() < pos:
            continue
        a, b = span(s, m.start(), 'table')
        t = s[a:b]
        heads = re.findall(r'<th\b[^>]*>(.*?)</th>', t, re.S)
        idx = [i for i, h in enumerate(heads) if re.sub(r'<[^>]+>', '', h).strip() in names]
        if idx:
            def row(r):
                cells = list(re.finditer(r'<t([hd])\b[^>]*>.*?</t\1>', r.group(0), re.S))
                txt = r.group(0)
                for i in sorted(idx, reverse=True):
                    if i < len(cells):
                        c = cells[i]
                        txt = txt[:c.start()] + txt[c.end():]
                return txt
            t = re.sub(r'<tr\b[^>]*>.*?</tr>', row, t, flags=re.S)
        out.append(s[pos:a]); out.append(t); pos = b
    out.append(s[pos:])
    return ''.join(out)


def opt_drop(s, names):
    for n in names:
        s = s.replace('<option>%s</option>' % n, '')
    return s


# ---------------------------------------------------------------- MB-01 dashboard
P = 'minibar/mb-01-minibar-dashboard/index.html'
s = rd(P); o = s
s = re.sub(r'<b>4</b> counts are in the grace period \(₹1,518.20\) and room <b>411</b>’s charge waits for a late-charge decision',
           '<b>4</b> counts posted to the guest folios this morning (₹1,518.20); room <b>411</b> left with a minibar charge unpaid – Front Office passes an allowance or collects it', s)
s = re.sub(r'(<a class="mbd-t[^"]*" href=")/minibar/mb-03-posting-queue/[^"]*(" data-leads-to=")MB-03(">(?:<span class="mbd-t__i">.*?</span>)?<span class="mbd-t__k">)Pending postings(</span><b class="num">4</b><small>)₹1,518.20 in the 30-minute grace period',
           r'\1/minibar/mb-02-room-minibar-status/\2MB-02\3Posted today\4₹1,518.20 on the guest folios', s, flags=re.S)
s = re.sub(r'<a class="mbd-t ml--disp"[^>]*>.*?</a>', '', s, flags=re.S)
s = s.replace('In the grace period <small>post automatically after 30 minutes</small>', 'Posted to the folio today <small>a saved count posts at once</small>')
s = re.sub(r'<li><b>MB-X01 Grace-period poster</b> – [^<]*', '<li><b>MB-X01 Folio posting</b> – a saved count posts at once to the guest folio with GST (SAC 996331). When a guest delays payment, Front Office passes an allowance on the folio (FD-08).', s)
if s != o:
    wr(P, s); print('MB-01 updated; grace left', s.lower().count('grace'), 'dispute left', s.count('Dispute'))

# ---------------------------------------------------------------- MB-02 rooms
P = 'minibar/mb-02-room-minibar-status/index.html'
s = rd(P); o = s
s = s.replace('Save puts the lines in the posting queue – they post after the 30-minute grace period (MB-X01). Post now posts at once (departure check, guest at the desk).',
              'Save posts the lines to the guest folio at once (MB-X01). If the guest delays payment, Front Office passes an allowance.')
s = re.sub(r'<span class="pill hk-pill ml--disp">Disputed</span>', '', s)
s = re.sub(r'<a class="btn btn--sm" href="/minibar/mb-03-posting-queue/#mb-p02-[^"]*" data-leads-to="MB-P02">(?:<svg.*?</svg>)?Dispute a line</a>',
           '<a class="btn btn--sm" href="/minibar/mb-o01-minibar-voucher/" data-leads-to="MB-O01">Voucher</a>', s, flags=re.S)
s = s.replace('<th scope="col"><span class="sr-only">Dispute</span></th>', '<th scope="col"><span class="sr-only">Voucher</span></th>')
if 'class="mr-find"' not in s:
    s = s.replace('<div class="hfilter__grid"><label class="hf-f"><span class="hf-f__l">Floor</span>',
                  '<div class="hfilter__grid"><label class="hf-f"><span class="hf-f__l">Room</span><input class="hf-f__c" type="search" name="room" placeholder="Room no. or guest" aria-label="Search room number or guest name"></label><label class="hf-f"><span class="hf-f__l">Floor</span>', 1)
    # a room search box always visible on the view bar
    s = s.replace('<div class="mr-filt" role="group" aria-label="Floor and room type">',
                  '<form class="mr-find" role="search" action="#flow-filter" method="get"><label class="sr-only" for="mr-q">Search room</label><input class="field__input" id="mr-q" type="search" name="q" placeholder="Search room no. or guest" autocomplete="off"></form><div class="mr-filt" role="group" aria-label="Floor and room type">', 1)
if 'value="remove"' not in s:
    s = s.replace('<span class="check__box"></span>Restore</label></div></fieldset>',
                  '<span class="check__box"></span>Restore</label><label class="check check--radio"><input class="check__input" type="radio" name="lock_action" value="remove" required><span class="check__box"></span>Remove minibar (empty and take out)</label></div></fieldset>', 1)
    s = s.replace('<option>Management</option></select></div></div> <div class="field " data-fw="s"><label class="field__label" for="p04-u">',
                  '<option>Management</option><option>Room without a minibar (removed)</option></select></div></div> <div class="field " data-fw="s"><label class="field__label" for="p04-u">', 1)
    s = s.replace('creates a task for the minibar attendant to lock the minibar or remove the alcohol.</p>',
                  'creates a task for the minibar attendant to lock the minibar, remove the alcohol or take the minibar out (Remove: the items go back to the minibar store and the room is left out of counts until it is restored).</p>', 1)
    s = s.replace('<h2 class="modal__title" id="mb-p04-t">Lock / unlock minibar', '<h2 class="modal__title" id="mb-p04-t">Lock, unlock or remove minibar', 1)
    s = s.replace('>Lock / unlock minibar</a>', '>Lock / remove minibar</a>', 1)
s = re.sub(r'<a class="btn ph-ic" href="/minibar/mb-04-replenishment/" data-leads-to="MB-04">(?:<svg.*?</svg>)?Replenishment</a>', '', s, flags=re.S)
if s != o:
    wr(P, s); print('MB-02 updated; dispute left', len(re.findall('Dispute|Disputed', s)))
c = rd('minibar/mb-02-room-minibar-status/mb-02-room-minibar-status.css')
if '.mr-find' not in c:
    c += '\n/* 2026-12-06 – room search on the view bar */\n.mr-find{flex:0 0 220px}\n.mr-find .field__input{height:36px;width:100%}\n@media (max-width:760px){.mr-find{flex-basis:100%}}\n'
    wr('minibar/mb-02-room-minibar-status/mb-02-room-minibar-status.css', c)

# ---------------------------------------------------------------- carts (43)
for P in ['minibar/mb-05-minibar-store-and-cart-stock/index.html', 'minibar/mb-06-expiry-tracking/index.html', 'minibar/mb-08-minibar-stock-count/index.html',
          'minibar/mb-r04-stock-and-variance/index.html', 'minibar-setup/mbs-06-stock-levels-expiry-and-count/index.html', 'minibar/mb-09-minibar-reports/index.html',
          'minibar/mb-01-minibar-dashboard/index.html']:
    s = rd(P); o = s
    s = drop_cols(s, {'Cart A', 'Cart B'})
    s = opt_drop(s, ['Cart A', 'Cart B'])
    s = s.replace('Minibar store, Cart A, Cart B', 'Minibar store, In rooms')
    s = s.replace(' · Cart A floors 1–2 (Joby Thomas) · Cart B floors 3–5 (evening, Anoop K)', '')
    s = s.replace('Cart A (floors 1–2)', 'Minibar store')
    s = s.replace(' and fruit juice FJ-0815 on Cart A: Joby Thomas swaps them on today’s refill round (Replenishment MB-04).', ': the minibar attendant swaps them on today’s refill round.')
    s = s.replace('a swap task is created for rooms and carts', 'a swap task is created for the rooms')
    s = s.replace('Swap list created 6 rooms and Cart A – the task is on today’s refill round for Joby Thomas.', 'Swap list created for 6 rooms – the task is on today’s refill round of the minibar attendant.')
    s = s.replace('Minibar Store &amp; Cart Stock', 'Minibar Store Stock').replace('Minibar store and cart stock', 'Minibar store stock')
    if s != o:
        wr(P, s); print(P.split('/')[1][:6], 'carts left', len(re.findall(r'Cart [AB]', s)))

# ---------------------------------------------------------------- MB-06 expiry write-off window (50)
P = 'minibar/mb-06-expiry-tracking/index.html'
s = rd(P)
if 'id="mb-wo"' not in s:
    rows = re.findall(r'<tr class="ex-r[^"]*">.*?</tr>', s, re.S)
    # every Write off button opens the write-off request for that batch
    def wo(m):
        return '<a class="btn btn--sm btn--primary" href="#mb-wo" data-leads-to="MB-P10">Write off</a>'
    s = re.sub(r'<a class="btn btn--sm btn--primary" href="/minibar/mb-05-minibar-store-and-cart-stock/#p06-ex-[^"]*" data-leads-to="MB-P06">(?:<svg.*?</svg>)?Write off</a>', wo, s, flags=re.S)
    REQ = [('EWO-2026-0019', 'Chocolate bar 40 g · CB-0710', '20 Oct 2026', '2', '₹160.00', 'Waiting for the Housekeeper', 'Asha Varghese, 22 Oct 07:50', 'hk'),
           ('EWO-2026-0018', 'Instant noodles 70 g · IN-0702', '18 Oct 2026', '4', '₹220.00', 'Waiting for the GM', 'Approved by Sunita Rao (Executive Housekeeper), 21 Oct', 'gm'),
           ('EWO-2026-0017', 'Cookies 75 g · CK-0611', '12 Oct 2026', '6', '₹420.00', 'Approved – discarded, stock reduced', 'GM Vivek Menon, 13 Oct · stock −6', 'ok')]
    PILL = {'hk': 'ml--pend', 'gm': 'ml--rev', 'ok': 'ml--post'}
    trs = ''.join('<tr><td class="dt__td" data-label="Request" data-t><strong>%s</strong></td><td class="dt__td" data-label="Item / batch">%s</td><td class="dt__td nw" data-label="Expiry date">%s</td>'
                  '<td class="dt__td dt__td--right num" data-label="Quantity">%s</td><td class="dt__td dt__td--right num" data-label="Value at cost">%s</td>'
                  '<td class="dt__td" data-label="Status"><span class="pill hk-pill %s">%s</span><span class="fd-sub">%s</span></td>'
                  '<td class="dt__td" data-a>%s</td></tr>' % (r[0], r[1], r[2], r[3], r[4], PILL[r[7]], r[5], r[6],
                  ('<a class="btn btn--sm btn--primary" href="#mb-wo-ok" data-leads-to="MB-X04">Approve</a> <a class="btn btn--sm" href="#mb-wo-no">Reject</a>' if r[7] != 'ok' else '<a class="btn btn--sm" href="/minibar/mb-r05-expiry-write-offs/#rep-filters" data-leads-to="MB-R05">Report</a>'))
                  for r in REQ)
    sec = ('<section class="la-card mb-wo" id="mb-wo-list" data-code="MB-06-writeoff" aria-labelledby="mb-wo-t"><div class="rps-sechead"><div><h3 class="la-card__t" id="mb-wo-t">Expiry write-off requests <small>Housekeeper → GM approval, then discarded and reduced from stock</small></h3></div>'
           '<a class="btn btn--primary" href="#mb-wo">' + SVG % 'plus' + 'New write-off</a></div>'
           '<div class="s-scroll"><table class="dt__table dt--hug" data-mc><caption class="sr-only">Expiry write-off requests</caption><thead><tr><th scope="col">Request</th><th scope="col">Item / batch</th><th scope="col">Expiry date</th>'
           '<th scope="col" class="dt__th--right">Quantity</th><th scope="col" class="dt__th--right">Value at cost</th><th scope="col">Status</th><th scope="col"><span class="sr-only">Actions</span></th></tr></thead><tbody>' + trs + '</tbody></table></div></section>')
    k = s.find('<details class="hk-sys">')
    s = s[:k] + sec + s[k:]
    opts = ''.join('<option>%s</option>' % re.sub(r'<[^>]+>', ' ', re.search(r'data-label="Item / batch"[^>]*>(.*?)</td>', r, re.S).group(1)).strip().replace('  ', ' · ') for r in rows)
    modal = ('<div class="modal" id="mb-wo" data-code="MB-P10" role="dialog" aria-modal="true" aria-labelledby="mb-wo-tt"><a class="modal__backdrop" href="#main" aria-label="Close without saving" tabindex="-1"></a>'
             '<form class="modal__box" action="#mb-wo-sent" method="get"><div class="modal__head"><div><h2 class="modal__title" id="mb-wo-tt">Expiry write-off <span class="code-chip">MB-P10</span></h2>'
             '<p class="modal__desc">Write off items found expired (by expiry date). The request goes to the Housekeeper, then to the GM; once approved the items are discarded and reduced from stock.</p></div>'
             '<a class="modal__close" href="#main" aria-label="Close">' + SVG % 'x' + '</a></div><div class="modal__body"><div class="s-grid2">'
             '<div class="field" data-fw="l"><label class="field__label" for="wo-i">Item / batch <span class="field__req">*</span></label><select class="field__input field__input--select" id="wo-i" name="batch" required>' + opts + '</select></div>'
             '<div class="field" data-fw="s"><label class="field__label" for="wo-d">Expiry date</label><input class="field__input" id="wo-d" type="date" name="expiry" value="2026-10-20"></div>'
             '<div class="field" data-fw="s"><label class="field__label" for="wo-l">Found at</label><select class="field__input field__input--select" id="wo-l" name="location"><option>Minibar store</option><option>In rooms</option></select></div>'
             '<div class="field" data-fw="s"><label class="field__label" for="wo-q">Quantity <span class="field__req">*</span></label><input class="field__input" id="wo-q" type="number" name="qty" min="1" value="2" required></div>'
             '<div class="field field--wide"><label class="field__label" for="wo-n">Note</label><input class="field__input" id="wo-n" name="note" placeholder="e.g. found in the store count, packs swollen"></div>'
             '<div class="field field--wide"><span class="field__label">Approval</span><ol class="mb-wo-steps"><li><b>1</b>Housekeeper (Executive Housekeeper)</li><li><b>2</b>GM</li><li><b>3</b>Discarded – stock reduced, value to MB-R05</li></ol></div>'
             '</div></div><div class="modal__foot"><a class="btn" href="#main">Cancel</a><button class="btn btn--primary" type="submit">Send for approval</button></div></form></div>')
    toasts = ''.join('<div class="fd-toast" id="%s" role="status" aria-live="polite"><div class="fd-toast__text">%s<small>%s</small></div><a class="fd-toast__x" href="#main" aria-label="Dismiss">%s</a></div>' % (i, a, b, SVG % 'x') for i, a, b in [
        ('mb-wo-sent', 'Write-off sent for approval', 'The Housekeeper is told; after the GM approves, the items are discarded and reduced from stock.'),
        ('mb-wo-ok', 'Write-off approved', 'Next approver told; at the GM approval the items are discarded, the stock is reduced and the value goes to the expiry write-offs report (MB-R05).'),
        ('mb-wo-no', 'Write-off rejected', 'The request goes back to the minibar attendant with the reason; the stock does not change.')])
    k = s.find('</main>')
    s = s[:k] + modal + toasts + s[k:]
    s = s.replace('Write off opens the stock adjustment with the reason Expired; the value at cost goes to the expiry write-offs report (MB-R05).',
                  'Write off opens the expiry write-off request (MB-P10): Housekeeper, then GM approve; then the items are discarded, the stock is reduced and the value at cost goes to the expiry write-offs report (MB-R05).')
    wr(P, s)
    c = rd('minibar/mb-06-expiry-tracking/mb-06-expiry-tracking.css')
    c += ('\n/* 2026-12-06 – expiry write-off requests */\n.mb-wo{margin-top:16px}\n.mb-wo-steps{list-style:none;margin:0;padding:0;display:flex;gap:8px;flex-wrap:wrap}\n'
          '.mb-wo-steps li{display:flex;align-items:center;gap:8px;padding:6px 12px;border:1px solid var(--line);border-radius:999px;font-size:12.5px}\n'
          '.mb-wo-steps b{display:grid;place-items:center;width:20px;height:20px;border-radius:50%;background:var(--em-600);color:#fff;font-size:11px}\n')
    wr('minibar/mb-06-expiry-tracking/mb-06-expiry-tracking.css', c)
    print('MB-06 write-off window added')

# ---------------------------------------------------------------- MBS-04 / MBS-01: no grace period
P = 'minibar-setup/mbs-04-posting-and-late-charge-rules/index.html'
s = rd(P); o = s
m = re.search(r'<div class="field" data-fw="x"><label class="field__label" for="m4-g">Grace period', s)
if m:
    a, b = span(s, m.start(), 'div')
    s = s[:a] + s[b:]
s = s.replace('A departure check posts at once, without the grace period.', 'A count posts at once to the guest folio; a delayed payment is handled by Front Office with an allowance.')
s = s.replace('posts after a 30-minute grace period, at once on a departure check', 'posts a saved count at once')
if s != o:
    wr(P, s); print('MBS-04 grace left', s.lower().count('grace'))
P = 'minibar-setup/mbs-01-minibar-setup-home/index.html'
s = rd(P); o = s
s = s.replace('Grace period 30 min · departure check on', 'Posts at once · departure check on')
if s != o:
    wr(P, s)

# ---------------------------------------------------------------- MB-09: removed reports and dispute wording
P = 'minibar/mb-09-minibar-reports/index.html'
s = rd(P); o = s
for code in ('MB-R02', 'MB-R03', 'MB-R07'):
    s = re.sub(r'\s*<article class="rep-row" data-code="%s-tile">.*?</article>' % code, '', s, flags=re.S)
s = re.sub(r'(<label for="rp-(\d)">([^<]*)<span class="stabs__n">)\d+', lambda m: m.group(1) + str(len(re.findall(r'data-code="MB-R\d\d-tile"', re.findall(r'<section class="stabs__panel"[^>]*>.*?</section>', s, re.S)[int(m.group(2)) - 1]))), s)
if s != o:
    wr(P, s); print('MB-09 tiles left', re.findall(r'data-code="(MB-R\d\d)-tile"', s)[:8])

# ---------------------------------------------------------------- second pass (pills with icons, cart pop-up, empty Cost tab)
P = 'minibar/mb-02-room-minibar-status/index.html'
s = rd(P); o = s
s = re.sub(r'(<td class="dt__td nw" data-label="Posting status"[^>]*>)<span class="pill hk-pill ml--disp">(?:<svg.*?</svg>)?Disputed</span>', r'\1<span class="pill hk-pill ml--post">Posted</span>', s, flags=re.S)
s = re.sub(r'<span class="pill hk-pill ml--disp">(?:<svg.*?</svg>)?Disputed</span>', '', s, flags=re.S)
if s != o:
    wr(P, s)
P = 'minibar/mb-05-minibar-store-and-cart-stock/index.html'
s = rd(P); o = s
s = s.replace('<option value="cart">Cart A / Cart B</option>', '')
s = re.sub(r'<div class="fd-toast" id="t-cart".*?</div><a class="fd-toast__x"[^>]*>.*?</a></div>', '', s, flags=re.S)
s = re.sub(r'<a class="btn[^"]*" href="#t-cart"[^>]*>.*?</a>', '', s, flags=re.S)
if s != o:
    wr(P, s)
P = 'minibar/mb-06-expiry-tracking/index.html'
s = rd(P); o = s
s = s.replace('6 rooms and Cart A – the task is on today’s refill round for Joby Thomas.', '6 rooms – the task is on today’s refill round of the minibar attendant.')
if s != o:
    wr(P, s)
P = 'minibar/mb-09-minibar-reports/index.html'
s = rd(P); o = s
if '<span class="stabs__n">0' in s:
    m = re.search(r'<label for="rp-(\d)">([^<]*)<span class="stabs__n">0</span></label>', s)
    n, name = m.group(1), m.group(2)
    s = re.sub(r'\s*<input type="radio" name="rp" id="rp-%s"[^>]*>' % n, '', s)
    s = s.replace(m.group(0), '')
    s = re.sub(r'\s*<section class="stabs__panel" aria-label="%s">.*?</section>' % re.escape(name), '', s, count=1, flags=re.S)
if s != o:
    wr(P, s)
for P, pat in [('minibar/mb-02-room-minibar-status/index.html', 'Disput'), ('minibar/mb-05-minibar-store-and-cart-stock/index.html', r'Cart [AB]'), ('minibar/mb-06-expiry-tracking/index.html', r'Cart [AB]'), ('minibar/mb-09-minibar-reports/index.html', 'stabs__n">0')]:
    print(P.split('/')[1][:5], 'left', len(re.findall(pat, rd(P))))

# ---------------------------------------------------------------- third pass: cart counts, voucher, report text
def edit(P, fn):
    s = rd(P); n = fn(s)
    if n != s:
        wr(P, n)
    return n
edit('minibar/mb-01-minibar-dashboard/index.html', lambda s: re.sub(r'after each check the refill lines and the cart pick list are rebuilt \(MB-04\)\.', 'after each check the refill lines are rebuilt for the minibar attendant.', s))
edit('minibar/mb-05-minibar-store-and-cart-stock/index.html', lambda s: re.sub(r'<li>Store stock moves: store issue from Stores \(\+\), cart load \(store → cart\), cart return \(cart → store\), room refills \(cart → rooms\),',
                                                                              '<li>Store stock moves: store issue from Stores (+), room refills (store → rooms),', s))
def mb08(s):
    s = re.sub(r'<label class="check"><input class="check__input" type="checkbox" name="scope" value="carts"[^>]*><span class="check__box"></span>Carts A and B</label>', '', s)
    s = re.sub(r'<tr\b[^>]*>(?:(?!</tr>).)*?data-label="Location"[^>]*>Carts</td>.*?</tr>', '', s, flags=re.S)
    return s
edit('minibar/mb-08-minibar-stock-count/index.html', mb08)
edit('minibar/mb-o03-count-sheet/index.html', lambda s: re.sub(r"<tr class='o1-grp'><th colspan='5'>Carts A and B</th></tr>.*?(?=<tr class='o1-grp'>|</tbody>)", '', s, flags=re.S))
edit('minibar/mb-o01-minibar-voucher/index.html', lambda s: s.replace('Status: Disputed – 22 Oct 08:20', 'Status: Posted – 22 Oct 08:20'))
edit('minibar/mb-r01-minibar-sales/index.html', lambda s: s.replace('(posted, disputed and late charges)', '(posted and late charges)'))
for d in ['mb-01-minibar-dashboard', 'mb-05-minibar-store-and-cart-stock', 'mb-08-minibar-stock-count', 'mb-o01-minibar-voucher', 'mb-o03-count-sheet', 'mb-r01-minibar-sales']:
    t = re.sub(r'mb-05-minibar-store-and-cart-stock|<svg.*?</svg>|id="cart-loaded"', '', rd('minibar/%s/index.html' % d), flags=re.S)
    print(d[:5], len(re.findall(r'\b[Cc]arts?\b|[Gg]race|[Dd]ispute', t)))

# fourth pass (applied with sed on 2026-12-06): ' · cart A N · rooms ' -> ' · rooms ' in MB-05 pop-ups; 'the store, the carts and the rooms' -> 'the store and the rooms' in MB-08
