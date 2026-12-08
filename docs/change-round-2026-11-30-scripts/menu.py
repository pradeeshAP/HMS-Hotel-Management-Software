"""Menu change 2026-11-30 (user):
* Channel Queue (RS-23) moves from the Reservations group to Revenue Management (after Parity).
* Reservations, Sales and Revenue Management share ONE Shift Handover (RS-28, in the Reservations group):
  the CM-08 items (?dept=sales, ?dept=revenue) are removed from the Sales and Revenue Management groups.
Run:  python docs/change-round-2026-11-30-scripts/menu.py        (all pages; safe to re-run)
"""
import re, os, glob, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SKIP = ('docs', 'dev-tools', 'PMS_Claude_Code_Build_Prompts', 'tools', 'assets', 'css', 'js', 'node_modules', '.git')

ITEM_RS23 = re.compile(r' *<a class="nav__item[^"]*" href="/reservation/rs-23-channel-booking-queue/" data-nav="RS-23"[^>]*>.*?</a>\r?\n', re.S)
ITEM_CM08 = re.compile(r' *<a class="nav__item[^"]*" href="/common/cm-08-shift-handover/\?dept=(?:sales|revenue)" data-nav="CM-08"[^>]*>.*?</a>\r?\n', re.S)
ITEM_RV09 = re.compile(r' *<a class="nav__item[^"]*" href="[^"]*" data-nav="RV-09"[^>]*>.*?</a>\r?\n', re.S)


def group_span(h, g):
    m = re.search(r'<details class="nav__sub" data-group="%s"[^>]*>.*?</details>' % re.escape(g), h, re.S)
    return m


def fix(h):
    if 'data-nav="RS-23"' not in h and 'dept=sales' not in h and 'dept=revenue' not in h:
        return h
    # 1. one Shift Handover for Reservations + Sales + Revenue Management
    for g in ('sales', 'rv'):
        m = group_span(h, g)
        if m:
            blk = ITEM_CM08.sub('', m.group(0))
            h = h[:m.start()] + blk + h[m.end():]
    # 2. Channel Queue: Reservations -> Revenue Management
    mr = group_span(h, 'reservations')
    mv = group_span(h, 'rv')
    if mr and mv:
        im = ITEM_RS23.search(mr.group(0))
        if im:
            item = im.group(0)
            was_active = 'nav__item is-active' in item
            blk = mr.group(0)[:im.start()] + mr.group(0)[im.end():]
            if was_active:  # the page is RS-23: open the new group instead of the old one
                blk = re.sub(r'(<details class="nav__sub" data-group="reservations")[^>]*>', r'\1>', blk, count=1)
            h = h[:mr.start()] + blk + h[mr.end():]
            mv = group_span(h, 'rv')
            vb = mv.group(0)
            pad = re.match(r' *', ITEM_RV09.search(vb).group(0)).group(0) if ITEM_RV09.search(vb) else '            '
            cut = len(re.match(r' *', item).group(0)) - len(pad)
            if cut > 0:  # re-indent to the Revenue Management list
                item = re.sub(r'(?m)^ {%d}' % cut, '', item)
            elif cut < 0:
                item = re.sub(r'(?m)^( +)', ' ' * -cut + r'\1', item)
            p9 = ITEM_RV09.search(vb)
            pos = p9.end() if p9 else vb.rfind('</div>')
            vb = vb[:pos] + item + vb[pos:]
            if was_active:
                vb = re.sub(r'(<details class="nav__sub" data-group="rv")>', r'\1 open>', vb, count=1)
            h = h[:mv.start()] + vb + h[mv.end():]
    return h


if __name__ == '__main__':
    only = sys.argv[1:]
    files = [os.path.join(ROOT, x) for x in only] if only else glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True)
    n = 0
    for fp in files:
        rel = os.path.relpath(fp, ROOT).replace(os.sep, '/')
        if rel.split('/')[0] in SKIP:
            continue
        with open(fp, encoding='utf8', errors='surrogateescape', newline='') as f:
            s = f.read()
        t = fix(s)
        if t != s:
            with open(fp, 'w', encoding='utf8', errors='surrogateescape', newline='') as f:
                f.write(t)
            n += 1
    print('pages changed', n)
