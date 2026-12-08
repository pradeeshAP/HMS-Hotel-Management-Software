# RS-18 Guest List: collect the fields of every list row from the list page and from each guest's own page.
import re, os, json, html
D = os.path.join(os.path.dirname(__file__), '..', '..', '..', 'reservation', 'rs-18-guest-profile')
D = os.path.normpath(D)
rd = lambda p: open(os.path.join(D, p), encoding='utf8').read()
txt = lambda s: html.unescape(re.sub(r'\s+', ' ', re.sub(r'<svg.*?</svg>', '', re.sub(r'<[^>]+>', ' ', s), flags=re.S))).strip()

def rows():
    s = rd('index.html')
    a = s.index('<div class="gp-list"')
    b = s.index('<p class="s-pager">')
    block = s[a:b]
    out = []
    for m in re.finditer(r'<a class="gp-row" href="([^"]+)" style="--av-h:(\d+)"[^>]*>(.*?)</a>', block, flags=re.S):
        href, hue, body = m.groups()
        sp = re.findall(r'<span class="([^"]*)"[^>]*>(.*?)</span>(?=\s*<span|\s*$)', body, flags=re.S)
        r = {'href': href, 'hue': int(hue)}
        r['ini'] = txt(re.search(r'gp-av[^>]*>(.*?)</span>', body, re.S).group(1))
        r['name'] = txt(re.search(r'<b>(.*?)</b>', body, re.S).group(1))
        r['code'] = txt(re.search(r'<small>(.*?)</small>', body, re.S).group(1))
        tags = re.search(r'gp-row__tags">(.*?)</span>\s*<span class="gp-row__c">', body, re.S).group(1)
        r['black'] = 'Blacklisted' in tags
        t = re.search(r'Aviv Club ([A-Za-z]+)', tags)
        r['tier'] = t.group(1) if t else ''
        c = re.findall(r'<span class="gp-row__(?:c|n|c gp-row__mail)">(.*?)</span>', body, re.S)
        r['mobile'], r['email'], r['stays'], r['nights'], r['last'] = [txt(x) for x in c[:5]]
        out.append(r)
    return out

def profile(href):
    s = rd(href)
    g = {}
    def f(p, flags=re.S):
        m = re.search(p, s, flags); return txt(m.group(1)) if m else ''
    g['since'] = f(r'Guest since ([^<]+)<')
    g['revenue'] = f(r'gx-kpi__l">Revenue</span><b class="num">([^<]+)<')
    g['upcoming'] = f(r'gx-kpi__l">Upcoming</span><b>([^<]+)<')
    g['member'] = f(r'gx-mem__tier">([^<]+)<')
    g['memno'] = f(r'Membership number</span><b>([^<]+)<')
    g['address'] = f(r'<span>Address</span></dt><dd>([^<]+)<')
    g['gender'] = f(r'<dt>Gender</dt><dd>([^<]+)<')
    g['nat'] = f(r'<dt>Nationality</dt><dd>([^<]+)<')
    g['country'] = f(r'<dt>Country</dt><dd>([^<]+)<')
    g['title'] = f(r'<h2 class="gx-name">([^<]+)<')
    m = re.search(r'data-code="RS-18-next">(.*?)</section>', s, re.S)
    g['next_pill'] = ''
    if m:
        sec = m.group(1)
        pm = re.search(r'<span class="pill pill--([a-z-]+)">(.*?)</span>', sec, re.S)
        d = re.search(r'gx-next__dates">([^<]+)<', sec); r_ = re.search(r'gx-next__room">.*?</svg>([^<]+)<', sec, re.S)
        if pm and d:
            g['next_cls'] = pm.group(1); g['next_pill_html'] = pm.group(2)
            g['next_status'] = txt(pm.group(2)); g['next_dates'] = txt(d.group(1)); g['next_room'] = txt(r_.group(1)) if r_ else ''
    # stay history first row
    t = re.search(r'RS-18-4-list.*?<tbody>(.*?)</tbody>', s, re.S)
    g['hist'] = []
    if t:
        for tr in re.findall(r'<tr>(.*?)</tr>', t.group(1), re.S):
            tds = [txt(x) for x in re.findall(r'<td[^>]*>(.*?)</td>', tr, re.S)]
            g['hist'].append(tds)
    return g

if __name__ == '__main__':
    R = rows()
    for r in R:
        r.update(profile(r['href']))
    json.dump(R, open(os.path.join(os.environ.get('OUT', '.'), 'rs18.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(len(R))
