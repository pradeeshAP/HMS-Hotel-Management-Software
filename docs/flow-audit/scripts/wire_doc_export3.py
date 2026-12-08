"""Round 2026-11-16 (user): "Print" must really print, on every document page.
Output / document pages hold one paper per record (all records of a screen stacked) or a single paper.
  * pages with papers outside pop-ups  -> ONE "Download as PDF / Word / Excel / Print" bar before the first paper (top of the documents)
  * papers inside pop-ups               -> a bar right below the paper, inside the pop-up
  * the hint "Print with Ctrl+P" is replaced (the Print button does it)
Replaces the bars of wire_doc_export.py (data-doc-bar). Idempotent. Run from the project root."""
import os, re

SKIP = {'docs', 'tools', 'dev-tools', 'node_modules', '.git', 'assets', 'css', 'js', 'PMS_Claude_Code_Build_Prompts', '.claude'}
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr'}
ICON = '<svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#%s"/></svg>'
BAR = ('<div class="paper-bar rep-dl no-print" data-doc-bar><span class="field__hint">Download as</span>'
       '<a class="btn" href="#" data-doc="pdf">' + ICON % 'file-text' + 'PDF</a>'
       '<a class="btn" href="#" data-doc="word">' + ICON % 'file-text' + 'Word</a>'
       '<a class="btn" href="#" data-doc="excel">' + ICON % 'download' + 'Excel</a>'
       '<a class="btn btn--primary" href="#" data-doc="print">' + ICON % 'printer' + 'Print</a></div>')
OLD_BAR = re.compile(r'\n?\s*<div class="paper-bar rep-dl no-print" data-doc-bar>.*?</div>(?=\s*<|$)', re.S)
TAG = re.compile(r'<!--.*?-->|<(/?)([a-zA-Z][\w:-]*)((?:[^>"\']|"[^"]*"|\'[^\']*\')*?)(/?)>', re.S)


def ancestors(s, pos):
    stack = []
    for m in TAG.finditer(s, 0, pos):
        if m.group(0).startswith('<!--'):
            continue
        close, tag, attrs, selfc = m.group(1), m.group(2).lower(), m.group(3), m.group(4)
        if tag in VOID or selfc:
            continue
        if close:
            for i in range(len(stack) - 1, -1, -1):
                if stack[i][0] == tag:
                    del stack[i:]
                    break
        else:
            stack.append((tag, m.start(), attrs))
    return stack


def paper_starts(s):
    return [m.start() for m in re.finditer(r'<article class="(?:[^"]* )?paper(?: [^"]*)?"', s)]


def closing(s, start):
    depth = 0
    for t in re.finditer(r'<article\b|</article>', s[start:]):
        depth += 1 if t.group(0).startswith('<article') else -1
        if depth == 0:
            return start + t.end()
    return None


def process(s):
    s = OLD_BAR.sub('', s)
    if 'class="modal modal--full rep-pv' in s:
        return s
    starts = paper_starts(s)
    if not starts:
        return s
    ins = []                       # (position, text)
    first_page_paper = None
    done_modals = set()
    for a in starts:
        anc = ancestors(s, a)
        modal = [x for x in anc if x[0] == 'div' and re.search(r'class="[^"]*\bmodal\b', x[2])]
        if modal:
            m0 = modal[-1][1]
            if m0 in done_modals:
                continue
            end = closing(s, a)
            if end and 'data-doc' not in s[end:end + 1500].split('</article>')[0][:1500]:
                done_modals.add(m0)
                ins.append((end, '\n' + BAR))
            continue
        if first_page_paper is None:
            first_page_paper = (a, anc)
    if first_page_paper:
        a, anc = first_page_paper
        # an existing Print button outside pop-ups (header, bar) already prints: nothing to add
        head_end = s.find('</header>', s.find('<main'))
        before = s[:a]
        if 'data-doc="print"' not in before and 'data-doc="print"' not in s[a:] .split('</main>')[0][:0]:
            # outermost element under <main> that holds the first paper
            main_i = [i for i, x in enumerate(anc) if x[0] == 'main']
            if main_i and main_i[0] + 1 < len(anc):
                pos = anc[main_i[0] + 1][1]
            else:
                pos = a
            if 'data-doc="print"' not in s[s.find('<main'):]:
                ins.append((pos, BAR + '\n          '))
    for pos, txt in sorted(ins, reverse=True):
        s = s[:pos] + txt + s[pos:]
    return s


def hints(s):
    s = s.replace('Print or save as PDF with Ctrl+P', 'Print or save as PDF with the buttons')
    s = s.replace('Print with Ctrl+P · ', '')
    s = re.sub(r'\bprint with Ctrl\+P\b', 'use the Print button', s)
    s = re.sub(r'\bPrint with Ctrl\+P\b', 'Use the Print button', s)
    s = re.sub(r'\bCtrl\+P to print\b', 'the Print button prints', s)
    return s


n = 0
for top in sorted(os.listdir('.')):
    if top in SKIP or not os.path.isdir(top):
        continue
    for root, dirs, files in os.walk(top):
        for f in files:
            if not f.endswith('.html'):
                continue
            p = os.path.join(root, f)
            s = open(p, encoding='utf-8').read()
            if 'class="paper' not in s and 'data-doc-bar' not in s and 'Ctrl+P' not in s:
                continue
            t = hints(process(s))
            if t != s:
                open(p, 'w', encoding='utf-8', newline='\n').write(t)
                n += 1
print('pages changed:', n)
