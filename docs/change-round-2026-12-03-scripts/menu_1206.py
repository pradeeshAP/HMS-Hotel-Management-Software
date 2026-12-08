"""Menu pass of 2026-12-06 (client notes 1, 17, 24, 31, 33, 47, 57, 61-64, 68, 70, 78, 79, 82, 86, 92, 103, 115, 118, 132, 139, 142, 161-163):
* Back Office is split: Materials Management (Purchase, Stores), Finance (Finance, General Ledger, Cost Control, Tax, Analytics, MIS), HR.
* Shift Handover (CM-08) leaves Reputation, Laundry, Minibar, Lost & Found, Cost Control, General Ledger and Tax (Finance keeps one).
* Laundry: Dashboard, Guest Laundry, Laundry Management, Reports. Linen group -> Housekeeping Inventory. Restaurant: Tables -> Outlet, Table Booking goes.
* Banquets: Event Day leaves the menu (it is inside the Function Prospects). Purchase: Vendors (PRS-01) added; Setup item opens PRS-02.
* Front Desk: Out of Order (HK-11) and Guest Service Request (HK-12). Housekeeping: Planning -> Housekeeping Planning. Engineering: HLP & Meters, External Work Orders.
* Flash Report, Manager's Report and Guest Statistics move to the Front Desk Reports group. Management: GM Desk added.
* Key Control Log (HK-R12) and Technician Productivity (MT-R07) reports are removed."""
import os, re, sys, glob
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import ROOT, rd, wr
from retire import retire, pages
import rep

ICON = '<svg class="icon" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#%s"/></svg>'


def esc(t):
    return t.replace('&amp;', '&').replace('&', '&amp;')


def item(code, label, title, icon, href, nl, pad='            '):
    return (f'{pad}<a class="nav__item" href="{href}" data-nav="{code}" title="{esc(title)}">{nl}{pad}  {ICON % icon}{nl}'
            f'{pad}  <span class="nav__label">{esc(label)}</span>{nl}{pad}</a>{nl}')


def group_re(g):
    return re.compile(r'( *)<details class="nav__sub" data-group="%s"[^>]*>.*?</details>\r?\n' % re.escape(g), re.S)


def item_re(code):
    return re.compile(r' *<a class="nav__item[^"]*" href="[^"]*" data-nav="%s"[^>]*>.*?</a>\r?\n' % re.escape(code), re.S)


def edit_group(h, g, fn):
    m = group_re(g).search(h)
    if not m:
        return h
    return h[:m.start()] + fn(m.group(0)) + h[m.end():]


def rm(h, g, code):
    return edit_group(h, g, lambda b: item_re(code).sub('', b, count=1))


def has(h, g, code):
    m = group_re(g).search(h)
    return bool(m) and ('data-nav="%s"' % code) in m.group(0)


def add(h, g, after, new, nl):
    """new: list of item() strings; after: data-nav code to insert after (None = at the end of the group)"""
    def f(b):
        if after:
            im = item_re(after).search(b)
            pos = im.end() if im else b.rfind('</div>')
        else:
            pos = b.rfind('</div>')
        return b[:pos] + ''.join(new) + b[pos:]
    return edit_group(h, g, f)


def before(h, g, code, new, nl):
    def f(b):
        im = item_re(code).search(b)
        pos = im.start() if im else b.rfind('</div>')
        return b[:pos] + ''.join(new) + b[pos:]
    return edit_group(h, g, f)


def relabel(h, g, code, label):
    def f(b):
        m = item_re(code).search(b)
        if not m:
            return b
        blk = m.group(0)
        blk2 = re.sub(r'(<span class="nav__label">)[^<]*', lambda x: x.group(1) + esc(label), blk, count=1)
        blk2 = re.sub(r'title="[^"]*"', 'title="%s"' % esc(label), blk2, count=1)
        return b[:m.start()] + blk2 + b[m.end():]
    return edit_group(h, g, f)


def fix(h, rel):
    if 'data-group="setup"' not in h or 'data-group="reservations"' not in h:
        return h
    nl = '\r\n' if '\r\n' in h else '\n'
    # shift handover: one for Finance
    for g in ('rpm', 'laundry', 'minibar', 'lostfound', 'cost-control', 'general-ledger', 'tax'):
        h = rm(h, g, 'CM-08')
    # laundry
    for c in ('LA-06', 'LA-08', 'LA-09'):
        h = rm(h, 'laundry', c)
    if not has(h, 'laundry', 'LA-12'):
        h = add(h, 'laundry', 'LA-02', [item('LA-12', 'Laundry Management', 'Laundry Management', 'layers', '/laundry/la-12-laundry-management/', nl)], nl)
    # linen group name
    h = re.sub(r'(<details class="nav__sub" data-group="linen"[^>]*>\s*<summary class="nav__item nav__group">)Linen', r'\1Housekeeping Inventory', h)
    # restaurant / banquets
    h = rm(h, 'restaurant', 'RT-08')
    h = relabel(h, 'restaurant', 'RT-02', 'Outlet')
    h = rm(h, 'banquets', 'BQ-07')
    # engineering
    h = relabel(h, 'engineering', 'MT-09', 'HLP & Meters')
    if not has(h, 'engineering', 'MT-16'):
        h = add(h, 'engineering', 'MT-04', [item('MT-16', 'External Work Orders', 'External Work Orders', 'wrench', '/engineering-and-maintenance/mt-16-external-work-orders/', nl)], nl)
    # housekeeping
    h = relabel(h, 'housekeeping', 'HK-18', 'Housekeeping Planning')
    # front desk: out of order + guest service request
    if not has(h, 'front-desk', 'HK-11'):
        h = before(h, 'front-desk', 'FD-39', [item('HK-11', 'Out of Order', 'Out of Order and Out of Service', 'alert', '/housekeeping/hk-11-out-of-order-out-of-service/', nl),
                                              item('HK-12', 'Guest Service Request', 'Guest Service Request', 'clipboard-list', '/housekeeping/hk-12-guest-service-status/', nl)], nl)
    # analytics -> front desk reports
    moved = []
    for c, lab, t, ic, hr in (('AN-03', 'Flash Report', 'Flash Report', 'trending-up', '/analytics-and-reports/an-03-flash-report/'),
                              ('AN-04', "Manager's Report", "Manager's Report", 'file-text', '/analytics-and-reports/an-04-manager-s-report/'),
                              ('AN-06', 'Guest Statistics', 'Guest Statistics', 'users', '/analytics-and-reports/an-06-guest-statistics/')):
        h = rm(h, 'an', c)
        if not has(h, 'fd-reports', c):
            moved.append(item(c, lab, t, ic, hr, nl))
    if moved:
        h = add(h, 'fd-reports', None, moved, nl)
    # GM desk
    if not has(h, 'da', 'DA-10'):
        h = before(h, 'da', 'DA-02', [item('DA-10', 'GM Desk', 'GM Desk – all dashboards', 'gauge', '/dashboards-and-approvals/da-10-gm-desk/', nl)], nl)
    # purchase: vendors under Purchase; the setup item opens the categories
    if not has(h, 'purchase', 'PRS-01'):
        h = add(h, 'purchase', 'PR-01', [item('PRS-01', 'Vendors', 'Vendors – Vendor Master', 'users', '/purchase-setup/prs-01-vendor-master/', nl)], nl)
    h = re.sub(r'(<a class="nav__item[^"]*" href=")/purchase-setup/prs-01-vendor-master/(" data-nav=")PRS-01("[^>]*title=")Purchase Setup[^"]*("[^>]*>)',
               lambda m: m.group(1) + '/purchase-setup/prs-02-vendor-categories/' + m.group(2) + 'PRS-02' + m.group(3) + 'Purchase Setup – Categories' + m.group(4), h)
    if rel == 'purchase-setup/prs-01-vendor-master/index.html':
        # the page now belongs to the Purchase group
        h = re.sub(r'(<details class="nav__sub" data-group="setup")( open)?', r'\1', h)
        h = re.sub(r'(<details class="nav__sub" data-group="purchase")( open)?', r'\1 open', h)
        h = re.sub(r'<a class="nav__item is-active"( href="/purchase-setup/prs-02-vendor-categories/")', r'<a class="nav__item"\1', h)
        h = re.sub(r'(<a class="nav__item[^"]*"[^>]*data-nav="PRS-02"[^>]*?) aria-current="page"', r'\1', h)
        h = h.replace('<a class="nav__item" href="/purchase-setup/prs-01-vendor-master/" data-nav="PRS-01" title="Vendors – Vendor Master">',
                      '<a class="nav__item is-active" href="/purchase-setup/prs-01-vendor-master/" data-nav="PRS-01" aria-current="page" title="Vendors – Vendor Master">')
    if rel == 'dashboards-and-approvals/da-10-gm-desk/index.html':
        h = re.sub(r'<a class="nav__item is-active"( href="/dashboards-and-approvals/da-02-gm-dashboard/")', r'<a class="nav__item"\1', h)
        h = re.sub(r'(<a class="nav__item"[^>]*data-nav="DA-02"[^>]*?) aria-current="page"', r'\1', h)
        h = h.replace('<a class="nav__item" href="/dashboards-and-approvals/da-10-gm-desk/" data-nav="DA-10" title="GM Desk – all dashboards">',
                      '<a class="nav__item is-active" href="/dashboards-and-approvals/da-10-gm-desk/" data-nav="DA-10" aria-current="page" title="GM Desk – all dashboards">')
    return h


# ---- reports leaving the libraries ------------------------------------------------------------------------------
for lib, codes in (('housekeeping/hk-21-housekeeping-reports/index.html', ['HK-R12']), ('engineering-and-maintenance/mt-13-engineering-reports/index.html', ['MT-R07'])):
    s = rd(lib)
    for c in codes:
        s = re.sub(r'\s*<article class="rep-row" data-code="%s-tile">.*?</article>' % c, '', s, flags=re.S)
    n = len(re.findall(r'<article class="rep-row"', s))
    s = re.sub(r'(All reports<span class="stabs__n">)\d+', lambda m: m.group(1) + str(n), s, count=1)
    wr(lib, s)
for c in ('HK-R12', 'MT-R07', 'LA-R07', 'LA-R08', 'MB-R02', 'MB-R03', 'MB-R07', 'LF-R04', 'LF-R05', 'LN-R05', 'RT-R08', 'RT-R10', 'BQ-R04'):
    rep.drop(c)
if os.path.isdir(os.path.join(ROOT, 'housekeeping/hk-r12-key-control-log')) or os.path.isdir(os.path.join(ROOT, 'engineering-and-maintenance/mt-r07-technician-productivity')):
    retire({'/housekeeping/hk-r12-key-control-log/': '/housekeeping/hk-21-housekeeping-reports/',
            '/engineering-and-maintenance/mt-r07-technician-productivity/': '/engineering-and-maintenance/mt-13-engineering-reports/'}, tag='2026-12-06-menu')

# ---- sidebars --------------------------------------------------------------------------------------------------------
n = 0
for f in pages():
    rel = os.path.relpath(f, ROOT).replace(os.sep, '/')
    if rel.startswith(('dev-tools/', 'MY WORK/', 'sample-designs/')) and False:
        continue
    s = open(f, encoding='utf8', errors='surrogateescape', newline='').read()
    if 'data-group="setup"' not in s:
        continue
    t = fix(s, rel)
    if t != s:
        open(f, 'w', encoding='utf8', errors='surrogateescape', newline='').write(t); n += 1
print('sidebars changed in', n)

# ---- horizontal menu categories -------------------------------------------------------------------------------------
P = os.path.join(ROOT, 'js/theme/theme-studio.js')
j = open(P, encoding='utf8').read()
if '"mm"' not in j:
    j = j.replace('groups: ["restaurant", "kitchen", "banquets"]', 'groups: ["restaurant", "banquets", "kitchen"]')
    old = re.search(r'    \{ id: "bo", label: "Back Office".*?\n', j).group(0)
    new = ('    { id: "mm", label: "Materials Management", icon: "package", groups: ["purchase", "stores"], blurb: "Vendors, requisitions, quotations, purchase orders, receiving and stores." },\n'
           '    { id: "fin", label: "Finance", icon: "briefcase", groups: ["finance", "general-ledger", "cost-control", "tax", "an", "ms"], blurb: "Receivables, payables, banking, the ledger, cost control, tax, analytics and MIS." },\n'
           '    { id: "hr", label: "HR", icon: "users", groups: ["hr"], blurb: "People, duty roster, attendance, leave and payroll." },\n')
    j = j.replace(old, new)
    j = j.replace('groups: ["da", "an", "ms", "ow"], blurb: "Dashboards and approvals, analytics, MIS and budgets, owner app."', 'groups: ["da", "ow"], blurb: "GM Desk, dashboards and approvals, owner app."')
    open(P, 'w', encoding='utf8').write(j)
print('categories ok')
