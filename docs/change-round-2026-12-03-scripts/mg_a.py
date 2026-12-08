"""Items 147-169 (Management): Manager Dashboard (was GM Dashboard) with My Dashboard merged in, GM Desk, screens that are not required retire
(KPI Scorecards, Delegation, Briefing, Approval Reports, Ad-hoc Analysis, Owner alerts, Owner pack) together with their setup options,
portfolio hotel dropdown, Portfolio Performance Report."""
import os, re, sys, glob, shutil
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import ROOT, rd, wr, span, cut
from ui import svg, field, modal, ensure_flow_done
from retire import retire, pages
import rep, tbl


def banner(code, title, text, kind='info', icon='user-check'):
    return '<div class="fd-banner fd-banner--%s" data-code="%s">%s<div class="fd-banner__t"><strong>%s</strong>%s</div></div>' % (kind, code, svg(icon, 20), title, text)


def after_header(s, html):
    m = s.find('<main')
    k = s.find('</header>', m) + 9
    return s[:k] + '\n          ' + html + s[k:]


def drop_kpi(s, label):
    """remove the <li class="cc-kpi..."> that holds `label`"""
    k = s.find('>%s<' % label)
    if k < 0:
        return s
    a = s.rfind('<li', 0, k)
    b = s.find('</li>', k) + 5
    while a > 0 and s[a - 1] in ' \t':
        a -= 1
    if s[b:b + 2] == '\r\n':
        b += 2
    elif s[b:b + 1] == '\n':
        b += 1
    return s[:a] + s[b:]


# ===== setup screens: no options for what is not required any more ===========================================
# DAS-04: briefing section goes
P = 'dashboards-and-approvals-setup/das-04-alert-rules-and-briefing/index.html'
s = rd(P)
if 'DAS-04-briefing' in s:
    s, _ = cut(s, 'data-code="DAS-04-briefing"', 'section')
    s, _ = cut(s, 'id="das-04-add-briefing-section"', 'div')
    s, _ = cut(s, 'data-code="DA-X05"', 'li')
    for lab in ('Daily briefing', 'Briefing sections'):
        s = drop_kpi(s, lab)
    s = s.replace('Alert Rules &amp; Briefing', 'Alert Rules').replace('Alerts &amp; Briefing', 'Alerts').replace('Alert Rules & Briefing', 'Alert Rules').replace('Alerts & Briefing', 'Alerts')
    s = s.replace('Alert rules and briefing saved', 'Alert rules saved').replace('the alert engine uses the new rules from the next event; the briefing is built at the new time.', 'the alert engine uses the new rules from the next event.')
    s = s.replace('The alert engine uses the new rules from the next event; the briefing is built at the new time.', 'The alert engine uses the new rules from the next event.')
    wr(P, s)
for f in glob.glob(ROOT + '/dashboards-and-approvals-setup/**/*.html', recursive=True):
    rel = os.path.relpath(f, ROOT).replace(os.sep, '/')
    t = rd(rel)
    o = t
    t = t.replace('Alerts &amp; Briefing', 'Alerts').replace('Alert Rules &amp; Briefing', 'Alert Rules')
    if t != o:
        wr(rel, t)
# DAS-01: delegation column and switch go
P = 'dashboards-and-approvals-setup/das-01-approval-types-and-escalation/index.html'
s = rd(P)
if 'name="delegation"' in s:
    k = s.find('name="delegation"')
    a = s.rfind('<div class="field', 0, k)
    a2, b2 = span(s, a, 'div')
    s = s[:a2] + s[b2:]
    for tm in tbl.TABLE.finditer(s):
        t0 = tm.group(0)
        if 'data-label="Delegation"' in t0 or '>Delegation<' in t0:
            t = tbl.plain(t0)
            hd = tbl.cells(tbl.ROW.search(t).group(0))
            idx = [i for i, c in enumerate(hd) if 'Delegation' in re.sub(r'<[^>]+>', '', c[3])]
            if idx:
                t = tbl.drop_col(t, idx[0])
                s = s[:tm.start()] + t + s[tm.end():]
            break
    wr(P, s)
    tbl.tool_run(P)
# DAS-03 / ANS-05 wording
P = 'dashboards-and-approvals-setup/das-03-kpi-definitions-and-targets/index.html'
s = rd(P)
s = s.replace('The scorecards (DA-06) compare the actual of the month with this', 'The Manager Dashboard (DA-02) compares the actual of the month with this').replace('The scorecards use the new targets', 'The dashboards use the new targets').replace('before it appears in the scorecards', 'before it appears on the dashboard')
wr(P, s)
P = 'analytics-and-reports-setup/ans-05-data-sets-and-export-rules/index.html'
s = rd(P)
s = s.replace('may analyse in Ad-hoc Analysis (AN-10)', 'may use in the reports (Report Viewer, AN-02)').replace('can be used in Ad-hoc Analysis by the roles listed', 'can be used in the reports by the roles listed')
wr(P, s)
# OWS-03: alerts section goes; OWS-04: owner packs go
P = 'owner-app-and-multi-property-setup/ows-03-owner-approvals-and-alerts/index.html'
s = rd(P)
if 'OWS-03-alerts' in s:
    s = s.replace('<label class="btn btn--primary add-btn" for="add-2" role="button">Add alert</label>', '')
    k = s.find('id="add-2"'); a = s.rfind('<input', 0, k)
    j = s.find('<div class="add-panel prs-add">', k); a2, b2 = span(s, j, 'div')
    s = s[:a] + s[b2:]
    s, _ = cut(s, 'data-code="OWS-03-alerts"', 'section')
    for lab in ('Owner alerts on', 'Daily summary'):
        s = drop_kpi(s, lab)
    s = s.replace('Owner Approvals &amp; Alerts', 'Owner Approvals').replace('Approvals &amp; Alerts', 'Approvals')
    wr(P, s)
for f in glob.glob(ROOT + '/owner-app-and-multi-property-setup/**/*.html', recursive=True):
    rel = os.path.relpath(f, ROOT).replace(os.sep, '/')
    t = rd(rel); o = t
    t = t.replace('Owner Approvals &amp; Alerts', 'Owner Approvals').replace('>Approvals &amp; Alerts<', '>Approvals<')
    if t != o:
        wr(rel, t)
P = 'owner-app-and-multi-property-setup/ows-04-app-content-and-branding/index.html'
s = rd(P)
if 'OWS-04-packs' in s:
    s, _ = cut(s, 'data-code="OWS-04-packs"', 'section')
    s = s.replace('App Content &amp; Branding', 'App Content &amp; Branding')
    wr(P, s)
print('setup cleaned')

# ===== retire screens that are not required ======================================================================
for code in ('DA-R01', 'DA-R02', 'DA-R03'):
    rep.drop(code)
retire({'/dashboards-and-approvals/da-01-my-dashboard/': '/dashboards-and-approvals/da-02-gm-dashboard/',
        '/dashboards-and-approvals/da-06-kpi-scorecards/': '/dashboards-and-approvals/da-02-gm-dashboard/',
        '/dashboards-and-approvals/da-07-delegation/': '/dashboards-and-approvals/da-03-approvals-inbox/',
        '/dashboards-and-approvals/da-08-daily-management-briefing/': '/dashboards-and-approvals/da-02-gm-dashboard/',
        '/dashboards-and-approvals/da-o01-management-briefing/': '/dashboards-and-approvals/da-02-gm-dashboard/',
        '/dashboards-and-approvals/da-09-approval-reports/': '/dashboards-and-approvals/da-03-approvals-inbox/',
        '/dashboards-and-approvals/da-r01-approval-register/': '/dashboards-and-approvals/da-03-approvals-inbox/',
        '/dashboards-and-approvals/da-r02-approval-turnaround/': '/dashboards-and-approvals/da-03-approvals-inbox/',
        '/dashboards-and-approvals/da-r03-overrides-and-exceptions/': '/dashboards-and-approvals/da-03-approvals-inbox/',
        '/analytics-and-reports/an-10-ad-hoc-analysis/': '/analytics-and-reports/an-01-report-library/',
        '/owner-app-and-multi-property/ow-06-owner-alerts/': '/owner-app-and-multi-property/ow-01-owner-home/',
        '/owner-app-and-multi-property/ow-07-owner-pack-and-documents/': '/owner-app-and-multi-property/ow-01-owner-home/'}, tag='2026-12-06-mgmt')
print('retired')

# ===== rename GM Dashboard -> Manager Dashboard (all pages) ======================================================
n = 0
for f in pages():
    rel = os.path.relpath(f, ROOT).replace(os.sep, '/')
    if rel.startswith(('dev-tools/', 'MY WORK/')):
        continue
    s = open(f, encoding='utf8', errors='surrogateescape', newline='').read()
    if 'GM Dashboard' not in s:
        continue
    open(f, 'w', encoding='utf8', errors='surrogateescape', newline='').write(s.replace('GM Dashboard', 'Manager Dashboard'))
    n += 1
for js in glob.glob(ROOT + '/js/core/*.js'):
    t = open(js, encoding='utf8').read()
    if 'GM Dashboard' in t:
        open(js, 'w', encoding='utf8').write(t.replace('GM Dashboard', 'Manager Dashboard'))
print('renamed in', n)

# ===== DA-02 Manager Dashboard: roles + priorities ===============================================================
P = 'dashboards-and-approvals/da-02-gm-dashboard/index.html'
s = rd(P)
if 'data-code="DA-02-roles"' not in s:
    pri = ('<div class="fd-banner fd-banner--info" data-code="DA-02-roles">%s<div class="fd-banner__t"><strong>One dashboard for every manager – each role sees its own data</strong>'
           'The GM, the Housekeeping Executive and the other managers open this same dashboard; each user sees only what the role allows, and “Approvals pending” lists only the approvals assigned to the person logged in. '
           'It shows what is happening in the hotel – there are no reports here (reports are in Analytics &amp; Reports).'
           '<br><b>Priorities in this order:</b> 1 F&amp;B sales – yesterday ₹2,86,300 · 2 Pick-up – next 7 days on the books 70 %% against 74 %% budget · 3 Cash and finance – collections today ₹1,70,836 · 4 Housekeeping – 14 rooms ready, 7 vacant dirty · 5 Engineering – 14 work orders open, 1 room out of order.</div></div>' % svg('gauge', 20))
    s = after_header(s, pri)
    wr(P, s)
print('DA-02 ok')

# ===== GM Desk (DA-10) ===========================================================================================
NEW = 'dashboards-and-approvals/da-10-gm-desk'
if not os.path.isdir(os.path.join(ROOT, NEW)):
    os.makedirs(os.path.join(ROOT, NEW))
    src = rd('dashboards-and-approvals/da-02-gm-dashboard/index.html')
    css = rd('dashboards-and-approvals/da-02-gm-dashboard/da-02-gm-dashboard.css')

    def first(pat):
        g = sorted(glob.glob(os.path.join(ROOT, pat)))
        return ('/' + os.path.relpath(g[0], ROOT).replace(os.sep, '/') + '/') if g else None
    groups = [
        ('The hotel today', [('Manager Dashboard', 'Everything happening in the hotel today', '/dashboards-and-approvals/da-02-gm-dashboard/'),
                             ('Approvals inbox', 'Approvals waiting for the GM', '/dashboards-and-approvals/da-03-approvals-inbox/'),
                             ('Alerts', 'What needs attention now', '/dashboards-and-approvals/da-05-alerts/')]),
        ('Rooms and guests', [('Reservations', 'Bookings, groups and enquiries', first('reservation/rs-01-*')), ('Front Desk', 'Arrivals, in-house, departures', first('front-desk/fd-01-*')),
                              ('Revenue Management', 'Pick-up, rates and forecast', first('revenue-management/rv-01-*')), ('Housekeeping', 'Room status and inspections', first('housekeeping/hk-01-*')),
                              ('Engineering', 'Work orders and rooms out of order', first('engineering-and-maintenance/mt-01-*')), ('Guest reputation', 'Reviews and cases', first('reputation-manager/rpm-01-*'))]),
        ('Food and beverage', [('Restaurant POS', 'Outlets, tables and sales', first('restaurant-pos/rt-01-*')), ('Kitchen', 'Stations and production', first('kitchen-display/kt-01-*')), ('Banquets', 'Events and venue diary', first('banquets-and-events/bq-01-*'))]),
        ('Back office', [('Purchase', 'Requisitions and orders', first('purchase/pr-01-*')), ('Stores', 'Stock and issues', first('stores-and-inventory/st-01-*')), ('Cost Control', 'F&amp;B cost and variance', first('cost-control/cc-01-*')),
                         ('Finance', 'Receivables, payables, banking, P&amp;L', first('receivables-payables-and-banking/fn-01-*')), ('General Ledger', 'Vouchers and trial balance', first('general-ledger/ac-01-*')),
                         ('MIS and Budgets', 'Budget against actual', first('mis-and-budgeting/ms-01-*')), ('HR and Payroll', 'People, roster, payroll', first('hr-and-payroll/hr-01-*')), ('Owner App', 'Owner’s view', first('owner-app-and-multi-property/ow-01-*'))]),
    ]
    body = banner('DA-10-rule', 'Only the General Manager sees this desk', 'All the dashboards of the hotel are one click away from here. Each tile opens the dashboard of that area.', icon='gauge')
    for gname, tiles in groups:
        body += '<section class="lf-card" data-code="DA-10-%s"><h3 class="lf-card__t">%s</h3><div class="gd-grid">' % (re.sub(r'[^a-z]+', '-', gname.lower()).strip('-'), gname)
        for t, d, h in tiles:
            if h:
                body += '<a class="gd-t" href="%s"><b>%s</b><small>%s</small></a>' % (h, t, d)
        body += '</div></section>'
    t = src.replace('da-02-gm-dashboard', 'da-10-gm-desk').replace('DA-02', 'DA-10').replace('Manager Dashboard', 'GM Desk')
    m = t.find('<main'); a = t.find('</header>', m) + 9; b = t.find('</main>')
    t = t[:a] + '\n          ' + body + '\n        ' + t[b:]
    # filters of the old header are not needed here
    k = t.find('<div class="page-header__filters">')
    if k > 0 and k < a:
        a2, b2 = span(t, k, 'div'); t = t[:a2] + t[b2:]
    wr(NEW + '/index.html', t)
    wr(NEW + '/da-10-gm-desk.css', css.replace('da-02', 'da-10') + '''
.gd-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(210px, 1fr)); gap: 10px; }
.gd-t { display: flex; flex-direction: column; gap: 3px; padding: 12px 14px; border: 1px solid var(--line, #e7e3da); border-radius: 12px; text-decoration: none; color: inherit; background: #fff; }
.gd-t b { font-size: 15px; color: var(--em-600, #1f3d33); }
.gd-t small { color: var(--muted, #6b7280); }
.gd-t:hover { border-color: var(--gold, #c8a96a); box-shadow: 0 2px 10px rgb(var(--gold-rgb, 200 169 106) / .25); }
''')
    # registry line
    js = open(os.path.join(ROOT, 'js/core/nav.js'), encoding='utf8').read()
    if 'DA-10' not in js:
        js = js.replace('    { code: "DA-02", label: "Manager Dashboard"', '    { code: "DA-10", label: "GM Desk", icon: "gauge", href: "/dashboards-and-approvals/da-10-gm-desk/" },\n    { code: "DA-02", label: "Manager Dashboard"')
        open(os.path.join(ROOT, 'js/core/nav.js'), 'w', encoding='utf8').write(js)
print('GM Desk ok')

# ===== OW-08 hotel dropdown ========================================================================================
P = 'owner-app-and-multi-property/ow-08-portfolio-view/index.html'
s = rd(P)
if 'data-code="OW-08-pick"' not in s:
    s = re.sub(r'<article class="ow-hc ([^"]*)" data-h="(\w+)"', r'<article class="ow-hc \1" id="h-\2" data-h="\2"', s)
    hotels = [('zkc', 'The Aviv Kochi'), ('zmn', 'The Aviv Munnar'), ('zal', 'The Aviv Alleppey Backwaters'), ('zcb', 'The Aviv Coimbatore'), ('ztv', 'The Aviv Thiruvananthapuram')]
    ids = re.findall(r'data-h="(\w+)"', s)
    ids = list(dict.fromkeys(ids))
    names = {}
    for hid in ids:
        m = re.search(r'data-h="%s"[^>]*>.*?<b>([^<]+)</b>' % hid, s, re.S)
        if m:
            names[hid] = m.group(1)
    lis = ''.join('<li><a href="#h-%s">%s</a></li>' % (h, n) for h, n in names.items())
    dd = ('<details class="ow-dd" data-code="OW-08-pick"><summary>%sHotel <b>All hotels</b>%s</summary><ul><li><a href="#pv-all-anchor">All hotels</a></li>%s</ul></details>' % (svg('building', 16), svg('chevron-down', 14), lis))
    k = s.find('<div class="ow-sort"')
    s = s[:k] + dd + s[k:]
    s = s.replace('<section class="ow-card ow-tot-mine"', '<i id="pv-all-anchor"></i><section class="ow-card ow-tot-mine"', 1)
    wr(P, s)
    cssf = [p for p in glob.glob(ROOT + '/owner-app-and-multi-property/ow-08-portfolio-view/*.css')][0]
    open(cssf, 'a', encoding='utf8').write('''
.ow-dd { position: relative; display: inline-block; margin: 0 12px 8px 0; }
.ow-dd summary { cursor: pointer; display: inline-flex; align-items: center; gap: 8px; padding: 8px 14px; border: 1px solid var(--line, #e7e3da); border-radius: 10px; background: #fff; list-style: none; }
.ow-dd summary::-webkit-details-marker { display: none; }
.ow-dd ul { position: absolute; z-index: 5; margin: 4px 0 0; padding: 6px; list-style: none; min-width: 260px; background: #fff; border: 1px solid var(--line, #e7e3da); border-radius: 12px; box-shadow: 0 8px 24px rgb(0 0 0 / .12); }
.ow-dd li a { display: block; padding: 8px 10px; border-radius: 8px; text-decoration: none; color: inherit; }
.ow-dd li a:hover { background: color-mix(in srgb, var(--em-600, #1f3d33) 8%, transparent); }
''')
print('OW-08 ok', 'building' in open(os.path.join(ROOT, 'assets/icons/sprite.svg'), encoding='utf8').read())

# ===== OW-09 + OW-R06 Portfolio Performance Report ====================================================================
NEW = 'owner-app-and-multi-property/ow-r06-portfolio-performance-report'
if not os.path.isdir(os.path.join(ROOT, NEW)):
    os.makedirs(os.path.join(ROOT, NEW))
    src = rd('owner-app-and-multi-property/ow-r02-group-revenue-and-statistics/index.html')
    css = glob.glob(ROOT + '/owner-app-and-multi-property/ow-r02-group-revenue-and-statistics/*.css')
    t = src.replace('ow-r02-group-revenue-and-statistics', 'ow-r06-portfolio-performance-report').replace('OW-R02', 'OW-R06').replace('ow-r02', 'ow-r06').replace('Group Revenue and Statistics', 'Portfolio Performance Report')
    wr(NEW + '/index.html', t)
    if css:
        c = open(css[0], encoding='utf8').read()
        wr(NEW + '/ow-r06-portfolio-performance-report.css', c.replace('ow-r02', 'ow-r06').replace('OW-R02', 'OW-R06'))
        # the page links its css by file name
        t = rd(NEW + '/index.html')
        t = re.sub(r'href="ow-r02-[^"]*\.css"', 'href="ow-r06-portfolio-performance-report.css"', t)
        wr(NEW + '/index.html', t)
P = 'owner-app-and-multi-property/ow-09-group-reports/index.html'
s = rd(P)
if 'OW-R06' not in s:
    m = re.search(r'<article class="rep-row" data-code="OW-R05-tile">.*?</article>', s, re.S)
    tile = m.group(0).replace('OW-R05', 'OW-R06').replace('ow-r05-group-gop', 'ow-r06-portfolio-performance-report').replace('Group GOP', 'Portfolio Performance Report')
    s = s[:m.end()] + '\n                  ' + tile + s[m.end():]
    wr(P, s)
print('OW-R06 ok')
