"""Round 2026-11-16 (user): every Export / Print / PDF / Word / Excel / Download control gets data-doc="…"
so js/theme/doc-export.js can open the A4 preview and save real PDF / Word / Excel files or print.
  step 1  controls that only showed a toast / "file ready" pop-up  -> data-doc
  step 2  (retired) paper pages get their bar from wire_doc_export3.py
Idempotent: a control that already has data-doc is left alone. Run from the project root.  --dry shows counts only."""
import os, re, sys, collections

DRY = '--dry' in sys.argv
SKIP_DIRS = {'docs', 'tools', 'dev-tools', 'node_modules', '.git', 'assets', 'css', 'js', 'PMS_Claude_Code_Build_Prompts', '.claude'}

PDF = re.compile(r'^(pdf|download pdf|export pdf|save as pdf|download as pdf)$', re.I)
XLS = re.compile(r'^(excel|excel \(\.xlsx\)|export excel|download excel|export to excel|xlsx)$', re.I)
DOC = re.compile(r'^(word|export word|download word)$', re.I)
PRN = re.compile(r'^(print|print page|print this page|print list|print report)$', re.I)
EXP = re.compile(r'^(export|download|export pdf / excel|print / export|print / pdf|export csv|export list|export grid|download grid|export comparison|export report|export data|csv|export all)$', re.I)


def kind(label):
    l = label.strip()
    if PDF.match(l): return 'pdf'
    if XLS.match(l): return 'excel'
    if DOC.match(l): return 'word'
    if PRN.match(l): return 'print'
    if EXP.match(l): return 'export'
    l2 = re.sub(r'(?<=[A-Za-z\)])\d+$', '', l).strip()      # a count badge glued to the label ("PDF10")
    if l2 != l:
        return kind(l2)
    if re.search(r'template|backup|guest.{0,6}s data|labels? file', l, re.I):
        return None
    if re.match(r'^print(\s|$)', l, re.I): return 'print'
    if re.match(r'^(export|download)(\s|$)', l, re.I): return 'export'
    return None


TAG = re.compile(r'<(a|button)\b([^>]*)>(.*?)</\1>', re.S)


def convert(s, stats, path):
    def rep(m):
        tag, attrs, inner = m.group(1), m.group(2), m.group(3)
        if 'data-doc' in attrs:
            return m.group(0)
        label = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', inner)).strip().replace('&amp;', '&')
        k = kind(label)
        if not k:
            return m.group(0)
        cls = re.search(r'class="([^"]*)"', attrs)
        cls = cls.group(1) if cls else ''
        if re.search(r'\b(nav__item|hmenu|hm-)', cls):
            return m.group(0)
        href = re.search(r'href="([^"]*)"', attrs)
        href = href.group(1) if href else None
        if tag == 'a':
            if href is None or not (href.startswith('#') or href == ''):
                return m.group(0)            # a link to another screen keeps navigating
            if href.startswith('#') and len(href) > 1 and re.match(r'#(?:pdf|word|xlsx|excel)$', href):
                pass
        stats[k] += 1
        return '<%s data-doc="%s"%s>%s</%s>' % (tag, k, attrs, inner, tag)

    return TAG.sub(rep, s)


BAR = ('<div class="paper-bar rep-dl no-print" data-doc-bar><span class="field__hint">Download as</span>'
       '<a class="btn" href="#" data-doc="pdf"><svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#file-text"/></svg>PDF</a>'
       '<a class="btn" href="#" data-doc="word"><svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#file-text"/></svg>Word</a>'
       '<a class="btn" href="#" data-doc="excel"><svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#download"/></svg>Excel</a>'
       '<a class="btn btn--primary" href="#" data-doc="print"><svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#printer"/></svg>Print</a></div>')


def paper_pages(s):
    """top-level paper articles outside pop-ups (position of the article start)"""
    out = []
    for m in re.finditer(r'<article class="(?:[^"]* )?paper(?: [^"]*)?"', s):
        before = s[:m.start()]
        # inside a modal? count open .modal divs roughly: last modal start after last main start without a closing page
        k = before.rfind('<div class="modal')
        if k != -1 and 'id=' in before[k:k + 400]:
            # inside a pop-up when no later closing of that modal is certain; treat as pop-up
            tail = s[k:m.start()]
            if tail.count('<div') > tail.count('</div>'):
                continue
        out.append(m.start())
    return out


def add_bar(s, stats):
    if 'data-doc="print"' in s or 'data-doc-bar' in s:
        return s
    if 'class="modal modal--full rep-pv' in s:      # RS-21 style pages own their bars
        return s
    pos = paper_pages(s)
    if not pos:
        return s
    # one bar after the last paper article of the page
    last = pos[-1]
    end = s.index('</article>', last) + len('</article>')
    # the closing of a nested article is not expected inside a paper; guard with a depth count
    depth, i = 0, last
    for t in re.finditer(r'<article\b|</article>', s[last:]):
        depth += 1 if t.group(0).startswith('<article') else -1
        if depth == 0:
            end = last + t.end()
            break
    stats['bars'] += 1
    return s[:end] + '\n          ' + BAR + s[end:]


def main():
    stats = collections.Counter()
    pages = 0
    for top in sorted(os.listdir('.')):
        if top in SKIP_DIRS or not os.path.isdir(top):
            continue
        for root, dirs, files in os.walk(top):
            for f in files:
                if not f.endswith('.html'):
                    continue
                p = os.path.join(root, f)
                s = open(p, encoding='utf-8').read()
                n = convert(s, stats, p)
                if n != s:
                    pages += 1
                    if not DRY:
                        open(p, 'w', encoding='utf-8', newline='\n').write(n)
    print('pages changed:', pages, dict(stats))


main()
