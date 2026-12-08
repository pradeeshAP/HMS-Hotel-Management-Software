"""Round 2026-11-16 (user): Front Desk Reports (FD-22) behave like the Reservation Reports (RS-21):
Open -> filter sheet (pop-up) -> Run report -> A4 preview with Download as PDF / Word / Excel / Print below.
The old "Report period" bar on top and the single-page report viewer (report-viewer.html) are gone; the viewer's 28 reports
become 28 sheets + 28 previews inside the library page. Links to report-viewer.html#FD-Rnn elsewhere now open the preview
(#pv-FD-Rnn) of the library page. Run from the project root."""
import os, re, shutil, sys
from lxml import html as LH

LIB = 'front-desk/fd-22-front-desk-reports/index.html'
VIEW = 'front-desk/fd-22-front-desk-reports/report-viewer.html'
ARCH = '../live screens_ARCHIVE/fd22-report-viewer-2026-11-16/report-viewer.html'
FOLDER = '/front-desk/fd-22-front-desk-reports/'
SPRITE = '/assets/icons/sprite.svg#'


def ico(n, s=16):
    return '<svg class="icon" width="%d" height="%d" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="%s%s"/></svg>' % (s, s, SPRITE, n)


def esc(t):
    return (t or '').replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')


def txt(el):
    return ' '.join(el.text_content().split())


def read_variants():
    doc = LH.fromstring(open(VIEW if os.path.exists(VIEW) else ARCH, encoding='utf-8').read())
    out = {}
    for v in doc.xpath('//div[contains(@class,"variant ")]'):
        code = [c for c in v.get('class').split() if c.startswith('v-FD')][0][2:]
        d = v.xpath('./div[@data-code="%s"]' % code)[0]
        title = txt(d.xpath('.//*[contains(concat(" ",normalize-space(@class)," ")," rv-h ")]')[0])
        kind = d.xpath('.//*[contains(concat(" ",normalize-space(@class)," ")," rv-k ")]')[0]
        kind_txt = ' '.join(kind.xpath('text()')).strip()
        sub = d.xpath('.//div[contains(concat(" ",normalize-space(@class)," ")," rv-t ")]/p')
        sub = txt(sub[0]) if sub else ''
        meta = {}
        for dv in d.xpath('.//dl[contains(@class,"rv-meta")]/div'):
            meta[txt(dv.xpath('./dt')[0])] = txt(dv.xpath('./dd')[0])
        fields = []
        for f in d.xpath('.//form[contains(@class,"rv-f")]//div[contains(@class,"field")]'):
            lab = f.xpath('.//label[contains(@class,"field__label")]')
            if not lab:
                continue
            label = txt(lab[0])
            sel = f.xpath('.//select[not(contains(@class,"dpk-"))]')
            if f.xpath('.//div[contains(@class,"dpk")]'):
                fields.append(('date', label, None))
            elif sel:
                opts = [(o.get('value') or txt(o), txt(o), o.get('selected') is not None) for o in sel[0].xpath('./option')]
                fields.append(('select', label, opts))
            else:
                inp = f.xpath('.//input')
                typ = inp[0].get('type', 'text') if inp else 'text'
                fields.append(('input', label, (typ, inp[0].get('value', '') if inp else '', inp[0].get('placeholder', '') if inp else '')))
        tb = d.xpath('.//table')[0]
        head, right = [], []
        for th in tb.xpath('./thead/tr/th'):
            a = th.xpath('.//label[contains(@class,"srt-l--a")]')
            head.append(txt(a[0]) if a else txt(th))
            right.append('right' in (th.get('class') or ''))
        rows = []
        for tr in tb.xpath('./tbody/tr'):
            cells = [txt(td) for td in tr.xpath('./td|./th')]
            if any(cells):
                rows.append(cells)
        foot = []
        for tr in tb.xpath('./tfoot/tr'):
            foot.append([txt(td) for td in tr.xpath('./td|./th')])
        out[code[3:] if False else code] = dict(code=code, title=title, kind=kind_txt, sub=sub, meta=meta, fields=fields, head=head, right=right, rows=rows, foot=foot)
    return out


def date_pair(code, fields):
    """single Date filters become From / To (every report has a period), shift reports keep Date + Shift"""
    labels = [f[1] for f in fields]
    if 'Date' in labels and 'Shift' not in labels:
        i = labels.index('Date')
        return fields[:i] + [('date', 'From', None), ('date', 'To', None)] + fields[i + 1:]
    if 'From' not in labels and 'Date' not in labels and 'Status' in labels and 'Report' in labels:
        return [('date', 'From', None), ('date', 'To', None)] + fields
    return fields


def sheet(r):
    code = r['code']
    k = code.lower().replace('-', '')
    fs = date_pair(code, r['fields'])
    cells = []
    n = 0
    for typ, label, extra in fs:
        n += 1
        fid = 'f%s%d' % (k, n)
        fw = ' data-fw="s"' if typ == 'date' or label in ('Shift', 'User', 'Status', 'Mode', 'VIP', 'Type', 'Group', 'Tier', 'Floor') else ''
        if typ == 'date':
            val = '2026-10-01' if label == 'From' else '2026-10-22'
            cells.append('<div class="field" data-fw="s"><label class="field__label" for="%s">%s</label><input class="field__input" id="%s" type="date" value="%s" min="2018-04-01"></div>' % (fid, esc(label), fid, val))
        elif typ == 'select':
            opts = ''.join('<option%s>%s</option>' % (' selected' if sel else '', esc(t)) for v, t, sel in extra)
            cells.append('<div class="field"%s><label class="field__label" for="%s">%s</label><div class="field__wrap"><select class="field__input field__input--select" id="%s">%s</select></div></div>' % (fw, fid, esc(label), fid, opts))
        else:
            ty, val, ph = extra
            cells.append('<div class="field"%s><label class="field__label" for="%s">%s</label><input class="field__input" id="%s" type="%s" value="%s" placeholder="%s"></div>' % (fw, fid, esc(label), fid, ty if ty in ('text', 'number') else 'text', esc(val), esc(ph)))
    return (
        '<div class="modal modal--lg rep-fsheet" id="sheet-%(code)s" data-code="%(code)s" role="dialog" aria-modal="true" aria-labelledby="sheet-%(code)s-t">'
        '<a class="modal__backdrop" href="#" aria-label="Close without saving" tabindex="-1"></a><div class="modal__box">'
        '<div class="modal__head"><div><h2 class="modal__title" id="sheet-%(code)s-t">%(title)s</h2>'
        '<p class="modal__desc">%(kind)s · %(code)s · choose the filters, then run the report</p></div>'
        '<a class="modal__close" href="#" aria-label="Close">%(x)s</a></div>'
        '<div class="modal__body"><div data-code="%(code)s-filters"><div class="rep-filters rep-f2">%(cells)s</div></div></div>'
        '<div class="modal__foot"><a class="btn" href="/front-desk-setup/fds-23-report-distribution/#FDS-P17">Schedule</a><span class="s-spacer"></span>'
        '<a class="btn" href="#">Cancel</a><a class="btn btn--primary" href="#pv-%(code)s">%(play)s Run report</a></div></div></div>'
    ) % dict(code=code, title=esc(r['title']), kind=esc(r['kind']), x=ico('x', 18), cells=''.join(cells), play=ico('play'))


def preview(r):
    code = r['code']
    head = ''.join('<th scope="col"%s>%s</th>' % (' style="text-align:right"' if r['right'][i] else '', esc(h)) for i, h in enumerate(r['head']))
    rows = ''.join('<tr>' + ''.join('<td class="dt__td nw" data-label="%s"%s>%s</td>' % (esc(r['head'][i] if i < len(r['head']) else ''), ' style="text-align:right"' if i < len(r['right']) and r['right'][i] else '', esc(c)) for i, c in enumerate(row)) + '</tr>' for row in r['rows'])
    foot = ''
    if r['foot']:
        foot = '<tfoot>' + ''.join('<tr>' + ''.join('<th>%s</th>' % esc(c) for c in row) + '</tr>' for row in r['foot']) + '</tfoot>'
    n = len(r['rows'])
    wide = ' style="max-width:1180px"' if len(r['head']) > 7 else ''
    return (
        '<div class="modal modal--full rep-pv" id="pv-%(code)s" data-code="%(code)s-preview" role="dialog" aria-modal="true" aria-labelledby="pv-%(code)s-t">'
        '<a class="modal__backdrop" href="#" aria-label="Close" tabindex="-1"></a><div class="modal__box">'
        '<div class="modal__head"><div><h2 class="modal__title" id="pv-%(code)s-t">%(title)s – preview</h2>'
        '<p class="modal__desc">%(kind)s · %(code)s · A4 preview of the report as it will print</p></div><a class="modal__close" href="#" aria-label="Close"></a></div>'
        '<div class="modal__body rep-pv__body"><div class="paper-bar rep-pv__bar rep-top"><a class="btn" href="#sheet-%(code)s">%(back)sChange filters</a></div>'
        '<article class="paper rep-paper" data-code="%(code)s-paper"%(wide)s><header class="paper__head"><div><div class="paper__brand">The Aviv Kochi'
        '<small>Bristow Road, Willingdon Island, Kochi 682 003, Kerala · GSTIN 32AACCE1226H1Z9</small></div></div>'
        '<div class="paper__meta"><strong>%(title)s</strong><br>%(code)s · 01-10-2026 to 22-10-2026<br>Run by Anita Mohan · 22-10-2026 09:42</div></header>'
        '<div class="rep-summary"><div><strong>%(n)d</strong><span>rows shown</span></div><div><strong>22 Oct</strong><span>business date</span></div><div><strong>%(kind)s</strong><span>%(sub)s</span></div></div>'
        '<section data-code="%(code)s"><div class="s-scroll"><table class="dt__table rep-table dt--hug"><caption class="sr-only">%(title)s</caption><thead><tr>%(head)s</tr></thead><tbody>%(rows)s</tbody>%(foot)s</table></div></section>'
        '<footer class="paper__foot"><span class="paper__small">Aviv PMS · Front Desk reports · Page 1 of 1</span></footer></article>'
        '<div class="paper-bar rep-pv__bar rep-dl"><span class="field__hint">Download as</span>'
        '<a class="btn" href="#" data-doc="pdf">%(f)sPDF</a><a class="btn" href="#" data-doc="word">%(f)sWord</a><a class="btn" href="#" data-doc="excel">%(d)sExcel</a>'
        '<a class="btn btn--primary" href="#" data-doc="print">%(p)sPrint</a></div></div></div></div>'
    ) % dict(code=code, title=esc(r['title']), kind=esc(r['kind']), sub=esc(r['sub']), n=n, head=head, rows=rows, foot=foot, wide=wide,
             back=ico('chevron-left'), f=ico('file-text'), d=ico('download'), p=ico('printer'))


def main():
    variants = read_variants()
    assert len(variants) == 28, len(variants)
    s = open(LIB, encoding='utf-8').read()
    regen = 'sheet-FD-R01' in s
    if regen:
        a = s.index('<div class="modal modal--lg rep-fsheet" id="sheet-FD-R01"')
        b = s.index('<!-- Help box')
        s = s[:a] + s[b:]
    # 1 period bar and header filter go
    s, c1 = (s, 0) if regen else re.subn(r'\s*<form data-code="FD-22-period".*?</form>', '', s, flags=re.S)
    if not regen:
        a = s.index('<label class="hfilter__btn"')
        b = s.index('</form>', s.index('<form class="hfilter"')) + len('</form>')
        s = s[:a] + s[b:]
    # 2 Open buttons
    s, c2 = (s, 0) if regen else re.subn(r'<a class="btn btn--sm btn--primary" href="%sreport-viewer\.html#(FD-R\d+)" data-leads-to="FD-R\d+">Open</a>' % re.escape(FOLDER),
                    r'<a class="btn btn--sm btn--primary" href="#sheet-\1" data-opens="\1">Open</a>', s)
    # 3 sheets + previews before </main>
    blocks = ''.join(sheet(variants[k]) + preview(variants[k]) for k in sorted(variants))
    k = s.index('<!-- Help box')
    s = s[:k] + blocks + '\n          ' + s[k:]
    s = s.replace('<a href="/front-desk/fd-22-front-desk-reports/report-viewer.html">FD-22-1</a>', 'the report sheet and the A4 preview of each report')
    s = s.replace('All front desk reports with filters, print and export', 'All front desk reports: Open, choose the filters, Run report, then download as PDF / Word / Excel or print')
    open(LIB, 'w', encoding='utf-8', newline='\n').write(s)
    if regen:
        print('regenerated the sheets and previews'); return
    print('period bar removed', c1, '| Open buttons', c2, '| sheets', len(variants))
    # 4 links elsewhere
    n = 0
    for top in sorted(os.listdir('.')):
        if top in ('docs', 'tools', 'node_modules', '.git', 'assets', 'css', 'PMS_Claude_Code_Build_Prompts', '.claude') or not os.path.isdir(top):
            continue
        for root, dirs, files in os.walk(top):
            for f in files:
                if not f.endswith(('.html', '.js')):
                    continue
                p = os.path.join(root, f)
                if p.replace('\\', '/') in (LIB, VIEW):
                    continue
                t = open(p, encoding='utf-8').read()
                if 'report-viewer.html' not in t:
                    continue
                u = re.sub(r'(?:/front-desk/fd-22-front-desk-reports/)report-viewer\.html#(FD-R\d+)[A-Za-z0-9_-]*', FOLDER + r'#pv-\1', t)
                u = u.replace('/front-desk/fd-22-front-desk-reports/report-viewer.html', FOLDER)
                if u != t:
                    open(p, 'w', encoding='utf-8', newline='\n').write(u); n += 1
    print('pages with re-pointed links:', n)
    # 5 retire the viewer
    arch = '../live screens_ARCHIVE/fd22-report-viewer-2026-11-16'
    os.makedirs(arch, exist_ok=True)
    for f in ('report-viewer.html', 'report-viewer.css'):
        shutil.move('front-desk/fd-22-front-desk-reports/' + f, arch + '/' + f)
    print('viewer archived to', arch)


main()
