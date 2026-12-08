"""Room -> in-house guest details as the Front Desk screens show them (FD-06 Guest and booking pop-ups, from FD-41),
falling back to the RS-06 booking list (bk.py) for fields a pop-up lacks."""
import re, os, datetime as dt
import bk
ROOT = 'D:/PMS (OR) HMS/live screens'
MON = {'Jan': 1, 'Feb': 2, 'Mar': 3, 'Apr': 4, 'May': 5, 'Jun': 6, 'Jul': 7, 'Aug': 8, 'Sep': 9, 'Oct': 10, 'Nov': 11, 'Dec': 12}


def _d(day, mon):
    m = MON[mon]
    return dt.date(2026 if m >= 9 else 2027, m, int(day))


def load():
    B = {b['id']: b for b in bk.load()}
    s = open(ROOT + '/front-desk/fd-06-room-board/index.html', encoding='utf8').read()
    out = {}
    for m in re.finditer(r'<div class="modal modal--sm" id="gb-(\d+)" data-code="FD-06-gb"', s):
        rm = m.group(1)
        t = s[m.start():s.find('modal__foot', m.start())]
        g = lambda k: (re.search(r'<dt>%s</dt>\s*<dd>([^<]*)</dd>' % k, t) or [None, ''])[1].strip()
        name = re.search(r'<b>([^<]+)</b>', t).group(1)
        bkid = g('Booking')
        b = B.get(bkid, {})
        stay = g('Stay')
        ms = re.match(r'(\d+)(?: (\w{3}))? – (\d+) (\w{3})', stay)
        if ms:
            d1, m1, d2, m2 = ms.groups(); arr, dep = _d(d1, m1 or m2), _d(d2, m2)
        else:
            arr, dep = b.get('arr'), b.get('dep')
        guests = g('Guests')
        ma = re.match(r'(\d+) adults?(?: \+ (\d+) child(?:ren)?)?', guests)
        ad, ch = (int(ma.group(1)), int(ma.group(2) or 0)) if ma else (b.get('adults', 1), b.get('children', 0))
        rt = (re.search(r'(GDLX|PDLX|DLXS|PRMS)', g('Room')) or [None, b.get('rt', '')])[1]
        out[rm] = dict(room=rm, guest=name, id=bkid, arr=arr, dep=dep, adults=ad, children=ch,
                       meal=g('Meal plan') or b.get('meal', 'CP'), rt=rt, total=g('Total'), balance=g('Balance due'))
    return out


def d(x):
    return x.strftime('%d-%m-%Y') if x else '–'
