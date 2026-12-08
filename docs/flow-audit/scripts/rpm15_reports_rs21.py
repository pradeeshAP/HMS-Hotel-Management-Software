"""RPM-15 Reports in the RS-21 layout (user 2026-11-16 F).

Library tab: one row per report (icon · name · code · Open · Schedule), like Reservation Reports (RS-21).
Open  -> filter sheet  #sheet-RPM-R0x  (modal--lg rep-fsheet: From / To / Hotel + the report's own filters)
Run   -> A4 preview    #pv-RPM-R0x     (modal--full rep-pv: Change filters on top, the paper, PDF / Word / Excel / Print below)
The paper of each preview is copied from the report page RPM-R0x itself, so preview and report always match.
The old run drawers RPM-D18 (#rpm-d18-rpm-r0x) are replaced; the report pages RPM-R01 … R07 get the same download bar.

Run from the project root: python docs/flow-audit/scripts/rpm15_reports_rs21.py
Idempotent (re-running rebuilds the rows, sheets and previews from the report pages).
"""
import html
import re
import sys

sys.stdout.reconfigure(encoding='utf8')
RPM = 'reputation-manager/'
PAGE = RPM + 'rpm-15-reports/index.html'


def read(p):
    with open(p, encoding='utf8', newline='') as f:
        return f.read()


def write(p, t):
    with open(p, 'w', encoding='utf8', newline='') as f:
        f.write(t)


def div_end(t, start):
    depth = 0
    for m in re.compile(r'<(/?)div\b[^>]*>').finditer(t, start):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return m.end()
    raise ValueError('unbalanced div')


def ic(name, size=16):
    return ('<svg class="icon" width="%d" height="%d" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
            '<use href="/assets/icons/sprite.svg#%s"/></svg>' % (size, size, name))


X = ic('x', 18)

WEBSITES = ['Google', 'Booking.com', 'Expedia / Hotels.com', 'Tripadvisor', 'Agoda', 'MakeMyTrip', 'Goibibo']
DEPTS = ['Front Office', 'Housekeeping', 'Engineering', 'IT', 'F&B', 'Recreation (pool, gym, spa)', 'Security', 'Management']
USERS = ['Neha Mathew', 'Anita Menon', 'Vikram Nair', 'Rohit Das']
SURVEYS = ['Post-stay 2026', 'In-stay check', 'Restaurant feedback']
COMPS = ['All competitors', 'Competitor 1 (to confirm)', 'Competitor 2 (to confirm)', 'Competitor 3 (to confirm)', 'Competitor 4 (to confirm)']

# code, folder, name, group, icon, blurb, extra filters [(label, options, wide)]
REPORTS = [
    ('RPM-R01', 'rpm-r01-monthly-reputation-report', 'Monthly reputation report', 'Score', 'bar-chart',
     'Score, ratings, reply rate and time, top topics and score by website for a month.',
     [('Website', ['All websites'] + WEBSITES), ('Compare with', ['Previous month', 'Same month last year', 'No comparison'])]),
    ('RPM-R02', 'rpm-r02-department-scorecard', 'Department scorecard', 'Score', 'clipboard-list',
     'Department scores, complaints, cases and time to fix.',
     [('Department', ['All departments'] + DEPTS)]),
    ('RPM-R03', 'rpm-r03-reply-performance-report', 'Reply performance report', 'Replies', 'trending-up',
     'Reply rate and time by user and website.',
     [('Website', ['All websites'] + WEBSITES), ('Replied by', ['Anyone'] + USERS)]),
    ('RPM-R04', 'rpm-r04-survey-and-nps-report', 'Survey & NPS report', 'Surveys', 'clipboard-list',
     'NPS, answer rate, question scores and comments.',
     [('Survey', SURVEYS)]),
    ('RPM-R05', 'rpm-r05-competitor-report', 'Competitor report', 'Market', 'briefcase',
     'Rank, scores and gaps against competitors.',
     [('Competitor', COMPS)]),
    ('RPM-R06', 'rpm-r06-owner-pack', 'Owner pack', 'Owner', 'wallet',
     'One-page summary: reputation score next to ADR and RevPAR.',
     []),
    ('RPM-R07', 'rpm-r07-audit-log-export', 'Audit log export', 'Control', 'shield-check',
     'All changes with user and time.',
     [('User', ['Anyone'] + USERS)]),
]


def paper_of(folder):
    t = read(RPM + folder + '/index.html')
    m = re.search(r'<article class="paper"[^>]*>(.*?)</article>', t, re.S)
    body = m.group(1)
    body = body.replace('<table data-mc>', '<div class="s-scroll"><table class="dt__table rep-table" data-mc>')
    body = body.replace('</table>', '</table></div>')
    body = re.sub(r'\sid="[^"]*"', '', body)
    return body


def select(fid, label, opts):
    o = ''.join('<option%s>%s</option>' % (' selected' if i == 0 else '', html.escape(v, quote=False)) for i, v in enumerate(opts))
    return ('<div class="field"><label class="field__label" for="%s">%s</label><div class="field__wrap">'
            '<select class="field__input field__input--select" id="%s">%s</select></div></div>' % (fid, label, fid, o))


def sheet(code, name, group, extra):
    n = code[-2:]
    pre = 'rpf%s' % n
    f = ('<div class="field" data-fw="s"><label class="field__label" for="%sf">From</label><input class="field__input num" id="%sf" type="date" value="2026-09-01"></div>'
         '<div class="field" data-fw="s"><label class="field__label" for="%st">To</label><input class="field__input num" id="%st" type="date" value="2026-09-30"></div>'
         % (pre, pre, pre, pre))
    f += select(pre + 'h', 'Hotel', ['The Aviv Kochi'])
    for i, (lab, opts) in enumerate(extra):
        f += select('%sx%d' % (pre, i), lab, opts)
    sid = 'sheet-' + code
    return ('<div class="modal modal--lg rep-fsheet" id="%s" data-code="%s" role="dialog" aria-modal="true" aria-labelledby="%s-t">'
            '<a class="modal__backdrop" href="#" aria-label="Close without saving" tabindex="-1"></a><div class="modal__box">'
            '<div class="modal__head"><div><h2 class="modal__title" id="%s-t">%s</h2><p class="modal__desc">%s · %s · choose the filters, then run the report</p></div>'
            '<a class="modal__close" href="#" aria-label="Close">%s</a></div>'
            '<div class="modal__body"><div data-code="RPM-15-2"><div class="rep-filters rep-f2">%s</div>'
            '<p class="field__hint">Maximum 24 months. Default: last month.</p></div></div>'
            '<div class="modal__foot"><a class="btn" href="#rpm-p39" data-leads-to="RPM-P39">Schedule</a><span class="s-spacer"></span>'
            '<a class="btn" href="#">Cancel</a><a class="btn btn--primary" href="#pv-%s">Run report</a></div></div></div>'
            % (sid, code, sid, sid, html.escape(name, quote=False), group, code, X, f, code))


def preview(code, name, group, folder):
    body = paper_of(folder)
    pid = 'pv-' + code
    return ('<div class="modal modal--full rep-pv" id="%s" data-code="%s-preview" role="dialog" aria-modal="true" aria-labelledby="%s-t">'
            '<a class="modal__backdrop" href="#" aria-label="Close" tabindex="-1"></a><div class="modal__box">'
            '<div class="modal__head"><div><h2 class="modal__title" id="%s-t">%s – preview</h2><p class="modal__desc">%s · %s · A4 preview of the report as it will print</p></div>'
            '<a class="modal__close" href="#" aria-label="Close">%s</a></div>'
            '<div class="modal__body rep-pv__body"><div class="paper-bar rep-pv__bar rep-top"><a class="btn" href="#sheet-%s">%sChange filters</a></div>'
            '<article class="paper rep-paper" data-code="%s-paper">%s<footer class="paper__foot"><span class="paper__small">Aviv PMS · Reputation reports · Page 1 of 1</span></footer></article>'
            '%s</div></div></div>'
            % (pid, code, pid, pid, html.escape(name, quote=False), group, code, X, code, ic('sliders'), code, body, DL))


DL = ('<div class="paper-bar rep-pv__bar rep-dl"><span class="field__hint">Download as</span>'
      '<a data-doc="pdf" class="btn" href="#flow-file">PDF</a><a data-doc="word" class="btn" href="#flow-file">Word</a>'
      '<a data-doc="excel" class="btn" href="#flow-file">Excel</a><a data-doc="print" class="btn btn--primary" href="#flow-file">Print</a></div>')


def flow_file_block():
    t = read('reservation/rs-21-reservation-reports/index.html')
    s = t.index('<div class="modal modal--sm" id="flow-file"')
    return t[s:div_end(t, s)]


def add_flow_file(t):
    """the "File ready" pop-up the PDF / Word / Excel / Print buttons open (doc-export.js serves the real file)"""
    if 'id="flow-file"' in t:
        return t
    i = t.index('</main>')
    return t[:i] + flow_file_block() + '\n' + t[i:]


def rows():
    out = '<div class="rep-list" role="list" data-code="RPM-15-1">'
    for code, folder, name, group, icon, blurb, extra in REPORTS:
        out += ('<article class="rep-row" role="listitem" data-code="%s-tile"><span class="rep-row__icon">%s</span>'
                '<div class="rep-row__main"><h3 class="rep-row__name">%s</h3><p class="rep-row__blurb">%s</p></div>'
                '<span class="code-chip">%s</span><div class="rep-row__act">'
                '<a class="btn btn--primary" href="#sheet-%s" data-opens="%s">Open</a>'
                '<a class="btn" href="#rpm-p39" data-leads-to="RPM-P39">Schedule</a></div></article>'
                % (code, ic(icon), html.escape(name, quote=False), blurb, code, code, code))
    return out + '</div>'


def main():
    t = read(PAGE)
    # rows: replace the old cards or a previous run's list
    t, n = re.subn(r'<section class="rpm-rcards">.*?</section>', rows(), t, count=1, flags=re.S)
    if not n:
        t, n = re.subn(r'<div class="rep-list" role="list" data-code="RPM-15-1">.*?</article></div>', rows(), t, count=1, flags=re.S)
    assert n, 'rows not found'
    # remove old drawers RPM-D18 and previous sheets / previews
    for pat in (r'<div class="modal modal--drawer" id="rpm-d18-rpm-r0\d"', r'<div class="modal modal--lg rep-fsheet" id="sheet-RPM-R0\d"',
                r'<div class="modal modal--full rep-pv" id="pv-RPM-R0\d"'):
        while True:
            m = re.search(pat, t)
            if not m:
                break
            e = div_end(t, m.start())
            if t[e:e + 1] == '\n':
                e += 1
            t = t[:m.start()] + t[e:]
    assert 'rpm-d18-rpm-r0' not in t, 'old drawer left'
    blocks = ''.join(sheet(c, nm, g, ex) + preview(c, nm, g, fo) for c, fo, nm, g, i, b, ex in REPORTS)
    i = t.index('<div class="fd-toast" id="downloaded"')
    t = t[:i] + blocks + '\n' + t[i:]
    # help text
    t = t.replace('<dd>Pick a report, choose hotel, period and format, then run it or schedule it. Past runs can be downloaded again.</dd>',
                  '<dd>Open a report, choose the filters, then run it: an A4 preview opens with PDF, Word, Excel and Print below it. Schedule sends it by email. Past runs can be downloaded again.</dd>')
    t = t.replace('<dd>RPM-D18 run report, RPM-P39 schedule, RPM-17 preview, reports RPM-R01 … R07</dd>',
                  '<dd>Filter sheet and A4 preview of each report RPM-R01 … R07, RPM-P39 schedule, RPM-17 past runs</dd>')
    t = add_flow_file(t)
    write(PAGE, t)
    print('RPM-15: %d reports' % len(REPORTS))

    # report pages: the same download bar under the paper
    for code, folder, *_ in REPORTS:
        p = RPM + folder + '/index.html'
        r = read(p)
        r2 = re.sub(r'<section class="rps-filters no-print rpm-dl" aria-label="Download">.*?</section>', DL.replace('class="paper-bar', 'class="no-print paper-bar'), r, count=1, flags=re.S)
        r2 = add_flow_file(r2)
        if r2 != r:
            write(p, r2)
            print('download bar', code)


main()
