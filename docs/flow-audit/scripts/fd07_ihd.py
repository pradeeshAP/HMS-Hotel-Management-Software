"""FD-07 In-house Guests: rebuild every guest drawer (modal--drawer #FKnnnnn) as the "ihd" design (2026-12-08).
Keeps every link and fact of the old drawer; idempotent (skips a drawer already built)."""
import re, sys, html, datetime as dt

P = sys.argv[1]
s = open(P, encoding='utf-8').read()
BD = dt.date(2026, 10, 22)          # hotel business date of the demo
MON = {m: i for i, m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(), 1)}


def ic(n, sz=16):
    return (f'<svg class="icon" width="{sz}" height="{sz}" viewBox="0 0 24 24" aria-hidden="true" '
            f'focusable="false"><use href="/assets/icons/sprite.svg#{n}"/></svg>')


def txt(x):
    return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', x)).split())


def day(d, m):
    return dt.date(2026, MON[m], int(d))


def parse_a(a):
    href = re.search(r'href="([^"]*)"', a).group(1)
    lead = re.search(r'data-leads-to="([^"]*)"', a)
    icon = re.search(r'sprite\.svg#([\w-]+)', a).group(1)
    return dict(href=href, lead=lead.group(1) if lead else None, icon=icon, label=txt(a))


def attrs(a):
    return f'href="{a["href"]}"' + (f' data-leads-to="{a["lead"]}"' if a['lead'] else '')


def build(key, m):
    title = txt(re.search(r'id="%s-t">(.*?)</h2>' % key, m).group(1))
    name = title.split(' – ')[0]
    desc = txt(re.search(r'<p class="modal__desc">(.*?)</p>', m).group(1))
    _, units, status = [x.strip() for x in desc.split(' · ')]
    body = re.search(r'<div class="fd-summary">(.*?)<dl class="s-kv">', m, re.S).group(1).strip()
    tags = re.sub(r'\s+', ' ', body)                       # loyalty pill / nationality flag, as they are
    dd = [x.strip() for x in re.findall(r'<dd>(.*?)</dd>', m, re.S)]
    rooms = re.sub(r'\s+', ' ', dd[0])
    stay = txt(dd[1]); guests = txt(dd[2]); rate = txt(dd[3])
    folio = re.sub(r'\s+', ' ', dd[4]); dep = txt(dd[5]); billto = txt(dd[6]); contact = txt(dd[7])
    phone, _, email = contact.partition(' · ')
    sm = re.match(r'(\d+) (\w+) → (\d+) (\w+) · (\d+) nights?', stay)
    a, d, n = day(sm.group(1), sm.group(2)), day(sm.group(3), sm.group(4)), int(sm.group(5))
    done = max(0, min(n, (BD - a).days))
    pct = round(100 * done / n) if n else 0
    if status == 'due out today':
        night_l, night_v = 'Checks out', 'today by 12:00'
    else:
        night_l, night_v = f'Night {done + 1} of {n}', f'out {d.strftime("%a")} {d.day} {sm.group(4)}'
    pm = re.match(r'Pre-auth (₹[\d,.]+) · paid (₹[\d,.]+)', dep)
    preauth, paid = pm.group(1), pm.group(2)
    due = 'fd-money--due' in folio
    fol_v = txt(re.search(r'<span class="fd-money[^"]*">(.*?)</span>', folio).group(1))
    chip = re.search(r'<span class="fd-chip[^"]*">.*?</span>', folio)
    chip = chip.group(0) if chip else ''

    secs = re.findall(r'<h3 class="fd-h3">(.*?)</h3>\s*<div class="fd-qa">(.*?)</div>', m, re.S)
    acts = {h: [parse_a(x) for x in re.findall(r'<a .*?</a>', q, re.S)] for h, q in secs}
    folio_a = next(x for x in acts['Billing'] if x['label'] == 'Folio')
    out_a = next(x for x in acts['Records'] if x['label'] == 'Check-out')
    groups = [
        ('Stay', acts['Stay']),
        ('Guest service', acts['Guest service']),
        ('Billing and records', [x for x in acts['Billing'] if x is not folio_a]
         + [x for x in acts['Records'] if x is not out_a]),
    ]

    def tile(x):
        warn = ' ihd-act--warn' if x['label'] == 'Cancel check-in' else ''
        return f'<a class="ihd-act{warn}" {attrs(x)}><span class="ihd-act__ic">{ic(x["icon"], 17)}</span><span class="ihd-act__t">{html.escape(x["label"])}</span></a>'

    grid = ''.join(f'<section class="ihd-grp"><h3 class="ihd-h">{h}</h3><div class="ihd-acts">{"".join(tile(x) for x in xs)}</div></section>'
                   for h, xs in groups)
    st_cls = 'ihd-status--out' if status == 'due out today' else 'ihd-status--in'
    return f'''<div class="modal__box ihd">
              <header class="ihd-hero">
                <div class="ihd-hero__top">
                  <span class="ihd-eyebrow">{ic("bed", 13)}In-house guest · {key}</span>
                  <a class="modal__close ihd-x" href="#main" aria-label="Close">{ic("x", 18)}</a>
                </div>
                <h2 class="ihd-name" id="{key}-t">{html.escape(name)}</h2>
                <div class="ihd-hero__row">
                  <span class="ihd-rooms">{rooms}</span>
                  <span class="ihd-units">{html.escape(units)}</span>
                  <span class="ihd-status {st_cls}">{html.escape(status)}</span>
                </div>
                {f'<div class="ihd-tags">{tags}</div>' if tags else ''}
              </header>
              <div class="modal__body ihd-body">
                <section class="ihd-stay" aria-label="Stay">
                  <div class="ihd-stay__end"><span>Arrived</span><b>{a.strftime("%a")} {a.day} {sm.group(2)}</b></div>
                  <div class="ihd-stay__mid">
                    <span class="ihd-stay__l">{night_l}</span>
                    <span class="ihd-stay__bar" role="img" aria-label="{done} of {n} nights stayed"><i style="--w:{pct}%"></i></span>
                    <span class="ihd-stay__s">{n} night{"s" if n != 1 else ""} · {night_v}</span>
                  </div>
                  <div class="ihd-stay__end ihd-stay__end--r"><span>Departs</span><b>{d.strftime("%a")} {d.day} {sm.group(4)}</b></div>
                </section>
                <section class="ihd-money" aria-label="Money">
                  <div class="ihd-m{' ihd-m--due' if due else ''}"><span>Folio balance</span><b>{html.escape(fol_v)}</b>{chip}</div>
                  <div class="ihd-m"><span>Pre-auth</span><b>{preauth}</b></div>
                  <div class="ihd-m"><span>Deposit paid</span><b>{paid}</b></div>
                </section>
                <dl class="ihd-facts">
                  <div><dt>{ic("users", 14)}Guests</dt><dd>{html.escape(guests)}</dd></div>
                  <div><dt>{ic("tag", 14)}Rate · plan</dt><dd>{html.escape(rate)}</dd></div>
                  <div><dt>{ic("briefcase", 14)}Bill to</dt><dd>{html.escape(billto)}</dd></div>
                  <div><dt>{ic("phone", 14)}Phone</dt><dd>{html.escape(phone)}</dd></div>
                  <div class="ihd-facts__w"><dt>{ic("mail", 14)}Email</dt><dd>{html.escape(email)}</dd></div>
                </dl>
                {grid}
              </div>
              <footer class="modal__foot ihd-foot">
                <a class="btn ihd-foot__b" {attrs(folio_a)}>{ic("receipt", 16)}Folio</a>
                <a class="btn btn--primary ihd-foot__b" {attrs(out_a)}>{ic("log-out", 16)}Check-out</a>
              </footer>
            </div>'''


n = 0
def repl(mo):
    global n
    whole, key = mo.group(0), mo.group(2)
    if 'class="modal__box ihd"' in whole:
        return whole
    box_i = whole.find('<div class="modal__box">')
    head = whole[:box_i].replace('class="modal modal--drawer"', 'class="modal modal--drawer modal--ihd"', 1)
    # the old box ends with the modal's own closing </div>; keep whatever trails after it
    old_box_end = whole.rfind('</div>')               # closes .modal
    n += 1
    return head + build(key, whole) + '\n          ' + whole[old_box_end:]

s2 = re.sub(r'(<div class="modal modal--drawer" id="(FK\d+)".*?)(?=<div class="modal |</main>)', repl, s, flags=re.S)
open(P, 'w', encoding='utf-8').write(s2)
print('rebuilt', n)
