#!/usr/bin/env python3
"""tools/add-phone-labels.py - shorter button words on a phone (pop-up footers).

A pop-up footer with four buttons ("Guest profile | Modify | Open booking | Close") does not fit one
line of a phone. This script wraps the words that can go in <span class="ph-x"> (hidden on phones only,
see css/aviv/responsive.css "Phone round 3") and gives the button an aria-label with the full text:
    Guest profile  ->  Profile        Open booking  ->  Booking        Deactivate now  ->  Deactivate
The laptop and tablet views show every word as before.

    python tools/add-phone-labels.py            (every page; safe to run again)
"""
import glob
import re
import sys

# label -> (hidden start, shown rest) or (shown start, hidden end)
PREFIX = {
    'Guest profile': ('Guest ', 'profile'),
    'Open booking': ('Open ', 'booking'),
    'Open folio': ('Open ', 'folio'),
    'Open reservation': ('Open ', 'reservation'),
    'Send payment link': ('Send ', 'payment link'),
    'Paper checklist': ('Paper ', 'checklist'),
    'Issue credit note': ('Issue ', 'credit note'),
}
SUFFIX = {
    'Deactivate now': ('Deactivate', ' now'),
    'Dispose / transfer': ('Dispose', ' / transfer'),
    'Mark done / close': ('Mark done', ' / close'),
    'Shorten the stay': ('Shorten', ' the stay'),
    'Save & print voucher': ('Save & print', ' voucher'),
    'Save &amp; print voucher': ('Save &amp; print', ' voucher'),
    'Save &amp; print QR': ('Save &amp; print', ' QR'),
    'Transfer to city ledger': ('Transfer', ' to city ledger'),
    'Back to this booking': ('Back', ' to this booking'),
    'Back to rooms': ('Back', ' to rooms'),
    'Continue to review': ('Continue', ' to review'),
    'Create and send link': ('Create', ' and send link'),
    'Add selected': ('Add', ' selected'),
}
FOOT = re.compile(r'(<div class="modal__foot[^"]*">)(.*?)(</div>)', re.S)
BTN = re.compile(r'<(a|button)\b([^>]*class="[^"]*\bbtn\b[^"]*"[^>]*)>(.*?)</\1>', re.S)
SVG = re.compile(r'\s*<svg\b.*?</svg>\s*', re.S)


def fix_button(m):
    tag, attrs, inner = m.group(1), m.group(2), m.group(3)
    if 'ph-x' in inner or '<' in SVG.sub('', inner):
        return m.group(0)
    svg = SVG.search(inner)
    text = re.sub(r'\s+', ' ', SVG.sub('', inner)).strip()
    if text in PREFIX:
        a, b = PREFIX[text]
        new = '<span class="ph-x">%s</span><span class="ph-c">%s</span>' % (a, b)
    elif text in SUFFIX:
        a, b = SUFFIX[text]
        new = '%s<span class="ph-x">%s</span>' % (a, b)
    else:
        return m.group(0)
    if 'aria-label=' not in attrs:
        attrs += ' aria-label="%s"' % text
    return '<%s%s>%s%s</%s>' % (tag, attrs, svg.group(0) if svg else '', new, tag)


def process(path):
    t = open(path, encoding='utf-8', newline='').read()
    if 'modal__foot' not in t:
        return False
    out = FOOT.sub(lambda m: m.group(1) + BTN.sub(fix_button, m.group(2)) + m.group(3), t)
    if out != t:
        open(path, 'w', encoding='utf-8', newline='').write(out)
        return True
    return False


def main():
    pages = sys.argv[1:] or [p for p in glob.glob('./**/*.html', recursive=True)
                             if not re.match(r'.[\\/](docs|node_modules|\.git)[\\/]', p)]
    n = sum(process(p) for p in pages)
    print('pages changed:', n, 'of', len(pages))


if __name__ == '__main__':
    main()
