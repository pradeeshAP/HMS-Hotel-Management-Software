"""Menu and top bar of every static page (client notes 1-5, 10, 73, 93, 94, 114, 120, 124, 141, 143-145 + new screens).
Sidebar (baked into each page; the horizontal menu is built from it by theme-studio.js):
* Revenue Management moves under Reservations (after Sales); Reputation Management under Front Desk (after Guest Relations).
* "Guest Services" -> "Guest Relations"; "Reputation" -> "Reputation Management"; Approval Queue, Insights and Reputation Alerts items go;
  Competitors -> Competitor Analysis.
* Sales: Daily Sales Report (SL-03), Team DSR Inbox (SL-04), Sales Reports (SL-05). Setup: Sales & DSR Setup (SLS-01).
* Revenue: Group Evaluation item goes (it is a tab of Recommendation), Recommendations -> Recommendation.
* Housekeeping: Discrepancies and Requests items go; Guest Service -> Guest Service Request.
* Restaurant: KOT List (RT-13).
* Shift Handover (CM-08) in every module group that has none.
Top bar: no common "New" button; the search only on Reservations and Front Desk pages (and the search page itself)."""
import re, os, glob, sys
from cr import ROOT, rd, wr

ICON = '<svg class="icon" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#%s"/></svg>'


def item(code, label, title, icon, href, nl, pad='              '):
    lab = label.replace('&', '&amp;').replace('&amp;amp;', '&amp;')
    return (f'{pad}<a class="nav__item" href="{href}" data-nav="{code}" title="{title}">{nl}{pad}  {ICON % icon}{nl}'
            f'{pad}  <span class="nav__label">{lab}</span>{nl}{pad}</a>{nl}')


def group_re(g):
    return re.compile(r'( *)<details class="nav__sub" data-group="%s"[^>]*>.*?</details>\r?\n' % re.escape(g), re.S)


def item_re(code):
    return re.compile(r' *<a class="nav__item[^"]*" href="[^"]*" data-nav="%s"[^>]*>.*?</a>\r?\n' % re.escape(code), re.S)


HANDOVER_GROUPS = {'laundry': 'laundry', 'minibar': 'minibar', 'linen': 'linen', 'lostfound': 'lost-and-found', 'kitchen': 'kitchen', 'banquets': 'banquets',
                   'purchase': 'purchase', 'stores': 'stores', 'cost-control': 'cost-control', 'finance': 'finance', 'general-ledger': 'general-ledger',
                   'tax': 'tax', 'hr': 'hr', 'sales': 'sales', 'rv': 'revenue', 'rpm': 'guest-relations'}


def add_to_group(html, g, after_code, new_items, nl):
    m = group_re(g).search(html)
    if not m:
        return html
    block = m.group(0)
    if after_code:
        im = item_re(after_code).search(block)
        pos = im.end() if im else block.rfind('</div>')
    else:
        pos = block.rfind('            </div>')
        if pos < 0:
            pos = block.rfind('</div>')
    block2 = block[:pos] + ''.join(new_items) + block[pos:]
    return html[:m.start()] + block2 + html[m.end():]


def fix_sidebar(h):
    nl = '\r\n' if '\r\n' in h else '\n'
    if 'data-group="rv"' not in h or 'data-group="sales"' not in h:
        return h
    # -- removals
    for code in ('RPM-04', 'RPM-06', 'RPS-11', 'RV-10', 'HK-10', 'HK-17', 'HK-07'):
        h = item_re(code).sub('', h)
    # -- renames
    h = re.sub(r'(<details class="nav__sub" data-group="guest-services"[^>]*>\s*<summary class="nav__item nav__group">)Guest Services', r'\1Guest Relations', h)
    h = re.sub(r'(<details class="nav__sub" data-group="rpm"[^>]*>\s*<summary class="nav__item nav__group">)Reputation(?! Management)', r'\1Reputation Management', h)
    h = re.sub(r'(data-nav="RPM-07" title=")Competitors(">\s*<svg.*?</svg>\s*<span class="nav__label">)Competitors', r'\1Competitor Analysis\2Competitor Analysis', h, flags=re.S)
    h = re.sub(r'(data-nav="RV-11" title=")[^"]*(">\s*<svg.*?</svg>\s*<span class="nav__label">)[^<]*', r'\1Recommendation\2Recommendation', h, flags=re.S)
    h = re.sub(r'(data-nav="HK-12" title=")[^"]*(">\s*<svg.*?</svg>\s*<span class="nav__label">)[^<]*', r'\1Guest Service Request\2Guest Service Request', h, flags=re.S)
    # -- move groups
    rv = group_re('rv').search(h)
    if rv:
        blk = rv.group(0); h = h[:rv.start()] + h[rv.end():]
        s = group_re('sales').search(h); h = h[:s.end()] + blk + h[s.end():]
    rp = group_re('rpm').search(h)
    if rp:
        blk = rp.group(0); h = h[:rp.start()] + h[rp.end():]
        g = group_re('guest-services').search(h); h = h[:g.end()] + blk + h[g.end():]
    # -- new items
    if 'data-nav="SL-03"' not in h:
        h = add_to_group(h, 'sales', 'SL-02', [item('SL-03', 'Daily Sales Report', 'Daily Sales Report (DSR)', 'clipboard-list', '/sales/sl-03-daily-sales-report/', nl),
                                                item('SL-04', 'Team DSR Inbox', 'Team DSR Inbox', 'inbox', '/sales/sl-04-team-dsr-inbox/', nl),
                                                item('SL-05', 'Sales Reports', 'Sales Reports', 'bar-chart', '/sales/sl-05-sales-reports/', nl)], nl)
    if 'data-nav="SLS-01"' not in h:
        h = add_to_group(h, 'setup', 'RSS-01', [item('SLS-01', 'Sales & DSR Setup', 'Sales & DSR Setup', 'sliders', '/sales-setup/sls-01-sales-and-dsr-setup/', nl)], nl)
    if 'data-nav="RT-13"' not in h:
        h = add_to_group(h, 'restaurant', 'RT-09', [item('RT-13', 'KOT List', 'KOT List', 'list', '/restaurant-pos/rt-13-kot-list/', nl)], nl)
    for g, dept in HANDOVER_GROUPS.items():
        m = group_re(g).search(h)
        if m and 'Shift Handover' not in m.group(0):
            h = add_to_group(h, g, None, [item('CM-08', 'Shift Handover', 'Shift Handover', 'message-circle', f'/common/cm-08-shift-handover/?dept={dept}', nl)], nl)
    return h


def set_active(h):
    m = re.search(r'<body data-screen="([^"]+)"', h)
    if not m:
        return h
    code = {'RV-10': 'RV-11'}.get(m.group(1), m.group(1))
    nav0 = h.find('<nav class="nav"'); nav1 = h.find('</nav>', nav0)
    if nav0 < 0:
        return h
    nav = h[nav0:nav1]
    if 'nav__item is-active' in nav:
        return h
    im = re.search(r'<a class="nav__item" (href="[^"]*" data-nav="%s")' % re.escape(code), nav)
    if not im:
        return h
    nav = nav[:im.start()] + f'<a class="nav__item is-active" {im.group(1)} aria-current="page"' + nav[im.end():]
    # open its group
    d = nav.rfind('<details class="nav__sub"', 0, im.start())
    e = nav.find('>', d)
    if ' open' not in nav[d:e]:
        nav = nav[:e] + ' open' + nav[e:]
    return h[:nav0] + nav + h[nav1:]


KEEP_SEARCH = ('reservation/', 'front-desk/', 'common/cm-02-search/')


def fix_topbar(h, rel):
    h = re.sub(r'\s*<button class="topbar__new" type="button" popovertarget="pv-new"[^>]*>.*?</button>', '', h, flags=re.S)
    h = re.sub(r'\s*<div class="pv pv--new" id="pv-new" popover>.*?</div>(?=\s*<div class="pv)', '', h, flags=re.S)
    if not rel.startswith(KEEP_SEARCH):
        h = re.sub(r'\s*<form class="topbar__search" role="search"[^>]*>.*?</form>', '', h, flags=re.S)
    return h


def crumbs(h, rel):
    if rel.startswith('revenue-management/') and '>Reservations</a></li><li>' not in h[h.find('class="breadcrumb"'):h.find('class="breadcrumb"') + 800]:
        h = re.sub(r'(<a href="/common/cm-06-home-launcher/">Home</a></li>)(\s*<li>\s*(<svg.*?</svg>)\s*<a href="/revenue-management/rv-01-revenue-dashboard/">Revenue Management</a>)',
                   lambda m: m.group(1) + f'<li>{m.group(3)}<a href="/reservation/rs-01-reservation-dashboard/">Reservations</a></li>' + m.group(2), h, count=1, flags=re.S)
    if rel.startswith('reputation-manager/'):
        h = re.sub(r'(<a href="/common/cm-06-home-launcher/">Home</a></li>)(<li>(<svg.*?</svg>)<a href="/reputation-manager/rpm-01-reputation-dashboard/">)Reputation Manager</a>',
                   lambda m: m.group(1) + f'<li>{m.group(3)}<a href="/front-desk/fd-01-front-desk-home/">Front Desk</a></li>' + m.group(2) + 'Reputation Management</a>', h, count=1, flags=re.S)
    return h


if __name__ == '__main__':
    only = sys.argv[1:]
    files = [os.path.join(ROOT, x) for x in only] if only else glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True)
    n = 0
    for fp in files:
        rel = os.path.relpath(fp, ROOT).replace(os.sep, '/')
        if rel.split('/')[0] in ('docs', 'dev-tools', 'PMS_Claude_Code_Build_Prompts', 'tools', 'assets', 'css', 'js'):
            continue
        try:
            s = rd(rel)
        except Exception:
            continue
        t = fix_sidebar(s)
        t = set_active(t)
        t = fix_topbar(t, rel)
        t = crumbs(t, rel)
        if t != s:
            wr(rel, t); n += 1
    print('pages changed', n)
