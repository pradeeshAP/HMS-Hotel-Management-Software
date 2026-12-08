"""RS-14 Group Reservation – rebuild the group detail (one .variant per group) in the gx- design.

One-off transform (2026-12-04, user: "completely restructure and redesign the group reservation detail
screen and all its sub-screens"). It reads the old variant markup (bk-bar, bk-hero, .stabs with seven
panels, RS-14c and RS-14a pop-ups) and writes the new structure:

  top bar (all groups · group switcher · actions)
  summary band  (name, status, hall / sales / rate plan, pick-up ring, stay ribbon, release cut-off)
  tabs          Overview · Room block · Rates & meals · Members · Billing & deposits · Communication · History
  pop-ups       RS-14c group confirmation as a letter, RS-14a release unused rooms

The list view, the rates form, the member table (sortable, paged) and every field id are kept.
Refuses to run twice (looks for class="gx").

usage: python rs14_detail_redesign.py reservation/rs-14-group-reservation/index.html
"""
import re
import sys
from datetime import date

PAGE = sys.argv[1]
TODAY = date(2026, 10, 22)          # hotel business date of the demo
YEAR = 2026
MON = {m: i + 1 for i, m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split())}
DOW = 'Mon Tue Wed Thu Fri Sat Sun'.split()
CODES = {'Garden Deluxe Room': 'GDLX', 'Pool Deluxe Room': 'PDLX', 'Deluxe Suite': 'DLXS', 'Premium Suite': 'PRMS'}


def ic(name, size=16, cls='icon'):
    return (f'<svg class="{cls}" width="{size}" height="{size}" viewBox="0 0 24 24" aria-hidden="true" '
            f'focusable="false"><use href="/assets/icons/sprite.svg#{name}"/></svg>')


def txt(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s)).strip()


def elem_end(t, start):
    tag = re.match(r'<(\w+)', t[start:]).group(1)
    depth = 0
    for m in re.compile(rf'<(/?){tag}\b[^>]*>').finditer(t, start):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return m.end()
    raise ValueError('unbalanced ' + tag)


def block(t, needle, tag='section', after=0):
    i = t.index(needle, after)
    s = t.rfind('<' + tag, 0, i)
    return s, elem_end(t, s)


def children(t, start):
    """Direct child elements of the element starting at start."""
    end = elem_end(t, start)
    pos = t.index('>', start) + 1
    out = []
    while True:
        m = re.compile(r'<(\w+)\b').search(t, pos)
        if not m or m.start() >= end - 2:
            break
        e = elem_end(t, m.start())
        out.append(t[m.start():e])
        pos = e
    return out


def dmy(s):
    """'Sun 22 Nov' / '3 Oct 2026' / '26 Sep 11:30' -> date"""
    m = re.search(r'(\d{1,2}) (\w{3})(?: (\d{4}))?', s)
    return date(int(m.group(3) or YEAR), MON[m.group(2)], int(m.group(1)))


def fmt(d, dow=True, year=False):
    s = f'{d.day} {list(MON)[d.month - 1]}'
    if dow:
        s = f'{DOW[d.weekday()]} {s}'
    if year:
        s += f' {d.year}'
    return s


def money(s):
    return int(round(float(re.sub(r'[^\d.]', '', s)) * 100))


def inr(paise):
    r = paise // 100
    s = str(r)
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        head = re.sub(r'(\d)(?=(\d\d)+$)', r'\1,', head)
        s = head + ',' + tail
    return '₹' + s + f'.{paise % 100:02d}'


def initials(name):
    parts = [p for p in re.split(r'\s+', name) if p and p[0].isalpha()]
    return (parts[0][0] + parts[-1][0]).upper() if len(parts) > 1 else name[:2].upper()


def badge(status):
    tone, icon = {'Definite': ('is-ok', 'check-circle'), 'Tentative': ('is-warn', 'clock'),
                  'Cancelled': ('is-bad', 'x-circle')}.get(status, ('', 'info'))
    return f'<span class="gx-badge {tone}">{ic(icon, 13)}{status}</span>'


def build(v, g, others):
    # ── read the old variant ────────────────────────────────────────────────────────────
    ds, de = block(v, 'data-code="RS-14-1"')
    det = v[ds:de]
    kv = {txt(k): d.strip() for k, d in re.findall(r'<dt[^>]*>(.*?)</dt>\s*<dd>(.*?)</dd>', det, re.S)}
    K = {k: txt(d) for k, d in kv.items()}
    hs, he = block(v, 'data-code="RS-14-hero"')
    hero = v[hs:he]
    members_n = int(re.search(r'(\d+) member bookings', hero).group(1))
    picked, total = map(int, re.search(r'<strong class="num">(\d+) / (\d+)</strong>', hero).groups())
    pct = round(picked * 100 / total) if total else 0

    ns, ne = block(det, 'data-code="RS-14-notes"')
    notes = det[ns:ne]
    note_id = re.search(r'<textarea[^>]*id="(f\d+)"', notes).group(1)
    note_txt = re.search(r'<textarea[^>]*>(.*?)</textarea>', notes, re.S).group(1)

    ts, te = block(det, 'data-code="RS-14-terms"')
    terms = det[ts:te]
    gs = terms.index('<div class="s-grid3">')
    fields = children(terms, gs)
    assert len(fields) == 9, (g, len(fields))
    hold_note = txt(re.search(r'<div class="s-note">(.*?)</div>', terms, re.S).group(1))
    cut_time = re.search(r'type="time"[^>]*value="([\d:]+)"', fields[1]).group(1)
    rl = fields[2]
    rl_day = re.search(r'value="(\d+)" checked', rl).group(1)
    rl_mon, rl_year = re.findall(r'<option value="\d+"[^>]*selected>(\w+)', rl)[:2]
    rooming_due = date(int(rl_year), MON[rl_mon], int(rl_day))
    block_type = txt(re.search(r'<option selected>(.*?)</option>', fields[0]).group(1)).split(' – ')[0]

    bs, be = block(v, 'data-code="RS-14-2"')
    bl = v[bs:be]
    nights = re.findall(r'<th scope="col" class="dt__th--right">(\w{3} \d+ \w{3})</th>', bl)
    rows = []
    for tr in re.findall(r'<tr>(.*?)</tr>', bl[bl.index('<tbody>'):], re.S):
        name = re.search(r'<strong>([^<]+)</strong>', tr).group(1)
        vals = list(map(int, re.findall(r'value="(\d+)"', tr)))
        pk = list(map(int, re.findall(r'picked (\d+)', tr)))
        rows.append((name, vals, pk))
    release_id = re.search(r'href="#(RS-14a-[^"]+)"', bl).group(1)

    rs, re_ = block(v, 'data-code="RS-14-rates"')
    rates = v[rs:re_]
    rates_inner = rates[rates.index('>') + 1:-len('</section>')]

    ms, me = block(v, 'data-code="RS-14-3"')
    mem = v[ms:me]
    ps = mem.find('<div class="pgw">')
    if ps < 0:                       # short lists have no pager wrapper
        ps = mem.index('<div class="s-scroll">')
    pgw = mem[ps:elem_end(mem, ps)]
    statuses = re.findall(r'data-label="Status"[^>]*>\s*<span class="pill ([\w-]+)">\s*<svg.*?</svg>([^<]+)</span>', pgw, re.S)
    stat_count = {}
    for cls, s in statuses:
        stat_count.setdefault(s.strip(), [cls, 0])[1] += 1

    bis, bie = block(v, 'data-code="RS-14-4"')
    bil = v[bis:bie]
    bkv = {txt(k): txt(d) for k, d in re.findall(r'<dt[^>]*>(.*?)</dt>\s*<dd>(.*?)</dd>', bil, re.S)}
    deps = []
    for tr in re.findall(r'<tr>(.*?)</tr>', bil[bil.index('<tbody>'):], re.S):
        due = txt(re.search(r'data-label="Due"[^>]*>(.*?)</td>', tr, re.S).group(1))
        what = txt(re.search(r'data-label="What"[^>]*>(.*?)</td>', tr, re.S).group(1))
        amt = txt(re.search(r'data-label="Amount"[^>]*>(.*?)</td>', tr, re.S).group(1))
        pill = re.search(r'(<span class="pill.*?</span>)', tr, re.S).group(1)
        deps.append((dmy(due), what, money(amt), txt(pill), pill))

    hi_s, hi_e = block(v, 'data-code="RS-14-6"')
    hist = [(txt(a), txt(b), txt(c)) for a, b, c in re.findall(
        r'<strong>(.*?)</strong>\s*<span>(.*?)</span>\s*</span>\s*<span class="notif__time">(.*?)</span>', v[hi_s:hi_e], re.S)]

    cs = v.index(f'<div class="modal modal--lg" id="RS-14-conf-{g}"')
    conf = v[cs:elem_end(v, cs)]
    rms = v.index(f'<div class="modal" id="{release_id}"')
    rel = v[rms:elem_end(v, rms)]

    # ── derived facts ──────────────────────────────────────────────────────────────────
    name = K['Name']
    gtype = K['Type']
    status = K['Status']
    arr, dep = dmy(K['Arrival']), dmy(K['Departure'])
    n_nights = (dep - arr).days
    cut = dmy(K['Cut-off date'])
    cut_days = (cut - TODAY).days
    contact_name, contact_phone = [x.strip() for x in K['Contact'].split('·')]
    email = K['Email']
    company = K['Company'] if K['Company'] not in ('–', '-', '') else ''
    hall = K['Halls'] if K['Halls'] not in ('–', '-', '') else ''
    per_night_block = [sum(r[1][i] for r in rows) for i in range(len(nights))]
    per_night_pick = [sum(r[2][i] for r in rows) for i in range(len(nights))]
    peak = max(per_night_block) if per_night_block else 0
    peak_night = nights[per_night_block.index(peak)] if per_night_block else ''
    open_rn = total - picked
    used_types = [r for r in rows if sum(r[1])]
    est = money(bkv['Estimated room charges'])
    collected = sum(a for d, w, a, s, p in deps if s.lower() in ('paid', 'received', 'collected'))
    created = dmy(hist[0][2]) if hist else TODAY
    gid = g.replace('-', '')
    type_icon = {'Wedding': 'sparkles', 'Conference': 'briefcase', 'Corporate': 'building-2'}.get(gtype, 'users')

    # ── top bar ────────────────────────────────────────────────────────────────────────
    sw = ''.join(f'<a href="#{o}"{" aria-current=\"page\"" if o == g else ""}>{o}</a>' for o in others)
    top = f'''<div class="gx-top">
                <a class="gx-back" href="#list">{ic('arrow-left', 16)}All groups</a>
                <nav class="gx-switch" aria-label="Open another group">{sw}</nav>
                <div class="gx-acts">
                  <a class="btn" href="/reservation/rs-15-rooming-list/#{g}" data-leads-to="RS-15">{ic('clipboard-list', 16)}Rooming list</a>
                  <a class="btn" href="/reservation/rs-12-cancellation/" data-leads-to="RS-12">{ic('user-x', 16)}Cancel group rooms</a>
                  <a class="btn btn--primary" href="#RS-14-conf-{g}" data-opens="RS-14c">{ic('send', 16)}Group confirmation</a>
                </div>
              </div>'''

    # ── summary band ───────────────────────────────────────────────────────────────────
    meta = []
    if hall:
        meta.append(f'<li>{ic("building", 14)}{hall}</li>')
    meta.append(f'<li>{ic("briefcase", 14)}Sales · {K["Sales person"]}</li>')
    meta.append(f'<li>{ic("tag", 14)}{K["Group rate plan"]}</li>')
    meta.append(f'<li>{ic("layers", 14)}{block_type} block</li>')
    if cut_days > 0:
        ck = ('is-warn' if cut_days <= 21 else '', str(cut_days), 'days left' if cut_days != 1 else 'day left')
    elif cut_days == 0:
        ck = ('is-warn', '0', 'today')
    else:
        ck = ('is-past', str(-cut_days), 'days ago' if cut_days != -1 else 'day ago')
    hero_new = f'''<section class="gx-hero" data-code="RS-14-hero">
                <div class="gx-who">
                  <span class="gx-mark">{ic(type_icon, 24)}</span>
                  <div class="gx-id">
                    <p class="gx-eyebrow">Group <b>{g}</b> · {gtype}</p>
                    <h2 class="gx-name">{name} {badge(status)}</h2>
                    <ul class="gx-meta">{''.join(meta)}</ul>
                  </div>
                  <div class="gx-pick" role="img" aria-label="{pct} percent of the block picked up">
                    <span class="gx-ring" style="--p:{pct}"><b>{pct}%</b></span>
                    <span class="gx-pick__t"><b class="num">{picked} / {total}</b><small>room-nights picked up</small></span>
                  </div>
                </div>
                <dl class="gx-stay">
                  <div class="gx-s"><dt>Arrival</dt><dd><b>{arr.day}</b><span>{DOW[arr.weekday()]} · {list(MON)[arr.month - 1]} {arr.year}<small>Check-in 15:00</small></span></dd></div>
                  <div class="gx-s gx-s--n" aria-label="{n_nights} nights"><i class="gx-line"></i><b>{n_nights}</b><small>night{'s' if n_nights != 1 else ''}</small><i class="gx-line"></i></div>
                  <div class="gx-s"><dt>Departure</dt><dd><b>{dep.day}</b><span>{DOW[dep.weekday()]} · {list(MON)[dep.month - 1]} {dep.year}<small>Check-out 12:00</small></span></dd></div>
                  <div class="gx-s"><dt>Member bookings</dt><dd><b>{members_n}</b><span>bookings<small>block {peak} rooms on the peak night</small></span></dd></div>
                  <div class="gx-s gx-s--key {ck[0]}"><dt>Release cut-off</dt><dd><b>{ck[1]}</b><span>{ck[2]}<small>{fmt(cut)} · {cut_time}</small></span></dd></div>
                </dl>
              </section>'''

    # ── tab 1 · overview ───────────────────────────────────────────────────────────────
    miles = [(created, 'Group created', hist[0][1].split('·')[-1].strip() if hist else '', 'plus', '')]
    for d, w, a, s, p in deps:
        late = d < TODAY and s.lower() not in ('paid', 'received', 'collected')
        miles.append((d, 'Deposit due' if 'confirmation' in w else 'Balance due', f'{inr(a)} · {w.lower()}', 'wallet', 'is-late' if late else ''))
    miles.append((rooming_due, 'Rooming list due', 'Names after this need a manager', 'clipboard-list', ''))
    miles.append((cut, 'Release cut-off', f'{cut_time} · unpicked rooms go back to sale', 'timer', ''))
    miles.append((arr, 'Arrival', f'{members_n} member bookings', 'log-in', ''))
    miles.append((dep, 'Departure', 'Check-out 12:00', 'log-out', ''))
    miles.sort(key=lambda m: m[0])
    track, today_done = [], False
    for d, t_, sub, icon, extra in miles:
        if not today_done and d > TODAY:
            track.append(f'<li class="gx-ms gx-ms--today"><span class="gx-ms__d">{ic("flag", 14)}</span><b>Today</b><small>{fmt(TODAY)}</small></li>')
            today_done = True
        state = 'is-done' if d <= TODAY else 'is-todo'
        if extra:
            state = extra
        late_txt = ' · overdue' if extra == 'is-late' else ''
        track.append(f'<li class="gx-ms {state}"><span class="gx-ms__d">{ic(icon, 14)}</span><b>{t_}</b><small>{fmt(d, year=d.year != YEAR)}{late_txt}</small><em>{sub}</em></li>')
    if not today_done:
        track.append(f'<li class="gx-ms gx-ms--today"><span class="gx-ms__d">{ic("flag", 14)}</span><b>Today</b><small>{fmt(TODAY)}</small></li>')

    extras = [x.strip() for x in re.split(r',\s*(?![^()]*\))', K['Extras available']) if x.strip()]
    chips = ''.join(f'<li>{x}</li>' for x in extras)
    org_rows = [f'<li>{ic("phone", 15)}<a href="tel:{contact_phone.replace(" ", "")}">{contact_phone}</a></li>',
                f'<li>{ic("mail", 15)}<a href="mailto:{email}">{email}</a></li>']
    org_sub = company or 'Private organiser'
    group_fields = [('Block and release', 'layers', fields[0:4]), ('When a member cancels', 'user-x', fields[4:6]),
                    ('Payment and contract', 'file-text', fields[6:9])]

    def relabel(f):
        f = f.replace('>A member cancels before cut-off<', '>Before the cut-off<')
        f = f.replace('>A member cancels after cut-off<', '>After the cut-off<')
        return f
    term_cols = ''.join(
        f'<fieldset class="gx-tg"><legend>{ic(icon, 15)}{title}</legend>{"".join(relabel(f) for f in fs)}</fieldset>'
        for title, icon, fs in group_fields)
    overview = f'''<section class="stabs__panel" data-code="RS-14-1" aria-label="Overview">
                      <div class="gx-ov">
                        <section class="gx-card gx-ov__road" data-code="RS-14-road">
                          <header class="gx-h"><h3>{ic('calendar-range', 16)}Road to arrival</h3><span class="gx-hsub">Every date of this group in order – deposits, rooming list, release cut-off and the stay</span></header>
                          <ol class="gx-road">{''.join(track)}</ol>
                        </section>
                        <section class="gx-card gx-org">
                          <header class="gx-h"><h3>{ic('user', 16)}Organiser</h3></header>
                          <div class="gx-org__who"><span class="gx-ava">{initials(contact_name)}</span><span><b>{contact_name}</b><small>{org_sub}</small></span></div>
                          <ul class="gx-org__c">{''.join(org_rows)}</ul>
                        </section>
                        <section class="gx-card gx-prof">
                          <header class="gx-h"><h3>{ic('users', 16)}Group profile</h3></header>
                          <dl class="gx-kv">
                            <div><dt>Segment</dt><dd>{K['Segment']}</dd></div>
                            <div><dt>Children</dt><dd>{K['Children']}</dd></div>
                          </dl>
                          <p class="gx-lbl">Extras the guests may add</p>
                          <ul class="gx-chips">{chips}</ul>
                        </section>
                        <section class="gx-card gx-notes" data-code="RS-14-notes">
                          <header class="gx-h"><h3>{ic('pen-line', 16)}Notes</h3><a class="btn btn--primary btn--sm" href="#flow-done">Save notes</a></header>
                          <label class="sr-only" for="{note_id}">Notes</label>
                          <textarea class="field__input field__input--area" id="{note_id}" placeholder="Contract points, special arrangements, who to call">{note_txt}</textarea>
                        </section>
                        <section class="gx-card gx-terms" data-code="RS-14-terms">
                          <header class="gx-h"><h3>{ic('shield-check', 16)}Contract terms</h3><span class="gx-hsub">What the hotel and the organiser agreed for this block</span></header>
                          <div class="gx-tgs">{term_cols}</div>
                          <p class="gx-insight">{ic('info', 16)}<span>{hold_note}</span></p>
                        </section>
                      </div>
                    </section>'''

    # ── tab 2 · room block ─────────────────────────────────────────────────────────────
    ths = ''.join(f'<th scope="col" class="dt__th--right"><span class="gx-nh"><small>{n.split()[0]}</small>{" ".join(n.split()[1:])}</span></th>' for n in nights)
    trs = []
    for nm, vals, pk in rows:
        code = CODES.get(nm, '')
        cells = []
        for i, n in enumerate(nights):
            b, p = vals[i], pk[i]
            w = round(p * 100 / b) if b else 0
            cells.append(f'<td class="dt__td dt__td--right" data-label="{n}" data-w2><div class="gx-cell">'
                         f'<input class="field__input num" type="number" min="0" value="{b}" aria-label="{code} blocked, {n}">'
                         f'<span class="gx-mini" aria-hidden="true"><i style="width:{w}%"></i></span>'
                         f'<small>{p} picked</small></div></td>')
        tb, tp = sum(vals), sum(pk)
        empty = ' class="is-empty"' if tb == 0 else ''
        trs.append(f'<tr{empty}><td class="dt__td" data-label="Room type" data-w2 data-t><span class="gx-rt"><span class="code-chip">{code}</span>{nm}</span></td>'
                   + ''.join(cells) +
                   f'<td class="dt__td dt__td--right num nw" data-label="Picked up" data-w2><b>{tp}</b> / {tb}</td></tr>')
    foot = ''.join(f'<td class="dt__td dt__td--right num" data-label="{n}" data-w2><b>{per_night_block[i]}</b> rooms<small>{per_night_pick[i]} picked</small></td>' for i, n in enumerate(nights))
    busiest = max(rows, key=lambda r: sum(r[1]))
    room_block = f'''<section class="stabs__panel" data-code="RS-14-2" aria-label="Room block">
                      <section class="gx-card">
                        <header class="gx-h"><h3>{ic('bed', 16)}Room block</h3><span class="gx-hsub">Rooms held each night by room type – type a number to change the block</span>
                          <div class="gx-hacts">
                            <a class="btn" href="#{release_id}" data-opens="RS-14a">{ic('unlock', 15)}Release unused rooms</a>
                            <a class="btn" href="/reservation/rs-15-rooming-list/#{g}" data-leads-to="RS-15">{ic('clipboard-list', 15)}Open rooming list</a>
                            <a class="btn btn--primary" href="#flow-done">{ic('check', 15)}Save block</a>
                          </div>
                        </header>
                        <ul class="gx-stats">
                          <li><small>Still open</small><b>{open_rn}</b><span>room-nights not picked up</span></li>
                          <li><small>Peak night</small><b>{peak}</b><span>rooms · {peak_night}</span></li>
                          <li><small>Room types in the block</small><b>{len(used_types)}</b><span>of {len(rows)} types</span></li>
                          <li><small>Biggest share</small><b>{sum(busiest[1])}</b><span>room-nights · {CODES.get(busiest[0], '')}</span></li>
                        </ul>
                        <div class="s-scroll">
                          <table class="dt__table dt--hug gx-grid" data-code="RS-14-2-grid" data-nosort data-mc>
                            <caption class="sr-only">Room block by night</caption>
                            <thead><tr><th scope="col">Room type</th>{ths}<th scope="col" class="dt__th--right">Picked up</th></tr></thead>
                            <tbody>{''.join(trs)}</tbody>
                            <tfoot><tr><th scope="row" class="dt__td" data-label="Night" data-t>All room types</th>{foot}<td class="dt__td dt__td--right num nw" data-label="Picked up" data-w2><b>{picked}</b> / {total}</td></tr></tfoot>
                          </table>
                        </div>
                        <p class="gx-insight">{ic('timer', 16)}<span>Rooms not picked up by the release cut-off go back to general sale automatically. Release them earlier with <b>Release unused rooms</b>.</span></p>
                      </section>
                    </section>'''

    # ── tab 3 · rates & meals (form kept, new frame) ───────────────────────────────────
    rates_new = f'''<section class="stabs__panel gx-rates" data-code="RS-14-rates" aria-label="Rates &amp; meals">{rates_inner}</section>'''

    # ── tab 4 · members ────────────────────────────────────────────────────────────────
    sc = ''.join(f'<li class="pill {c}">{s} <b>{n}</b></li>' for s, (c, n) in stat_count.items())
    members = f'''<section class="stabs__panel" data-code="RS-14-3" aria-label="Members">
                      <section class="gx-card">
                        <header class="gx-h"><h3>{ic('users', 16)}Member bookings</h3><ul class="gx-sc">{sc}</ul>
                          <div class="gx-hacts">
                            <a class="btn" href="/reservation/rs-15-rooming-list/upload.html?group={g}" target="_blank" rel="noopener" data-leads-to="RS-15u">{ic('upload', 15)}Update rooming</a>
                            <a class="btn btn--primary" href="/reservation/rs-15-rooming-list/#{g}" data-leads-to="RS-15">{ic('user-plus', 15)}Add members from the rooming list</a>
                          </div>
                        </header>
                        {pgw}
                      </section>
                    </section>'''

    # ── tab 5 · billing & deposits ─────────────────────────────────────────────────────
    cpct = round(collected * 100 / est) if est else 0
    sched = sum(a for d, w, a, s, p in deps)
    dep_rows = ''.join(
        f'<li class="{"is-late" if (d < TODAY and s.lower() not in ("paid", "received", "collected")) else ""}">'
        f'<span class="gx-date"><b>{d.day}</b>{list(MON)[d.month - 1]} {d.year}</span>'
        f'<span class="gx-dep__w"><b>{w[0].upper() + w[1:]}</b><small>{"Overdue – the date has passed" if (d < TODAY and s.lower() not in ("paid", "received", "collected")) else "Requested from " + (company or contact_name)}</small></span>'
        f'<b class="num gx-dep__a">{inr(a)}</b>{p}</li>' for d, w, a, s, p in deps)
    billing = f'''<section class="stabs__panel" data-code="RS-14-4" aria-label="Billing &amp; deposits">
                      <div class="gx-bill">
                        <section class="gx-card gx-money">
                          <header class="gx-h"><h3>{ic('wallet', 16)}Money</h3><a class="btn btn--primary btn--sm" href="/reservation/rs-10-payments-and-deposits/" data-leads-to="RS-10">{ic('banknote', 15)}Payments</a></header>
                          <p class="gx-money__l">Estimated room charges</p>
                          <p class="gx-money__v num">{inr(est)}</p>
                          <div class="gx-bar" role="img" aria-label="{cpct} percent collected"><i style="width:{cpct}%"></i></div>
                          <dl class="gx-kv gx-kv--2">
                            <div><dt>Collected</dt><dd class="num">{inr(collected)}</dd></div>
                            <div><dt>Deposits scheduled</dt><dd class="num">{inr(sched)}</dd></div>
                          </dl>
                        </section>
                        <section class="gx-card gx-payer">
                          <header class="gx-h"><h3>{ic('receipt', 16)}Who pays</h3></header>
                          <ul class="gx-pay">
                            <li>{ic('bed', 16)}<span><small>Rooms and tax</small><b>{bkv['Rooms billed to']} · {bkv['Master bill']}</b></span></li>
                            <li>{ic('coins', 16)}<span><small>Incidentals</small><b>{bkv['Incidentals']}</b></span></li>
                            <li>{ic('percent', 16)}<span><small>Advance policy</small><b>{bkv['Advance policy']}</b></span></li>
                          </ul>
                        </section>
                        <section class="gx-card gx-sched">
                          <header class="gx-h"><h3>{ic('calendar', 16)}Deposit schedule</h3><span class="gx-hsub">{len(deps)} payments asked of the group</span></header>
                          <ol class="gx-dep">{dep_rows}</ol>
                        </section>
                      </div>
                    </section>'''

    # ── tab 6 · communication ──────────────────────────────────────────────────────────
    conf_state = ('is-ok', 'Ready to send') if status == 'Definite' else ('is-warn', 'Draft – group is tentative')
    comm = f'''<section class="stabs__panel" data-code="RS-14-5" aria-label="Communication">
                      <div class="gx-comm">
                        <section class="gx-card">
                          <header class="gx-h"><h3>{ic('file-text', 16)}Documents for the organiser</h3><span class="gx-hsub">Sent by email to {email}</span></header>
                          <ul class="gx-docs">
                            <li><span class="gx-docs__i">{ic('send', 18)}</span><span class="gx-docs__t"><b>Group confirmation</b><small>Rate and meal plan for each night, GST and totals – the rates billed to the folios</small></span><span class="gx-state {conf_state[0]}">{conf_state[1]}</span><a class="btn btn--sm" href="#RS-14-conf-{g}" data-opens="RS-14c">{ic('eye', 15)}Preview</a></li>
                            <li><span class="gx-docs__i">{ic('clipboard-list', 18)}</span><span class="gx-docs__t"><b>Rooming list request</b><small>Guest names for every room, due {fmt(rooming_due, year=True)}</small></span><span class="gx-state">{members_n} of {peak} rooms named</span><a class="btn btn--sm" href="/reservation/rs-15-rooming-list/#{g}" data-leads-to="RS-15">{ic('external', 15)}Open</a></li>
                            <li><span class="gx-docs__i">{ic('mail', 18)}</span><span class="gx-docs__t"><b>Member confirmations</b><small>One confirmation and voucher for each member booking</small></span><span class="gx-state">{members_n} bookings</span><a class="btn btn--sm" href="/reservation/rs-11-confirmation-and-voucher/" data-leads-to="RS-11">{ic('external', 15)}Open</a></li>
                          </ul>
                        </section>
                        <section class="gx-card">
                          <header class="gx-h"><h3>{ic('message-circle', 16)}Reach the organiser</h3></header>
                          <div class="gx-org__who"><span class="gx-ava">{initials(contact_name)}</span><span><b>{contact_name}</b><small>{org_sub}</small></span></div>
                          <ul class="gx-reach">
                            <li><a href="mailto:{email}">{ic('mail', 16)}<span><small>Email</small>{email}</span></a></li>
                            <li><a href="tel:{contact_phone.replace(' ', '')}">{ic('phone', 16)}<span><small>Phone and WhatsApp</small>{contact_phone}</span></a></li>
                          </ul>
                          <p class="gx-insight">{ic('info', 16)}<span>Every confirmation goes by email with the booking number and the hotel bank account.</span></p>
                        </section>
                      </div>
                    </section>'''

    # ── tab 7 · history ────────────────────────────────────────────────────────────────
    ev = [(f'Group created', f'{hist[0][1]}', hist[0][2], 'plus')] if hist else []
    ev.insert(0, (f'{members_n} member bookings linked', 'Running count of bookings that use the block', fmt(TODAY, dow=False), 'users'))
    ev.insert(1, ('Contract terms set', f'{block_type} block · cut-off {fmt(cut, dow=False)} {cut_time} · rooming list due {fmt(rooming_due, dow=False)}', hist[0][2] if hist else '', 'shield-check'))
    hl = ''.join(f'<li><span class="gx-tl__d">{ic(i, 14)}</span><span class="gx-tl__t"><b>{a}</b><small>{b}</small></span><time>{c}</time></li>' for a, b, c, i in ev)
    history = f'''<section class="stabs__panel" data-code="RS-14-6" aria-label="History">
                      <section class="gx-card">
                        <header class="gx-h"><h3>{ic('history', 16)}History</h3><span class="gx-hsub">Changes to this group, newest first</span></header>
                        <ol class="gx-tl">{hl}</ol>
                      </section>
                    </section>'''

    # ── tabs ───────────────────────────────────────────────────────────────────────────
    tabs = [('1', 'Overview', 'layout-dashboard', ''), ('2', 'Room block', 'bed', str(total)),
            ('r', 'Rates &amp; meals', 'utensils', ''), ('3', 'Members', 'users', str(members_n)),
            ('4', 'Billing &amp; deposits', 'wallet', str(len(deps))), ('5', 'Communication', 'send', ''),
            ('6', 'History', 'history', str(len(ev)))]
    radios = ''.join(f'<input type="radio" name="t{gid}" id="t{gid}-{k}"{" checked" if k == "1" else ""} aria-label="{l}">' for k, l, i, n in tabs)
    labels = ''.join(f'<label for="t{gid}-{k}">{ic(i, 16)}<span>{l}</span>{f"<i class=stabs__n>{n}</i>" if n else ""}</label>' for k, l, i, n in tabs)
    labels = labels.replace('<i class=stabs__n>', '<i class="stabs__n">')
    stabs = f'''<div class="stabs gx-tabs">
                  {radios}
                  <div class="stabs__list" role="tablist">{labels}</div>
                  <div class="stabs__panels">
                    {overview}
                    {room_block}
                    {rates_new}
                    {members}
                    {billing}
                    {comm}
                    {history}
                  </div>
                </div>'''

    # ── pop-up RS-14c · group confirmation as a letter ─────────────────────────────────
    cb = conf.index('<div class="modal__body">')
    ce = elem_end(conf, cb)
    body = conf[cb:ce]
    tb_s = body.index('<h3 class="s-card-title">')
    rate_title = txt(body[tb_s:body.index('</h3>', tb_s)])
    tbl_s = body.index('<div class="s-scroll">')
    table = body[tbl_s:elem_end(body, tbl_s)]
    note = txt(re.search(r'<p class="field__hint rs14-cnote">(.*?)</p>', body, re.S).group(1))
    letter = f'''<div class="modal__body">
                    <article class="gx-letter">
                      <header class="gx-letter__h">
                        <span class="gx-letter__mark">{ic('leaf', 20)}</span>
                        <span class="gx-letter__brand"><b>The Aviv Kochi</b><small>Bristow Road, Willingdon Island, Kochi 682 003, Kerala · GSTIN 32AACCE1226H1Z9</small></span>
                        <span class="gx-letter__no"><small>Group confirmation</small><b>{g}</b></span>
                      </header>
                      <dl class="gx-letter__meta">
                        <div><dt>Group</dt><dd>{name}</dd></div>
                        <div><dt>Organiser</dt><dd>{contact_name}{' · ' + company if company else ''}</dd></div>
                        <div><dt>Stay</dt><dd>{fmt(arr)} – {fmt(dep, year=True)} · {n_nights} night{'s' if n_nights != 1 else ''}</dd></div>
                        <div><dt>Release cut-off</dt><dd>{fmt(cut, year=True)} · {cut_time} IST</dd></div>
                      </dl>
                      <h3 class="gx-letter__t">{rate_title}</h3>
                      {table}
                      <p class="gx-letter__note">{ic('info', 15)}<span>{note}</span></p>
                    </article>
                  </div>'''
    conf_new = conf[:cb] + letter + conf[ce:]
    conf_new = conf_new.replace('class="modal modal--lg"', 'class="modal modal--lg gx-modal"', 1)

    # ── pop-up RS-14a · release unused rooms ───────────────────────────────────────────
    rb = rel.index('<div class="modal__body">')
    re_end = elem_end(rel, rb)
    rbody = rel[rb:re_end]
    reason_id = re.search(r'<textarea[^>]*id="(f\d+)"', rbody).group(1)
    rrows = re.findall(r'data-t>([^<]+)</td>\s*<td[^>]*>(\d+)</td>\s*<td[^>]*>\s*<input[^>]*aria-label="([^"]+)"', rbody)
    unpicked_total = sum(int(u) for n, u, a in rrows)
    rl_items = ''.join(
        f'<li><span class="gx-rt"><span class="code-chip">{CODES.get(n, "")}</span>{n}</span>'
        f'<span class="gx-rel__u"><b class="num">{u}</b><small>not picked up</small></span>'
        f'<label class="gx-rel__in"><span>Release</span><input class="field__input num" type="number" min="0" max="{u}" value="0" aria-label="{a}"></label></li>'
        for n, u, a in rrows)
    rbody_new = f'''<div class="modal__body">
                    <div class="gx-rel__sum">
                      <span>{ic('unlock', 18)}</span>
                      <p><b>{unpicked_total} rooms</b> of the block are not picked up on the busiest night. Rooms you release go back to general sale now; the rest are released automatically at the cut-off, {fmt(cut)} {cut_time}.</p>
                    </div>
                    <ul class="gx-rel">{rl_items}</ul>
                    <div class="field">
                      <label class="field__label" for="{reason_id}">Reason <span class="field__req">*</span></label>
                      <textarea class="field__input field__input--area" id="{reason_id}" placeholder="For example: the organiser confirmed 10 fewer rooms"></textarea>
                    </div>
                  </div>'''
    rel_new = rel[:rb] + rbody_new + rel[re_end:]
    rel_new = rel_new.replace('class="modal"', 'class="modal gx-modal"', 1)

    return (f'<div class="variant v-{g}">\n              <div class="gx" data-code="RS-14-detail">\n              {top}\n              {hero_new}\n              {stabs}\n              </div>\n              '
            f'{conf_new}\n              {rel_new}\n            </div>')


def main():
    t = open(PAGE, encoding='utf-8').read()
    if 'class="gx"' in t:
        sys.exit('already rebuilt – nothing done')
    groups = re.findall(r'<div class="variant v-(GRP-\d+)">', t)
    for g in groups:
        s = t.index(f'<div class="variant v-{g}">')
        e = elem_end(t, s)
        v = t[s:e]
        new = build(v, g, groups)
        # sanity: nothing of the old variant other than the known parts may be lost
        rest = v
        for needle, tag in (('<div class="bk-bar">', 'div'), ('data-code="RS-14-hero"', 'section'),
                            ('<div style="margin-top:12px">', 'div'), (f'id="RS-14-conf-{g}"', 'div'),
                            (f'class="modal" id="RS-14a-{g}"', 'div')):
            i = rest.index(needle)
            a = rest.rfind('<' + tag, 0, i + 1) if not needle.startswith('<') else i
            rest = rest[:a] + rest[elem_end(rest, a):]
        left = txt(rest[rest.index('>') + 1:-6])
        assert left == '', (g, left[:200])
        t = t[:s] + new + t[e:]
        print(g, 'rebuilt', len(v), '->', len(new))
    if 'group-detail.css' not in t:
        t = t.replace('<link rel="stylesheet" href="/css/aviv/refresh.css">',
                      '<link rel="stylesheet" href="/css/aviv/refresh.css">\n    <link rel="stylesheet" href="group-detail.css">', 1)
    open(PAGE, 'w', encoding='utf-8', newline='\n').write(t)


main()
