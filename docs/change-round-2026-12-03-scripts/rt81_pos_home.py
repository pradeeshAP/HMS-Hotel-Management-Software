"""Item 81 – POS Home shows only sales, revenue, yesterday and today, and outlet-wise figures.
Hero: today's sales, revenue and yesterday; cards "Today and yesterday" (sales, revenue, bills, covers, average check)
and "By outlet" (today so far, open checks, yesterday). The shift form moves into an "Open shift" pop-up (header button);
messages and outlet status are dropped. Re-running rebuilds the content between the header and the system notes.
Revenue = sales without GST (5 % on F&B)."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

SVG = '<svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#%s"/></svg>'


def inr(v):
    neg = v < 0; v = abs(v)
    whole = int(round(v * 100)) // 100; paise = int(round(v * 100)) % 100
    s = str(whole)
    if len(s) > 3:
        h, t = s[:-3], s[-3:]
        parts = []
        while len(h) > 2:
            parts.insert(0, h[-2:]); h = h[:-2]
        if h: parts.insert(0, h)
        s = ','.join(parts) + ',' + t
    return ('−' if neg else '') + '₹%s.%02d' % (s, paise)


# outlet: today settled, bills, covers, open checks (n, value), yesterday sales, bills, covers, opens
OUT = [('Travancore Restaurant', 'TRV', 4930.00, 3, 18, (5, 6137.00), 186420.00, 398, 412, 'open – breakfast'),
       ('In-room Dining', 'IRD', 0.00, 0, 0, (4, 2972.00), 41250.00, 63, 71, 'open – 24 hours'),
       ('Seafood Grill', 'SFG', 0.00, 0, 0, (0, 0.00), 112860.00, 61, 148, 'opens 19:00'),
       ('Cochin Trade Bar', 'BAR', 0.00, 0, 0, (0, 0.00), 96340.00, 184, 210, 'opens 11:00'),
       ('Pool Café', 'POOL', 0.00, 0, 0, (0, 0.00), 18730.00, 52, 75, 'opens 10:00')]
T = sum(o[2] for o in OUT); TB = sum(o[3] for o in OUT); TC = sum(o[4] for o in OUT)
Y = sum(o[6] for o in OUT); YB = sum(o[7] for o in OUT); YC = sum(o[8] for o in OUT)
YSAME = 5240.00  # yesterday by 09:44 (Travancore breakfast)
OPEN_N = sum(o[5][0] for o in OUT); OPEN_V = sum(o[5][1] for o in OUT)
net = lambda v: v / 1.05

P = 'restaurant-pos/rt-01-pos-home/index.html'
s = rd(P)
a = s.find('<section class="hkh" aria-labelledby="rt-hello"')
b = s.find('<details class="hk-sys">', a)
assert a > 0 and b > a
old = s[a:b]
form = re.search(r'<form class="lf-card" action="/restaurant-pos/rt-02-table-layout/" method="get" data-code="RT-01-shift">(.*?)</form>', s, re.S)
acts = re.search(r'<div class="la-acts">.*?</div>', old, re.S)
acts = acts.group(0) if acts else ''

hero = ('<section class="hkh" aria-labelledby="rt-hello" data-code="RT-01-greeting">\n'
        '              <div><span class="hkh__kick">Restaurant POS · all outlets · Thu 22 Oct 2026 · 09:44</span>\n'
        '                <h2 class="lfd-hello" id="rt-hello">Sales today and yesterday</h2>\n'
        '                <p class="hkh__lead"><b>%s</b> settled so far today (%d bills, %d covers) against <b>%s</b> by this time yesterday. '
        '%d checks are still open for <b>%s</b>. Yesterday closed at <b>%s</b>.</p>\n                %s</div>\n'
        '              <ul class="hkh__k"><li><b class="num">%s</b>sales today</li><li><b class="num">%s</b>revenue today</li><li><b class="num">%s</b>sales yesterday</li></ul>\n'
        '            </section>\n            ') % (inr(T), TB, TC, inr(YSAME), OPEN_N, inr(OPEN_V), inr(Y), acts, inr(T), inr(net(T)), inr(Y))

cmp_rows = [('Sales (with GST)', inr(T), inr(YSAME), inr(Y)),
            ('Revenue (without GST)', inr(net(T)), inr(net(YSAME)), inr(net(Y))),
            ('Bills settled', str(TB), '3', str(YB)),
            ('Covers', str(TC), '19', str(YC)),
            ('Average check per cover', inr(T / TC), inr(YSAME / 19), inr(Y / YC)),
            ('Open checks (not yet settled)', '%d · %s' % (OPEN_N, inr(OPEN_V)), '4 · ₹5,880.00', '0')]
cmp_body = ''.join('<tr><td class="dt__td" data-label="Figure" data-t><strong>%s</strong></td><td class="dt__td dt__td--right num" data-label="Today so far">%s</td>'
                   '<td class="dt__td dt__td--right num" data-label="Yesterday same time">%s</td><td class="dt__td dt__td--right num" data-label="Yesterday full day">%s</td></tr>' % r for r in cmp_rows)
out_body = ''
for name, code, t, tb, tc, (on, ov), y, yb, yc, st in OUT:
    out_body += ('<tr><td class="dt__td nw" data-label="Outlet" data-t><strong>%s</strong><span class="fd-sub">%s · %s</span></td>'
                 '<td class="dt__td dt__td--right num" data-label="Sales today">%s</td><td class="dt__td dt__td--right num" data-label="Revenue today">%s</td>'
                 '<td class="dt__td dt__td--right num" data-label="Covers today">%d</td><td class="dt__td dt__td--right num" data-label="Open checks">%s</td>'
                 '<td class="dt__td dt__td--right num" data-label="Sales yesterday">%s</td><td class="dt__td dt__td--right num" data-label="Revenue yesterday">%s</td>'
                 '<td class="dt__td dt__td--right num" data-label="Covers yesterday">%d</td></tr>'
                 ) % (name, code, st, inr(t), inr(net(t)), tc, ('%d · %s' % (on, inr(ov))) if on else '–', inr(y), inr(net(y)), yc)
out_body += ('<tr class="tot"><td class="dt__td" data-label="Outlet" data-t><strong>All outlets</strong></td><td class="dt__td dt__td--right num" data-label="Sales today"><strong>%s</strong></td>'
             '<td class="dt__td dt__td--right num" data-label="Revenue today"><strong>%s</strong></td><td class="dt__td dt__td--right num" data-label="Covers today"><strong>%d</strong></td>'
             '<td class="dt__td dt__td--right num" data-label="Open checks"><strong>%d · %s</strong></td><td class="dt__td dt__td--right num" data-label="Sales yesterday"><strong>%s</strong></td>'
             '<td class="dt__td dt__td--right num" data-label="Revenue yesterday"><strong>%s</strong></td><td class="dt__td dt__td--right num" data-label="Covers yesterday"><strong>%d</strong></td></tr>'
             ) % (inr(T), inr(net(T)), TC, OPEN_N, inr(OPEN_V), inr(Y), inr(net(Y)), YC)

cards = ('<section class="lf-card" data-code="RT-01-days"><h3 class="lf-card__t">' + SVG % 'calendar-range' + 'Today and yesterday <small>all outlets · revenue = sales without GST</small></h3>'
         '<div class="s-scroll"><table class="dt__table" data-code="RT-01-cmp" data-nosort data-mc><caption class="sr-only">Today and yesterday</caption><thead><tr><th scope="col">Figure</th><th scope="col" class="dt__th--right">Today so far</th><th scope="col" class="dt__th--right">Yesterday same time</th><th scope="col" class="dt__th--right">Yesterday full day</th></tr></thead><tbody>'
         + cmp_body + '</tbody></table></div></section>\n            '
         '<section class="lf-card" data-code="RT-01-outlets"><h3 class="lf-card__t">' + SVG % 'utensils' + 'By outlet <small>today so far and yesterday</small>'
         '<a class="btn btn--xs" href="/restaurant-pos/rt-r01-outlet-sales-summary/" data-leads-to="RT-R01" style="margin-left:auto">Outlet sales summary</a></h3>'
         '<div class="s-scroll"><table class="dt__table" data-code="RT-01-out" data-mc><caption class="sr-only">Sales by outlet</caption><thead><tr><th scope="col">Outlet</th><th scope="col" class="dt__th--right">Sales today</th><th scope="col" class="dt__th--right">Revenue today</th><th scope="col" class="dt__th--right">Covers today</th><th scope="col" class="dt__th--right">Open checks</th><th scope="col" class="dt__th--right">Sales yesterday</th><th scope="col" class="dt__th--right">Revenue yesterday</th><th scope="col" class="dt__th--right">Covers yesterday</th></tr></thead><tbody>'
         + out_body + '</tbody></table></div></section>\n            ')
s = s[:a] + hero + cards + s[b:]

# shift form as a pop-up
if form and 'id="rt01-shift"' not in s:
    s = s.replace('<div class="page-header__actions"></div>', '<div class="page-header__actions"><a class="btn" href="#rt01-shift" data-leads-to="RT-01-shift">' + SVG % 'log-in' + 'Open shift</a></div>', 1)
    body = form.group(1)
    body = body[body.find('<div class="s-grid2">'):]
    body = body.replace('<div class="la-add__a"><button class="btn btn--primary" type="submit">', '<div class="modal__foot"><a class="btn" href="#main">Cancel</a><button class="btn btn--primary" type="submit">')
    modal = ('<div class="modal" id="rt01-shift" data-code="RT-01-shift" role="dialog" aria-modal="true" aria-labelledby="rt01-shift-t"><a class="modal__backdrop" href="#main" aria-label="Close" tabindex="-1"></a>'
             '<form class="modal__box" action="/restaurant-pos/rt-02-table-layout/" method="get"><div class="modal__head"><div><h2 class="modal__title" id="rt01-shift-t">Outlet and shift</h2>'
             '<p class="modal__desc">Choose the outlet of this terminal and open the shift with the opening float.</p></div><a class="modal__close" href="#main" aria-label="Close">' + SVG % 'x' + '</a></div>'
             '<div class="modal__body">' + body.replace('<div class="modal__foot">', '</div><div class="modal__foot">', 1) + '</form></div>')
    k = s.find('</main>'); s = s[:k] + modal + s[k:]
wr(P, s)
print('RT-01 rebuilt', inr(T), inr(Y))
