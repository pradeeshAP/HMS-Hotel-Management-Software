#!/usr/bin/env python3
"""tools/add-field-pack.py - marks every form field with the room it needs on a phone.

On a phone (<= 760 px) css/aviv/responsive.css lays the fields of a form out as a wrapping row:
  data-fw="x"  very short content (a number, a code, a short choice)  -> three per row
  data-fw="s"  short content (a date, a time, a choice, a phone no.)  -> two per row
  (no mark)    long content (names, notes, long choices, toggles)    -> the whole width
The mark is only read inside the phone media query, so the laptop and tablet views are untouched.

usage:  python tools/add-field-pack.py            (all pages; safe to run again)
        python tools/add-field-pack.py <page> ... (only these pages)
"""
import glob
import math
import re
import sys

ROOT = '.'
OPEN = re.compile(r'<div class="(field(?: [^"]*)?)"([^>]*)>')
TAG = re.compile(r'<(/?)div\b[^>]*>')


def block_end(t, start):
    depth = 0
    for m in TAG.finditer(t, start):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return m.end()
    return -1


def strip(s):
    s = re.sub(r'<svg.*?</svg>', '', s, flags=re.S)
    s = re.sub(r'<[^>]+>', '', s)
    s = s.replace('&amp;', '&').replace('&nbsp;', ' ')
    return re.sub(r'\s+', ' ', s).strip()


def attr(tag, name):
    m = re.search(r'\b' + name + r'="([^"]*)"', tag)
    return m.group(1) if m else None


def classify(inner, cls):
    if 'field--wide' in cls or 'fd-fieldset' in cls:
        return None
    lab = re.search(r'<label class="field__label"[^>]*>(.*?)</label>', inner, flags=re.S)
    toggle = 'field--toggle' in cls
    if toggle:
        sw = re.search(r'<label class="sw"[^>]*>(.*?)</label>', inner, flags=re.S)
        if not sw:
            return None
        text = strip(sw.group(1))
        need = 8 * len(text) + 56
        lab_len = 0
    else:
        if not lab:
            return None
        lab_len = len(strip(lab.group(1)).replace('*', '').strip()) + 2
        need = 0
    if 'class="dpk"' in inner or 'class="dpk ' in inner:       # the date picker (a button and a pop-up)
        return 's' if lab_len <= 48 else None
    controls = re.findall(r'<(input|select|textarea)\b([^>]*)>', inner)
    real = [c for c in controls if (attr(c[1], 'type') or 'text') not in ('hidden',)]
    if not toggle:
        if len(real) != 1:
            return None
        kind, tag = real[0]
        typ = (attr(tag, 'type') or 'text').lower()
        if kind == 'textarea':
            return None
        if kind == 'select':
            sel = re.search(r'<select\b[^>]*>(.*?)</select>', inner, flags=re.S)
            opts = re.findall(r'<option\b([^>]*)>(.*?)</option>', sel.group(1), flags=re.S) if sel else []
            if not opts:
                return None
            chosen = [strip(o[1]) for o in opts if 'selected' in o[0]] or [strip(opts[0][1])]
            longest = max(len(strip(o[1])) for o in opts)
            n = max(len(chosen[0]), 0.7 * longest)
            need = 7 * n + 56
        elif typ == 'number' or (typ == 'text' and ((attr(tag, 'inputmode') or '') in ('decimal', 'numeric') or ' num' in ' ' + (attr(tag, 'class') or ''))):
            v = attr(tag, 'value') or attr(tag, 'placeholder') or ''
            mx = attr(tag, 'max') or ''
            n = max(len(v), len(mx), 6 if 'money' in inner else 3)
            need = 64 + 8 * n
            if 'class="field__wrap' in inner:
                need += 22
        elif typ == 'date':
            need = 150
        elif typ == 'time':
            need = 130
        elif typ == 'tel':
            need = 150
        elif typ in ('text', 'search'):
            ml = attr(tag, 'maxlength')
            if ml and ml.isdigit() and int(ml) <= 14:
                need = 8 * int(ml) + 32
            else:
                return None
        else:
            return None
        if 'class="field__wrap' in inner and kind == 'input' and not (typ == 'number' or ' num' in ' ' + (attr(tag, 'class') or '')) and kind != 'select':
            need += 22
    # the label may take up to three lines in a third of the row, two in a half
    if need <= 104 and lab_len <= 45:
        return 'x'
    if need <= 163 and lab_len <= 48:
        return 's'
    return None


def process(path):
    t = open(path, encoding='utf-8', newline='').read()
    out, pos, changed = [], 0, False
    for m in OPEN.finditer(t):
        if m.start() < pos:
            continue
        end = block_end(t, m.start())
        if end < 0:
            continue
        inner = t[m.end():end]
        cls, rest = m.group(1), m.group(2)
        rest = re.sub(r' data-fw="[^"]*"', '', rest)
        fw = classify(inner, cls)
        new = '<div class="%s"%s%s>' % (cls, rest, (' data-fw="%s"' % fw) if fw else '')
        if new != m.group(0):
            out.append(t[pos:m.start()])
            out.append(new)
            pos = m.end()
            changed = True
    if changed:
        out.append(t[pos:])
        open(path, 'w', encoding='utf-8', newline='').write(''.join(out))
    return changed


def main():
    pages = sys.argv[1:] or [p for p in glob.glob(ROOT + '/**/*.html', recursive=True)
                             if not re.match(r'.[\\/](docs|node_modules|\.git)[\\/]', p)]
    n = 0
    for p in pages:
        try:
            if process(p):
                n += 1
        except Exception as e:  # keep going
            print('skip', p, e)
    print('pages changed:', n, 'of', len(pages))


if __name__ == '__main__':
    main()
