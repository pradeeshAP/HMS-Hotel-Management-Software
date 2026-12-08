#!/usr/bin/env python3
"""RS-18 Guest Profile v7 (user 2026-12-02, third pass: "no repeated information or icons, no blank space").

Record of how the current gp-nnnn.html pages were built (all pages are already converted, so a run skips them).
It worked on the earlier tabbed pages (`<div class="gx-tabs gx-sections">`) and
  - removes the Call / Email buttons from the hero (mobile and email are links in the details panel),
  - merges Contact + Identity + Preferences into ONE rail panel "Guest details" (no icon per row; Country only when it
    differs from Nationality) and deletes the right-hand "at a glance" column (Next stay, Preferences, Profile record
    repeated the hero, the Stays section and the Activity list),
  - rebuilds the work column: Left: Stays, then one row Notes | ID documents | Activity; right: Reviews, Chats.
    A section with nothing in it is only a header line (title, one-line note, action) – no empty box, no second button.
Run again safely: a page that already has `gw-stays` is skipped.   Usage: python gp_v7_workspace.py [--dry]
"""
import glob
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
DIR = os.path.join(ROOT, 'reservation', 'rs-18-guest-profile')
SPRITE = '/assets/icons/sprite.svg'
TITLES = ('Mr', 'Mrs', 'Ms', 'Miss', 'Dr', 'Mx', 'Prof')


def ic(name, size=16, cls='icon'):
    return (f'<svg class="{cls}" width="{size}" height="{size}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
            f'<use href="{SPRITE}#{name}"/></svg>')


def txt(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s or '')).strip()


def parse_sections(t):
    out = {}
    for sid, code, body in re.findall(
            r'<section class="gx-panel gx-sec" id="sec-([\w-]+)" data-code="([^"]+)" aria-label="[^"]+">'
            r'<header.*?</header><div class="gx-sec__body">(.*?)</div></section>', t, re.S):
        out[sid] = (code, body)
    return out


def parse_table(body):
    heads = []
    for th in re.findall(r'<th[^>]*>(.*?)</th>', body, re.S):
        m = re.search(r'class="srt-l srt-l--a"[^>]*>(.*?)</label>', th, re.S)
        heads.append(txt(m.group(1) if m else th))
    tb = body.split('<tbody>', 1)[1] if '<tbody>' in body else ''
    rows = []
    for tr in re.findall(r'<tr[^>]*>(.*?)</tr>', tb, re.S):
        rows.append(dict(zip(heads, re.findall(r'<td[^>]*>(.*?)</td>', tr, re.S))))
    return rows


def booking(td):
    m = re.search(r'<a [^>]*href="([^"]+)"', td or '')
    return (m.group(1) if m else '#', txt(td))


def pill(td):
    m = re.search(r'<span class="pill[^"]*">.*?</span>', td or '', re.S)
    return m.group(0) if m else f'<span class="pill">{txt(td)}</span>'


def initials(name):
    w = [x for x in name.split() if x not in TITLES]
    return (w[0][0] + (w[1][0] if len(w) > 1 else '')).upper() if w else '?'


def panel(cls, sid, code, icon, title, note='', actions='', body='', count=''):
    n = f'<span class="gw-n">{count}</span>' if count != '' else ''
    sub = f'<small>{note}</small>' if note else ''
    body_html = f'<div class="gw-b">{body}</div>' if body else ''
    bare = '' if body else ' gw-p--bare'
    return (f'<section class="gx-panel gw-p {cls}{bare}" id="sec-{sid}" data-code="{code}"><header class="gw-h">'
            f'<span class="gx-ic">{ic(icon, 18)}</span><div class="gw-h__t"><h3>{title}{n}</h3>{sub}</div>{actions}</header>'
            f'{body_html}</section>')


# ───────── rail: one "Guest details" panel ─────────
def rail(t):
    contact = {}
    for label, dd in re.findall(r'<div class="gx-crow">.*?<span>([^<]+)</span>\s*</dt>\s*<dd>(.*?)</dd>', t, re.S):
        contact[txt(label)] = dd.strip()
    cells = {txt(k): txt(v) for k, v in re.findall(r'<div class="gx-cell[^"]*">\s*<dt[^>]*>(.*?)</dt>\s*<dd>(.*?)</dd>', t, re.S)}
    prefs = [txt(x) for x in re.findall(r'<span class="gx-chip">(.*?)</span>', t, re.S)]
    rows = ''.join(f'<div class="gd-r gd-r--wide"><dt>{label}</dt><dd>{contact[label]}</dd></div>'
                   for label in ('Mobile', 'Email', 'Address') if label in contact)
    nat = cells.get('Nationality', '')
    items = [(label, cells[label]) for label in ('Gender', 'Nationality', 'Country', 'Language') if label in cells
             and not (label == 'Country' and cells[label] == nat)]
    idr = ''
    for i, (label, val) in enumerate(items):
        wide = ' gd-r--wide' if (i == len(items) - 1 and len(items) % 2) else ''
        flow = ' data-flow="rs18-lang"' if label == 'Language' else ''
        idr += f'<div class="gd-r{wide}"><dt{flow}>{label}</dt><dd>{val}</dd></div>'
    if 'Access needs' in cells:
        idr += f'<div class="gd-r gd-r--wide"><dt>Access needs</dt><dd>{cells["Access needs"]}</dd></div>'
    chips = ''.join(f'<span class="gx-chip">{p}</span>' for p in prefs)
    pref = (f'<div class="gd-prefs" data-code="RS-18-2"><h4>Preferences</h4><div class="gx-chips">{chips}</div></div>' if chips else '')
    return ('<aside class="gx-col gx-col--about" aria-label="Guest details"><section class="gx-panel gd" data-code="RS-18-1">'
            f'<header class="gw-h"><span class="gx-ic">{ic("user", 18)}</span><div class="gw-h__t"><h3>Guest details</h3></div></header>'
            f'<dl class="gd-list">{rows}</dl><dl class="gd-list gd-list--id" data-code="RS-18-id">{idr}</dl>{pref}</section></aside>')


# ───────── work column ─────────
def stays(up, past):
    up_rows = parse_table(up[1]) if '<table' in up[1] else []
    past_rows = parse_table(past[1]) if '<table' in past[1] else []
    parts = []
    if up_rows:
        parts.append(f'{len(up_rows)} upcoming')
    parts.append(f'{len(past_rows)} past' if past_rows else 'no past stays yet')
    note = ' · '.join(parts) if (up_rows or past_rows) else 'No stays yet'
    body = ''
    both = bool(up_rows and past_rows)
    if up_rows:
        body += f'<div class="gw-blk" data-code="{up[0]}">' + ('<div class="gw-sub"><h4>Upcoming</h4></div>' if both else '') + '<div class="gw-cards">'
        for r in up_rows:
            href, no = booking(r.get('Booking'))
            body += (f'<article class="gw-stay"><header><a class="gw-stay__no" href="{href}" data-leads-to="RS-07">{no}</a>{pill(r.get("Status"))}</header>'
                     f'<p class="gw-stay__dates">{txt(r.get("Stay"))}</p><p class="gw-stay__room">{txt(r.get("Rooms"))}</p>'
                     f'<footer><span class="gw-c"><small>Balance</small><b class="num">{txt(r.get("Balance"))}</b></span>'
                     f'<a class="gw-go" href="{href}" data-leads-to="RS-07">Open reservation</a></footer></article>')
        body += '</div></div>'
    if past_rows:
        body += f'<div class="gw-blk" data-code="{past[0]}">' + ('<div class="gw-sub"><h4>Past stays</h4></div>' if both else '') + '<ul class="gw-rows">'
        for r in past_rows:
            href, no = booking(r.get('Booking'))
            body += (f'<li class="gw-row"><div class="gw-c gw-c--main"><a class="gw-row__no" href="{href}" data-leads-to="RS-07">{no}</a>'
                     f'<span class="gw-row__dates">{txt(r.get("Stay"))}</span></div>'
                     f'<div class="gw-c"><small>Rooms</small><b>{txt(r.get("Rooms"))}</b></div>'
                     f'<div class="gw-c"><small>Nights</small><b class="num">{txt(r.get("Nights"))}</b></div>'
                     f'<div class="gw-c"><small>Revenue</small><b class="num">{txt(r.get("Revenue"))}</b></div>'
                     f'<div class="gw-c"><small>Source</small><b>{txt(r.get("Source"))}</b></div>'
                     f'<div class="gw-c gw-c--st">{pill(r.get("Status"))}</div></li>')
        body += '</ul></div>'
    act = ''
    if not (up_rows or past_rows):
        act = '<a class="btn btn--sm gw-act" href="/reservation/rs-05-new-reservation/#new" data-leads-to="RS-05">New booking</a>'
    return panel('gw-stays', 'stays', up[0], 'bed', 'Stays', note, act, body)


def notes(sec):
    cards = re.findall(r'<div class="card">(.*?)</div>', sec[1], re.S)
    act = f'<a class="btn btn--sm gw-act" href="#rs18-add-note">{ic("plus", 15)}Add note</a>'
    if not cards:
        slot = f'<a class="gw-add" href="#rs18-add-note">{ic("plus", 15)}Add note</a>'
        return panel('gw-notep', 'notes', sec[0], 'pen-line', 'Notes', 'No notes yet', '', slot)
    items = ''
    for c in cards:
        title = txt(re.search(r'<strong>(.*?)</strong>', c, re.S).group(1)) if '<strong>' in c else 'Note'
        paras = re.findall(r'<p(?: class="field__hint")?>(.*?)</p>', c, re.S)
        text = txt(paras[0]) if paras else ''
        meta = txt(paras[1]) if len(paras) > 1 else ''
        items += f'<li class="gw-note"><p class="gw-note__t">{title}</p><p class="gw-note__x">{text}</p><small>{meta}</small></li>'
    return panel('gw-notep', 'notes', sec[0], 'pen-line', 'Notes', '', act, f'<ul class="gw-notes">{items}</ul>', len(cards))


def documents(sec):
    slot = f'<a class="gw-add" href="#rs18-add-doc">{ic("plus", 15)}Add document</a>'
    return panel('gw-docp', 'documents', sec[0], 'id-card', 'ID documents', 'None yet – ID proofs are scanned at check-in (FD-03)', '', slot)


def doc_modal(sec):
    form = sec[1].split('<div class="s-actions', 1)[0].strip()
    return ('<div class="modal" id="rs18-add-doc" data-flow="add-form" role="dialog" aria-modal="true" aria-labelledby="rs18-add-doc-t">'
            '<a class="modal__backdrop" href="#" aria-label="Close without saving" tabindex="-1"></a>'
            '<form class="modal__box" action="#" novalidate><div class="modal__head"><div>'
            '<h2 class="modal__title" id="rs18-add-doc-t">Add document</h2>'
            '<p class="modal__desc">An ID proof for this guest. The number is shown masked after saving.</p></div>'
            f'<a class="modal__close" href="#" aria-label="Close">{ic("x", 18)}</a></div>'
            f'<div class="modal__body">{form}</div>'
            '<div class="modal__foot"><a class="btn" href="#">Cancel</a><a class="btn btn--primary" href="#flow-done">Save document</a></div>'
            '</form></div>')


def reviews(sec):
    b = sec[1]
    inbox = '<a class="btn btn--sm gw-act" href="/reputation-manager/rpm-02-review-inbox/" data-leads-to="RPM-02">Open the Review Inbox</a>'
    s = re.search(r'Post-stay survey (\d+): NPS (\S+) · overall ([\d.]+ / \d+) · open cases: (.*?)(?: · <a|</p>)', b, re.S)
    rows = parse_table(b) if '<table' in b else []
    alert = re.search(r'<p>(<span class="pill pill--cancelled">.*?)</p>', b, re.S)
    if not (s or rows or alert):
        return panel('gw-revp', 'reviews', sec[0], 'star', 'Reviews &amp; feedback', 'No review, survey answer or case for this guest yet', inbox)
    body = f'<div class="gw-alert">{alert.group(1)}</div>' if alert else ''
    left = right = ''
    if s:
        yr, nps, overall, cases = s.group(1), s.group(2), s.group(3), txt(s.group(4)).rstrip('·').strip()
        links = re.findall(r'<a class="fd-link" href="(/reputation-manager/rpm-(?:11|13)[^"]*)" data-leads-to="(RPM-\d+)">([^<]+)</a>', b)
        lk = ''.join(f'<a class="gw-link" href="{h}" data-leads-to="{c}">{l}</a>' for h, c, l in links)
        cval = 'None' if cases.lower() == 'none' else cases.replace('see Cases', 'See Cases')
        left = (f'<div class="gw-survey"><div class="gw-sub"><h4>Post-stay survey {yr}</h4>{lk}</div><div class="gw-stats">'
                f'<div class="gw-stat"><small>NPS</small><b class="num">{nps}</b></div>'
                f'<div class="gw-stat"><small>Overall</small><b class="num">{overall}</b></div>'
                f'<div class="gw-stat"><small>Open cases</small><b>{cval}</b></div></div></div>')
    if rows:
        right = '<ul class="gw-revs">'
        for r in rows:
            site = txt(r.get('Website'))
            rt = txt(r.get('Rating'))
            n = (re.match(r'(\d(?:\.\d)?)/', rt) or [None, '0'])[1]
            score = rt.split('·')[1].strip() if '·' in rt else ''
            m2 = re.search(r'<a class="fd-link" href="([^"]+)" data-leads-to="([^"]+)">([^<]+)</a>', r.get('Review', ''))
            lnk = f'<a class="btn btn--sm" href="{m2.group(1)}" data-leads-to="{m2.group(2)}">{m2.group(3)}</a>' if m2 else ''
            right += (f'<li class="gw-rev"><div class="gw-rev__main"><b>{site}</b><span class="gw-stars" style="--n:{n}" role="img" aria-label="{n} out of 5 stars">★★★★★</span>'
                      f'<small>{score + " · " if score else ""}{txt(r.get("Date"))}</small></div>'
                      f'<span class="gw-chip">{txt(r.get("Status · reply"))}</span>{lnk}</li>')
        right += '</ul>'
    both = ' gw-revgrid--two' if (left and right) else ''
    body += f'<div class="gw-revgrid{both}">{left}{right}</div>'
    return panel('gw-revp', 'reviews', sec[0], 'star', 'Reviews &amp; feedback', '', inbox, body)


def chats(sec, guest):
    b = sec[1]
    msgs = re.findall(r'<li class="rc-msg rc-msg--(guest|staff)">\s*<span class="rc-msg__t">(.*?)</span>\s*<p>(.*?)</p>', b, re.S)
    link = '<a class="gw-link gw-act" href="/front-desk/fd-38-guest-communication/#gc-chat" data-leads-to="FD-38">Open in Guest Relations</a>'
    if not msgs:
        return panel('gw-chatp', 'chats', sec[0], 'message-circle', 'Chats', 'No chat yet – chats start from the link in the booking confirmation', ''), False
    ctx = txt(re.search(r'<p class="field__hint">(.*?)</p>', b, re.S).group(1)) if 'field__hint' in b else ''
    items = ''
    for who, tm, text in msgs:
        text = txt(text)
        if who == 'staff':
            m = re.match(r'^(.*?)\s*[–-]\s*([^–]+?),\s*([^,]+)$', text)
            label = f'{m.group(2)} · {m.group(3)}' if m else 'Front Desk'
            text = m.group(1) if m else text
        else:
            label = guest
        items += f'<li class="gw-msg gw-msg--{who}"><div class="gw-bub"><p>{text}</p><small>{label} · {txt(tm)}</small></div></li>'
    return panel('gw-chatp', 'chats', sec[0], 'message-circle', 'Chats', ctx, link, f'<ol class="gw-msgs">{items}</ol>', len(msgs)), True


def activity(sec, row):
    items = ''
    for title, sub, tm in re.findall(
            r'<li class="notif__item">\s*<span class="notif__text">\s*<strong>(.*?)</strong>\s*<span>(.*?)</span>\s*</span>\s*<span class="notif__time">(.*?)</span>',
            sec[1], re.S):
        title = txt(title)
        kind = 'profile' if title.startswith('Profile') else ('booking' if title.startswith('Booking') else 'other')
        parts = txt(tm).split()
        day, mon, hm = ('22', 'Oct', parts[1]) if parts[0] == 'Today' else (parts + ['', '', ''])[:3]  # business date 22 Oct
        items += (f'<li class="gw-ev gw-ev--{kind}"><span class="gw-ev__d"><b>{day}</b><i>{mon}</i></span>'
                  f'<div class="gw-ev__c"><b>{title}</b><small><span>{txt(sub)}</span><time>{hm}</time></small></div></li>')
    return panel('gw-actp', 'history', sec[0], 'history', 'Activity', '', '', f'<ol class="gw-tl{" gw-tl--row" if row else ""}">{items}</ol>')


def convert(path, dry=False):
    t = open(path, encoding='utf-8', newline='').read()
    if 'gw-stays' in t or 'gx-sections' not in t:
        return 'skip'
    secs = parse_sections(t)
    need = ['upcoming', 'stay-history', 'notes', 'documents', 'history', 'reviews-feedback', 'chats']
    if any(k not in secs for k in need):
        raise ValueError('sections missing')
    guest = re.sub(r'^(Mr|Mrs|Ms|Miss|Dr|Mx|Prof)\s+', '', txt(re.search(r'<h2 class="gx-name">(.*?)</h2>', t, re.S).group(1)))
    first = guest.split()[0] if guest else 'Guest'
    chat_html, has_chat = chats(secs['chats'], first)
    act = activity(secs['history'], False)
    # two columns on wide screens: left Stays, then Notes | ID documents | Activity in one row; right Reviews, Chats
    work = ('<div class="gx-sections gw"><div class="gw-top"><div class="gw-col">' + stays(secs['upcoming'], secs['stay-history'])
            + '<div class="gw-trio">' + notes(secs['notes']) + documents(secs['documents']) + act + '</div></div>'
            + '<div class="gw-col">' + reviews(secs['reviews-feedback']) + chat_html + '</div></div></div>')
    a = t.index('<div class="gx-tabs gx-sections">')
    last = t.index('id="sec-chats"', a)
    e = t.index('</section>', last) + len('</section>')
    assert t[e:e + 6] == '</div>'
    e += 6
    new_rail = rail(t)
    t = t[:a] + work + t[e:]
    t = re.sub(r'<aside class="gx-col gx-col--about".*?</aside>', lambda m: new_rail, t, count=1, flags=re.S)
    t = re.sub(r'<aside class="gx-col gx-col--side".*?</aside>', '', t, count=1, flags=re.S)
    t = re.sub(r'<div class="gx-acts">.*?</div>', '', t, count=1, flags=re.S)
    anchor = '<div class="modal" id="rs18-erase"'
    t = t.replace(anchor, doc_modal(secs['documents']) + anchor, 1)
    if not dry:
        open(path, 'w', encoding='utf-8', newline='').write(t)
    return 'ok'


def main():
    dry = '--dry' in sys.argv
    res = {}
    for f in sorted(glob.glob(os.path.join(DIR, 'gp-*.html'))):
        try:
            r = convert(f, dry)
        except Exception as ex:  # noqa: BLE001
            r = 'ERROR ' + str(ex)
            print(os.path.basename(f), r)
        res[r.split()[0]] = res.get(r.split()[0], 0) + 1
    print(res)


if __name__ == '__main__':
    main()
