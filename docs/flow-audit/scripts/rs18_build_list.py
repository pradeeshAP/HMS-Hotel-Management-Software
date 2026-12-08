# RS-18 Guest List redesign (2026-12-01): rebuilds the list block of reservation/rs-18-guest-profile/index.html
# with more columns (contact, location, club, stays, revenue, last stay, next stay) and a stat / filter ribbon.
# Usage: python docs/flow-audit/scripts/rs18_build_list.py   (reads the current rows; safe to run again only on the ORIGINAL list markup)
import re, os, sys, html
sys.path.insert(0, os.path.dirname(__file__))
import rs18_extract as X

esc = html.escape
def ic(n, w=14):
    return f'<svg class="icon" width="{w}" height="{w}" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#{n}"/></svg>'

def place(g):
    parts = [x.strip() for x in g['address'].split(',')]
    if g['country'] and g['country'] != 'India':
        return (parts[-1] if parts else g['country']), g['country']
    if len(parts) >= 4:
        return parts[-3], parts[-2]
    return (parts[-1] if parts else '–'), g['country'] or ''

def row(r):
    since = ' '.join(r['since'].split()[-2:])
    city, region = place(r)
    st = int(r['stays']); nt = int(r['nights'])
    club = r['tier'] != ''
    house = r.get('next_cls') == 'occupied' or (r['hist'] and r['hist'][0][-1] == 'In house')
    up = int(r['upcoming']) > 0
    fl = ''.join(f' data-{k}' for k, v in (('club', club), ('house', house), ('up', up), ('bl', r['black'])) if v)
    badge = f'<span class="pill pill--cancelled gp-bl">{ic("alert", 12)}Blacklisted</span>' if r['black'] else ''
    if club:
        clubc = f'<span class="pill pill--vip">{ic("star")}{r["tier"]}</span><small>{esc(r["memno"])}</small>'
    else:
        clubc = '<span class="gp-dim">Not a member</span><small>&nbsp;</small>'
    if st:
        stays = f'<b>{st} {"stay" if st == 1 else "stays"}</b><small>{nt} {"night" if nt == 1 else "nights"}</small>'
    else:
        stays = '<span class="gp-dim">New guest</span><small>No stays yet</small>'
    rev = r['revenue']
    revc = f'<b class="num">{esc(rev)}</b><small>Lifetime</small>' if rev not in ('₹0', '₹0.00', '') else '<span class="gp-dim">–</span><small>Lifetime</small>'
    if r['last'] and r['last'] != '–':
        src = r['hist'][0][-2] if r['hist'] else ''
        last = f'<b>{esc(r["last"])}</b><small>{("via " + esc(src)) if src else "&nbsp;"}</small>'
    else:
        last = '<span class="gp-dim">–</span><small>No stay yet</small>'
    if r.get('next_dates'):
        room = re.search(r'· (\d+)$', r.get('next_room', ''))
        pill = f'<span class="pill pill--{r["next_cls"]}">{r["next_pill_html"].strip()}</span>'
        if r['next_cls'] == 'occupied' and room:
            pill = pill.replace('In house', f'In house · {room.group(1)}')
        nxt = f'<b>{esc(r["next_dates"])}</b>{pill}'
    else:
        nxt = '<span class="gp-dim">None booked</span><small>&nbsp;</small>'
    clubcls = '' if club else ' gp-c--none'
    return f'''                  <a class="gp-row" data-r{fl} href="{r['href']}" style="--av-h:{r['hue']}" aria-label="Open {esc(r['name'])}">
                    <span class="gp-c gp-c--guest"><span class="gp-av gp-av--sm" aria-hidden="true">{esc(r['ini'])}</span><span class="gp-row__name"><b>{esc(r['name'])}{badge}</b><small>{r['code']}<span class="gp-loc"> · {esc(city)}</span></small></span></span>
                    <span class="gp-c gp-c--contact" data-l="Contact"><span class="gp-line">{ic("phone", 13)}{esc(r['mobile'])}</span><span class="gp-line gp-line--mail">{ic("mail", 13)}<span title="{esc(r['email'])}">{esc(r['email'])}</span></span></span>
                    <span class="gp-c gp-c--loc" data-l="Location"><b>{esc(city)}</b><small>{esc(region)}</small></span>
                    <span class="gp-c gp-c--club{clubcls}" data-l="Aviv Club">{clubc}</span>
                    <span class="gp-c gp-c--stays" data-l="Stays">{stays}</span>
                    <span class="gp-c gp-c--rev" data-l="Revenue">{revc}</span>
                    <span class="gp-c gp-c--last" data-l="Last stay">{last}</span>
                    <span class="gp-c gp-c--next" data-l="Next stay">{nxt}</span>
                    <span class="gp-row__go" aria-hidden="true">{ic("chevron-right", 16)}</span>
                  </a>
'''

def main():
    R = X.rows()
    for r in R:
        r.update(X.profile(r['href']))
    n_all = len(R)
    n_club = sum(1 for r in R if r['tier'])
    n_house = sum(1 for r in R if r.get('next_cls') == 'occupied' or (r['hist'] and r['hist'][0][-1] == 'In house'))
    n_up = sum(1 for r in R if int(r['upcoming']) > 0)
    n_bl = sum(1 for r in R if r['black'])
    tiles = [('all', 'users', 'All guests', n_all), ('club', 'star', 'Aviv Club', n_club), ('house', 'key', 'In house', n_house),
             ('up', 'calendar', 'Upcoming stays', n_up), ('bl', 'alert', 'Blacklisted', n_bl)]
    radios = ''.join(f'<input class="sr-only" type="radio" name="gpseg" id="gps-{k}" aria-label="{l}"{" checked" if k == "all" else ""}>' for k, _, l, _ in tiles)
    labels = ''.join(f'<label class="gp-seg__t gp-seg__t--{k}" for="gps-{k}"><span class="gp-seg__ic">{ic(i, 18)}</span><span class="gp-seg__l">{l}</span><b>{n}</b></label>' for k, i, l, n in tiles)
    head = ('<div class="gp-row gp-row--head" aria-hidden="true"><span class="gp-c gp-c--guest">Guest</span><span class="gp-c gp-c--contact">Contact</span>'
            '<span class="gp-c gp-c--loc">Location</span><span class="gp-c gp-c--club">Aviv Club</span><span class="gp-c gp-c--stays">Stays</span>'
            '<span class="gp-c gp-c--rev">Revenue</span><span class="gp-c gp-c--last">Last stay</span><span class="gp-c gp-c--next">Next stay</span><span class="gp-row__go"></span></div>')
    new = (f'<div data-code="RS-18-L" class="gp-wrap">\n                {radios}\n                <div class="gp-seg" role="group" aria-label="Show guests">{labels}</div>\n'
           f'                <div class="gp-list" data-code="RS-18-L-list" role="list">\n                  {head}\n' + ''.join(row(r) for r in R) +
           '                </div>\n              </div>\n')
    pth = os.path.join(X.D, 'index.html')
    s = open(pth, encoding='utf8').read()
    a = s.index('<div data-code="RS-18-L">'); b = s.index('<p class="s-pager">')
    s = s[:a] + new + '              ' + s[b:]
    open(pth, 'w', encoding='utf8').write(s)
    print('rows', n_all, 'club', n_club, 'house', n_house, 'up', n_up, 'bl', n_bl)

if __name__ == '__main__':
    main()
