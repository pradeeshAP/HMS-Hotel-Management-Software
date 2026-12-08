"""Client notes 77-82: rooming list by Excel.
* RS-15u Rooming list upload (reservation/rs-15-rooming-list/upload.html) - opens in a new window from "Update Rooming".
  Columns: check-in date, check-out date, guest name, room type, occupancy, adults, children (dates per row, because a group
  may take 10 rooms today, 20 tomorrow and 30 the day after). Creates the reservations under the group name; they show on the
  group (RS-14 / RS-15) and in the arrival lists (RS-26, FD-02).
* RS-14: "Update Rooming" on every group row and in the group detail.
* FD-02 / RS-26: Group filter; group name shown on grouped arrivals."""
import re
from cr import *
from shell import make, header, helpbox, table, STD_SHEETS

GROUPS = [('GRP-0001', 'Vijay–Nathan wedding'), ('GRP-0002', 'Backwater Analytics annual conference'), ('GRP-0003', "Cochin Marine Services – surveyors' visit")]
ROWS = [('22-11-2026', '25-11-2026', 'Arjun Vijay', 'GDLX', 'Double', 2, 0), ('22-11-2026', '25-11-2026', 'Meera Nathan', 'GDLX', 'Double', 2, 1),
        ('22-11-2026', '24-11-2026', 'Rahul Menon', 'PDLX', 'Single', 1, 0), ('22-11-2026', '25-11-2026', 'Divya Krishnan', 'GDLX', 'Triple', 3, 0),
        ('23-11-2026', '25-11-2026', 'Sanjay Pillai', 'GDLX', 'Double', 2, 2), ('23-11-2026', '25-11-2026', 'Anu George', 'PDLX', 'Double', 2, 0),
        ('23-11-2026', '25-11-2026', 'Kiran Das', 'GDLX', 'Single', 1, 0), ('24-11-2026', '25-11-2026', 'Lekha Raj', 'DLXS', 'Double', 2, 1),
        ('24-11-2026', '25-11-2026', 'Tom Mathew', 'GDLX', 'Double', 2, 0), ('24-11-2026', '26-11-2026', 'Priya Thomas', 'GDLX', 'Quad', 4, 0)]


def upload_page():
    gopts = [f'{c} · {n}' for c, n in GROUPS]
    cols = ['Check-in date', 'Check-out date', 'Guest name', 'Room type', 'Occupancy', 'Adults per room', 'Children per room']
    req = ('<section class="card" data-code="RS-15u-cols"><div class="fd-cardhead"><h2 class="s-card-title">Columns of the Excel file</h2>'
           f'<a class="btn btn--sm" href="#flow-file" data-doc="excel">{ic("download", 16)}Download the template (.xlsx)</a></div>'
           '<ol class="rl-cols">' + ''.join(f'<li><b>{c}</b>{" <span class=\"fd-muted\">(dd-mm-yyyy)</span>" if "date" in c else ""}</li>' for c in cols) + '</ol>'
           '<p class="field__hint">Room type as the code or name (GDLX or Garden Deluxe). Occupancy: Single, Double, Triple. Each row has its own dates – a group may take 10 rooms today, 20 tomorrow and 30 the day after.</p></section>')
    form = ('<section class="card" data-code="RS-15u-file"><div class="fd-cardhead"><h2 class="s-card-title">Upload</h2></div><div class="s-grid2">'
            + sel('rl-grp', 'Group', gopts, gopts[0], 'Reservations are created under this group name', req=True)
            + '<div class="field field--wide"><label class="field__label" for="rl-file">Rooming list file <span class="field__req" title="Required">*</span></label>'
              '<input class="field__input" id="rl-file" type="file" accept=".xlsx,.xls,.csv"><span class="field__hint">Excel (.xlsx, .xls) or CSV, up to 500 rows</span></div>'
            + radios('If a guest is already on the list', 'rl-dup', ['Update the existing reservation', 'Skip the row', 'Add as a new room'], 'Update the existing reservation')
            + sw('rl-conf', 'Send each guest a confirmation email', False) + '</div></section>')
    rows = [[f'<span class="num">{i + 1}</span>', a, b, f'<b>{c}</b>', f'<span class="code-chip">{d}</span>', e, str(f_), str(g),
             ('<span class="pill pill--cancelled">Quad not offered – choose Triple + extra bed</span>' if e == 'Quad' else '<span class="pill pill--ready">OK</span>')]
            for i, (a, b, c, d, e, f_, g) in enumerate(ROWS)]
    prev = ('<section class="card" data-code="RS-15u-prev"><div class="fd-cardhead"><h2 class="s-card-title">Check before creating · 10 rows read</h2>'
            '<span class="fd-muted">22-11: 4 rooms · 23-11: 3 rooms · 24-11: 3 rooms · 1 row to fix</span></div>'
            + table('RS-15u-rows', 'Rows read from the file', ['Row', 'Check-in', 'Check-out', 'Guest name', 'Room type', 'Occupancy', 'Adults', 'Children', 'Check'], rows, nosort=True)
            + '<div class="rl-foot">' + btn('Cancel', '/reservation/rs-14-group-reservation/') + btn('Download rows with errors', '#flow-file', icon='download')
            + btn('Create 9 reservations', '#rl-done', True, 'check') + '</div></section>')
    done = toast('rl-done', '9 reservations created under GRP-0001 Vijay–Nathan wedding',
                 'They are on the group rooming list (RS-15) and in the arrival lists (RS-26, FD-02) for their dates. Row 10 is waiting to be fixed.')
    main = (header('Update Rooming – upload the rooming list', 'RS-15u', [('Reservations', '/reservation/rs-01-reservation-dashboard/'), ('Groups', '/reservation/rs-14-group-reservation/'), ('Update Rooming', None)],
                   btn('Rooming list (RS-15)', '/reservation/rs-15-rooming-list/#GRP-0001', icon='list', leads='RS-15'))
            + '<div class="rl-grid">' + form + req + '</div>' + prev + done)
    hb = helpbox('RS-15u', 'Upload the rooming list a group sends (e.g. 50 rooms, 50 named guests) as an Excel file instead of typing it.',
                 'Pick the group, choose the file, check the rows, then Create. Each row becomes a reservation under the group name with its own dates, room type, occupancy, adults and children.',
                 'Groups (RS-14) → Update Rooming (opens in a new window)', 'RS-15 rooming list, RS-26 expected arrivals, FD-02 arrivals')
    make('reservation/rs-15-rooming-list/index.html', 'reservation/rs-15-rooming-list/upload.html', 'RS-15', 'Update Rooming', 'Update Rooming – rooming list upload', main,
         'rs-15-rooming-list.css', STD_SHEETS, hb)
    css = rd('reservation/rs-15-rooming-list/rs-15-rooming-list.css')
    if 'rl-grid' not in css:
        wr('reservation/rs-15-rooming-list/rs-15-rooming-list.css', css + '\n/* 2026-11-24 rooming list upload (client notes 77-81) */\n.rl-grid { display: grid; grid-template-columns: minmax(0, 1.2fr) minmax(0, 1fr); gap: 16px; align-items: start; }\n@media (max-width: 1024px) { .rl-grid { grid-template-columns: 1fr; } }\n.rl-cols { margin: 0; padding-left: 20px; display: grid; gap: 4px; }\n.rl-foot { display: flex; flex-wrap: wrap; justify-content: flex-end; gap: 8px; margin-top: 12px; }\n')


def rs14():
    f = 'reservation/rs-14-group-reservation/index.html'
    s = rd(f)
    if 'Update Rooming' in s:
        return
    s, n = re.subn(r'<td class="dt__td nw" data-a><a class="btn" href="#(GRP-\d+)">Open</a></td>',
                   r'<td class="dt__td nw" data-a><a class="btn" href="#\1">Open</a> <a class="btn" href="/reservation/rs-15-rooming-list/upload.html?group=\1" target="_blank" rel="noopener" data-leads-to="RS-15u">Update Rooming</a></td>', s)
    s, m = re.subn(r'(<a class="btn" href="/reservation/rs-15-rooming-list/#(GRP-\d+)">[^<]*(?:<svg.*?</svg>)?Rooming list</a>)',
                   r'\1<a class="btn" href="/reservation/rs-15-rooming-list/upload.html?group=\2" target="_blank" rel="noopener" data-leads-to="RS-15u">' + ic('upload') + 'Update Rooming</a>', s, flags=re.S)
    wr(f, s)
    print('rs14 update rooming', n, m)


def group_filter(f, sel_html_after_label, html_anchor, row_selector):
    s = rd(f)
    if 'name="group"' in s:
        return
    opts = '<option value="all" selected>All arrivals</option>' + ''.join(f'<option value="{c}">{c} · {n}</option>' for c, n in GROUPS) + '<option value="none">Not in a group</option>'
    fld = f'<label class="hf-f"><span class="hf-f__l">Group name</span><select class="hf-f__c" name="group">{opts}</select>{ic("chevron-down")}</label>'
    mm = re.search(r'<label class="hf-f\s*">\s*<span class="hf-f__l">(?:<svg(?:(?!</svg>).)*</svg>)?Agent / corporate</span>', s, re.S)
    i = mm.start() if mm else -1
    if i < 0:
        print('no anchor', f); return
    s = s[:i] + fld + s[i:]
    # tag rows: grouped rows carry the group flag
    def tag(m):
        tr = m.group(0)
        g = re.search(r'Group (GRP-\d+)', tr)
        cls = f'grp-{g.group(1)}' if g else 'grp-none'
        if 'class="' in m.group(1):
            return tr.replace(m.group(1), m.group(1).replace('class="', f'class="{cls} ', 1), 1)
        return tr.replace(m.group(1), m.group(1)[:-1] + f' class="{cls}">', 1)
    body_start = s.find('<tbody', s.find(html_anchor, s.find('<main')))
    body_end = s.find('</tbody>', body_start)
    body = s[body_start:body_end]
    body2 = re.sub(r'(<tr\b[^>]*>)(?:(?!</tr>).)*</tr>', tag, body, flags=re.S)
    # show the group name next to the group flag
    for c, n in GROUPS:
        body2 = body2.replace(f'title="Group {c}"></span>', f'title="Group {c}"></span><span class="fd-sub">Group: {n}</span>')
    s = s[:body_start] + body2 + s[body_end:]
    wr(f, s)
    css_f = f.replace('index.html', f.split('/')[1] + '.css')
    rules = '\n/* 2026-11-24 group filter (client notes 82) */\n' + ''.join(
        f'main:has(select[name="group"] option[value="{v}"]:checked) {row_selector} > tbody > tr:not(.grp-{v}) {{ display: none; }}\n' for v in [c for c, _ in GROUPS] + ['none'])
    wr(css_f, rd(css_f) + rules)
    print('group filter', f, body2.count('grp-GRP'), body2.count('grp-none'))


if __name__ == '__main__':
    upload_page()
    rs14()
    group_filter('front-desk/fd-02-arrivals/index.html', '<label class="hf-f "> <span class="hf-f__l">Agent / corporate</span>', 'arl-t', '.arl-t')
    group_filter('reservation/rs-26-expected-arrivals/index.html', '<label class="hf-f"><span class="hf-f__l">Agent / corporate</span>', '<table', 'main table')
