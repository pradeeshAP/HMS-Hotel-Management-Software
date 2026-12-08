"""Round 2026-11-14 C: module report pages follow the RS-21 flow.

Open (library) -> filter sheet  #rep-filters  (From / To + the report's own filters)
Run report      -> the A4 page with one bar: back · Change filters · period · PDF / Word / Excel / Print

* the header Filter panel (.hctl / .hfilter) and the header "Export PDF / Excel" button go;
  their fields move into the filter sheet;
* the old period bar (form.pq-rep, "Download as" select, Run / Download) goes;
* library pages (rep-row lists) open  <page>/#rep-filters .
Idempotent: pages that already have id="rep-filters" are skipped.
Run from the project root:  python docs/flow-audit/scripts/report_filter_first.py
"""
import html
import os
import re
import sys

ROOT = os.getcwd()
ICON = '<svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#{}"/></svg>'
CHEV = ICON.format('chevron-down')


def libraries():
    out = []
    for top in sorted(os.listdir(ROOT)):
        if not os.path.isdir(top) or top.startswith(('.', 'docs', 'tools', 'css', 'js', 'assets', 'dev-tools', 'PMS_', 'reservation')):
            continue
        for d in sorted(os.listdir(top)):
            p = os.path.join(top, d, 'index.html')
            if os.path.exists(p) and 'rep-row' in open(p, encoding='utf-8').read():
                out.append(p)
    return out


OPEN_RE = re.compile(r'(<a class="btn[^"]*" href=")(/[^"#]+/)("[^>]*>(?:<svg.*?</svg>)?Open</a>)')


def dedupe_options(sel):
    seen = set()

    def keep(m):
        key = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', m.group(0))).strip().lower()
        if key in seen:
            return ''
        seen.add(key)
        return m.group(0)
    return re.sub(r'<option[^>]*>.*?</option>', keep, sel, flags=re.S)


def fields_from_hfilter(block, code):
    out = []
    for i, lab in enumerate(re.findall(r'<label class="hf-f">(.*?)</label>', block, re.S)):
        name = re.search(r'<span class="hf-f__l">(.*?)</span>', lab, re.S).group(1).strip()
        fid = f'rf-{code}-{i}'
        sel = re.search(r'<select[^>]*>(.*?)</select>', lab, re.S)
        if sel:
            nm = re.search(r'name="([^"]*)"', lab)
            opts = dedupe_options(sel.group(1))
            ctl = (f'<div class="field__wrap"><select class="field__input field__input--select" id="{fid}"'
                   f'{" name=%s" % chr(34) + nm.group(1) + chr(34) if nm else ""}>{opts}</select>{CHEV}</div>')
            out.append((name, f'<div class="field"><label class="field__label" for="{fid}">{name}</label>{ctl}</div>'))
        else:
            inp = re.search(r'<input([^>]*)>', lab).group(1)
            inp = re.sub(r'\sclass="[^"]*"', '', inp)
            fw = ' data-fw="s"' if 'type="date"' in inp else ''
            out.append((name, f'<div class="field"{fw}><label class="field__label" for="{fid}">{name}</label>'
                              f'<input class="field__input" id="{fid}"{inp}></div>'))
    return out


def fields_from_pq(block, code):
    out = []
    for f in re.findall(r'<div class="field"[^>]*>.*?</div>(?:</div>)?', block, re.S):
        lab = re.search(r'<label class="field__label"[^>]*>(.*?)</label>', f, re.S)
        if not lab or lab.group(1).strip().lower().startswith('download'):
            continue
        if '<select' in f:
            continue  # a select inside .field__wrap – handled below
        name = lab.group(1).strip()
        inp = re.search(r'<input([^>]*)>', f).group(1)
        inp = re.sub(r'\s(class|id)="[^"]*"', '', inp)
        fid = f'rf-{code}-p{len(out)}'
        fw = ' data-fw="s"' if 'type="date"' in inp else ''
        out.append((name, f'<div class="field"{fw}><label class="field__label" for="{fid}">{name}</label>'
                          f'<input class="field__input" id="{fid}"{inp}></div>'))
    return out


def fmt(d):
    y, m, dd = d.split('-')
    return f'{dd}-{m}-{y}'


def transform(path, lib_url):
    s = open(path, encoding='utf-8').read()
    if 'id="rep-filters"' in s:
        return False
    code = re.search(r'<body[^>]*data-screen="([^"]+)"', s).group(1)
    lc = code.lower()
    title = re.search(r'<h1 class="page-header__title">(.*?)</h1>', s, re.S).group(1).strip()

    fields = []
    # 1. header Filter panel -> fields, then remove it
    m = re.search(r'\s*<div class="page-header__filters"><div class="hctl">.*?</form>\s*</div></div>', s, re.S)
    if m:
        fields += fields_from_hfilter(m.group(0), lc)
        s = s[:m.start()] + s[m.end():]
    # 2. old period bar inside the paper bar
    m = re.search(r'<form[^>]*class="pq-rep"[^>]*>.*?</form>', s, re.S)
    if m:
        have = {n.lower() for n, _ in fields}
        fields += [f for f in fields_from_pq(m.group(0), lc) if f[0].lower() not in have]
    # From / To always first
    names = [n.lower() for n, _ in fields]
    if 'from' not in names:
        fields.insert(0, ('From', f'<div class="field" data-fw="s"><label class="field__label" for="rf-{lc}-from">From</label>'
                                  f'<input class="field__input" id="rf-{lc}-from" name="from" type="date" value="2026-10-01"></div>'))
    if 'to' not in names:
        fields.insert(1, ('To', f'<div class="field" data-fw="s"><label class="field__label" for="rf-{lc}-to">To</label>'
                                f'<input class="field__input" id="rf-{lc}-to" name="to" type="date" value="2026-10-22"></div>'))
    dates = dict()
    for n, f in fields:
        v = re.search(r'value="(\d{4}-\d\d-\d\d)"', f)
        if n.lower() in ('from', 'to') and v:
            dates[n.lower()] = v.group(1)
    period = f'{fmt(dates.get("from", "2026-10-01"))} to {fmt(dates.get("to", "2026-10-22"))}'

    # 3. header export button(s)
    s = re.sub(r'<a class="btn ph-ic" href="#exported">.*?</a>', '', s, flags=re.S)
    s = re.sub(r'\s*<div class="page-header__actions[^"]*">\s*</div>', '', s)

    # 4. paper bar -> RS-21 preview bar
    pb = re.search(r'<div class="paper-bar no-print">(.*?)</div>(?=\s*<)', s, re.S)
    # the paper bar may contain the pq-rep form with nested divs: cut up to the closing of the bar
    start = s.index('<div class="paper-bar no-print">')
    back = re.search(r'<a class="btn pb-back"[^>]*>.*?</a>', s[start:], re.S).group(0)
    depth, i = 0, start
    for t in re.finditer(r'<div\b|</div>', s[start:]):
        depth += 1 if t.group(0) == '<div' else -1
        if depth == 0:
            end = start + t.end()
            break
    bar = (f'<div class="paper-bar no-print rep-bar">{back}'
           f'<a class="btn" href="#rep-filters">{ICON.format("filter")}Change filters</a>'
           f'<span class="rep-bar__p">{period}</span><span class="s-spacer"></span>'
           f'<span class="field__hint">Download as</span>'
           f'<a class="btn" href="#rep-file">{ICON.format("file-text")}PDF</a>'
           f'<a class="btn" href="#rep-file">{ICON.format("file-text")}Word</a>'
           f'<a class="btn" href="#rep-file">{ICON.format("download")}Excel</a>'
           f'<a class="btn btn--primary" href="#rep-file">{ICON.format("printer")}Print</a></div>')
    s = s[:start] + bar + s[end:]

    # 5. filter sheet + file toast before </main>
    body = '\n'.join(f for _, f in fields)
    sheet = f'''
          <div class="modal modal--lg rep-fsheet" id="rep-filters" data-code="{code}-filters" role="dialog" aria-modal="true" aria-labelledby="rep-filters-t">
            <a class="modal__backdrop" href="#main" aria-label="Close" tabindex="-1"></a>
            <div class="modal__box">
              <div class="modal__head"><div><h2 class="modal__title" id="rep-filters-t">{title}</h2><p class="modal__desc">{code} · choose the filters, then run the report</p></div><a class="modal__close" href="#main" aria-label="Close">{ICON.format("x")}</a></div>
              <div class="modal__body"><div class="rep-filters rep-f2">
{body}
              </div></div>
              <div class="modal__foot"><a class="btn" href="{lib_url}">Cancel</a><span class="s-spacer"></span><a class="btn btn--primary" href="#main">{ICON.format("play")}Run report</a></div>
            </div>
          </div>
          <div class="fd-toast" id="rep-file" role="status" aria-live="polite">{ICON.format("download")}<div class="fd-toast__text">{html.escape(re.sub("<[^>]+>", "", title))} – file ready<small>{period}. The file is created for the filters chosen and logged in the audit log.</small></div><a class="fd-toast__x" href="#main" aria-label="Dismiss">{ICON.format("x")}</a></div>
'''
    i = s.rindex('</main>')
    s = s[:i] + sheet + s[i:]
    open(path, 'w', encoding='utf-8', newline='\n').write(s)
    return True


def main():
    changed = 0
    for lib in libraries():
        ls = open(lib, encoding='utf-8').read()
        lib_url = '/' + os.path.dirname(lib).replace(os.sep, '/') + '/'
        targets = set(OPEN_RE.findall(ls))
        for _, url, _ in targets:
            p = os.path.join(ROOT, url.strip('/').replace('/', os.sep), 'index.html')
            if os.path.exists(p) and 'class="paper-bar no-print"' in open(p, encoding='utf-8').read():
                changed += transform(p, lib_url)
        def has_sheet(url):
            p = os.path.join(ROOT, url.strip('/').replace('/', os.sep), 'index.html')
            return os.path.exists(p) and 'id="rep-filters"' in open(p, encoding='utf-8').read()
        ls2 = OPEN_RE.sub(lambda m: m.group(1) + m.group(2) + ('#rep-filters' if has_sheet(m.group(2)) else '') + m.group(3), ls)
        if ls2 != ls:
            open(lib, 'w', encoding='utf-8', newline='\n').write(ls2)
    print('report pages changed:', changed)


if __name__ == '__main__':
    sys.exit(main())
