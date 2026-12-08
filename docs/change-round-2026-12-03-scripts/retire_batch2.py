"""Retire the screens removed by items 42, 48, 49 (Minibar), 54, 55, 56 (Lost & Found), 35 (Linen pantry issue).
Report tiles are taken out of the report libraries first (tab counts kept right), then lib/retire.py repoints or removes
every link in the project and archives the folders."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr
from retire import retire


def drop_tiles(P, codes):
    s = rd(P); o = s
    for c in codes:
        s = re.sub(r'\s*<article class="rep-row" data-code="%s-tile">.*?</article>' % c, '', s, flags=re.S)
    panels = re.findall(r'<section class="stabs__panel" aria-label="([^"]+)">(.*?)</section>', s, re.S)
    cnt = {name: len(re.findall(r'<article class="rep-row"', body)) for name, body in panels}
    s = re.sub(r'(<label for="rp-\d+">([^<]*)<span class="stabs__n">)\d+', lambda m: m.group(1) + str(cnt.get(m.group(2), 0)), s)
    # a tab left empty goes away
    for name, n in cnt.items():
        if n == 0:
            m = re.search(r'<label for="(rp-\d+)">%s<span class="stabs__n">0</span></label>' % re.escape(name), s)
            if m:
                s = s.replace(m.group(0), '')
                s = re.sub(r'\s*<input type="radio" name="rp" id="%s"[^>]*>' % m.group(1), '', s)
                s = re.sub(r'\s*<section class="stabs__panel" aria-label="%s">.*?</section>' % re.escape(name), '', s, count=1, flags=re.S)
    if s != o:
        wr(P, s); print('tiles out of', P.split('/')[1], cnt)


drop_tiles('lost-and-found/lf-09-lost-and-found-reports/index.html', ['LF-R04', 'LF-R05'])
drop_tiles('linen-and-amenities/ln-11-linen-and-amenities-reports/index.html', ['LN-R05'])
drop_tiles('minibar/mb-09-minibar-reports/index.html', ['MB-R02', 'MB-R03', 'MB-R07'])

retire({
    '/minibar/mb-03-posting-queue/': '/minibar/mb-02-room-minibar-status/',
    '/minibar/mb-04-replenishment/': '/minibar/mb-02-room-minibar-status/',
    '/minibar/mb-o02-cart-pick-list/': None,
    '/minibar/mb-r02-late-charges-and-recovery/': None,
    '/minibar/mb-r03-disputes-and-reversals/': None,
    '/minibar/mb-r07-minibar-cost/': None,
    '/lost-and-found/lf-08-valuables-safe-log/': '/lost-and-found/lf-06-storage-and-locations/',
    '/lost-and-found/lf-r04-lost-reports-and-match-rate/': None,
    '/lost-and-found/lf-r05-safe-access-log/': None,
    '/linen-and-amenities/ln-03-pantry-par-issue/': '/linen-and-amenities/ln-02-stock-by-location/',
    '/linen-and-amenities/ln-o01-pantry-issue-slip/': None,
    '/linen-and-amenities/ln-r05-pantry-issues/': None,
}, tag='2026-12-06')
