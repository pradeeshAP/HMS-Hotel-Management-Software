"""Item 80 – Assets (Finance): licence option and expiry date, shown to the GM with an alert 30 days before expiry.
AC-09 Fixed Asset Register: licence / permit, licence no. and expiry in the Add asset form; card "Licences and expiry
dates" (all licensed assets, days left, status) with a banner of what the GM was alerted about.
ACS-05 Asset classes: setting "Licence expiry alert" (days before, who is told, repeat).
DA-05 Alerts (GM): the two licence alerts of the 30-day rule.
Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

SVG = '<svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#%s"/></svg>'
LIC = [  # fa, asset, licence, no., authority, expiry, days, status
    ('FA-1260', 'Toyota Innova Crysta – airport car', 'Vehicle insurance', 'POL-MV-2025-883120', 'New India Assurance', '05 Nov 2026', 14, 'gm'),
    ('FA-1260', 'Toyota Innova Crysta – airport car', 'Pollution under control (PUC)', 'PUC-KL07-44120', 'Motor Vehicles Department', '12 Nov 2026', 21, 'gm'),
    ('FA-1251', 'Front desk and outlet terminals (14)', 'Antivirus licence – 14 seats', 'AV-ENT-20431', 'Quick Heal (vendor)', '10 Oct 2026', -12, 'exp'),
    ('FA-1140', 'Lifts 1 – 3', 'Lift licence (per lift)', 'LL/EKM/2025/114 – 116', 'Electrical Inspectorate, Kerala', '30 Nov 2026', 39, 'ok'),
    ('FA-1104', 'DG set 2 – 320 kVA', 'DG sanction (CEIG)', 'CEIG/DG/2019/0871', 'Electrical Inspectorate, Kerala', '15 Jan 2027', 85, 'ok'),
    ('FA-1101', 'Transformer 1000 kVA', 'HT installation licence', 'EI/HT/EKM/2019/331', 'Electrical Inspectorate, Kerala', '15 Jan 2027', 85, 'ok'),
    ('FA-1260', 'Toyota Innova Crysta – airport car', 'Contract carriage permit', 'KL07/CC/2022/5521', 'Regional Transport Office, Ernakulam', '31 Mar 2027', 160, 'ok'),
    ('FA-1250', 'PMS and POS servers', 'Server OS and support licence', 'MS-SRV-2024-7781', 'Microsoft (reseller)', '31 Mar 2027', 160, 'ok'),
]


def status(st, days):
    if st == 'exp':
        return '<span class="pill pill--cancelled">' + SVG % 'alert' + 'Expired %d days ago</span><span class="fd-sub">GM alerted</span>' % -days
    if st == 'gm':
        return '<span class="pill pill--dirty">' + SVG % 'bell' + 'Expires in %d days</span><span class="fd-sub">GM alerted (30-day rule)</span>' % days
    return '<span class="pill pill--ready">' + SVG % 'check' + 'Valid · %d days</span>' % days


P = 'general-ledger/ac-09-fixed-asset-register/index.html'
s = rd(P)
if 'name="licence_expiry"' not in s:
    am = re.search(r'<input class="field__input" id="fa-mt" name="mt_asset"[^>]*>\s*</div>', s)
    assert am
    anchor = am.group(0)
    s = s.replace(anchor, anchor + '''
                <div class="field">
                  <label class="field__label" for="fa-lic">Licence / permit</label>
                  <input class="field__input" id="fa-lic" name="licence" type="text" maxlength="60" placeholder="e.g. Lift licence, insurance, software licence">
                </div>
                <div class="field" data-fw="m">
                  <label class="field__label" for="fa-licno">Licence no.</label>
                  <input class="field__input" id="fa-licno" name="licence_no" type="text" maxlength="30">
                </div>
                <div class="field" data-fw="s">
                  <label class="field__label" for="fa-lice">Licence expiry</label>
                  <input class="field__input" id="fa-lice" name="licence_expiry" type="date">
                  <span class="field__hint">The GM is alerted 30 days before (ACS-05)</span>
                </div>''', 1)
    rows = ''.join('<tr><td class="dt__td nw" data-label="Asset" data-t><strong>%s</strong><span class="fd-sub">%s</span></td><td class="dt__td" data-label="Licence / permit">%s<span class="fd-sub">%s</span></td>'
                   '<td class="dt__td" data-label="Issued by">%s</td><td class="dt__td nw" data-label="Expiry">%s</td><td class="dt__td nw" data-label="Status" data-s>%s</td></tr>'
                   % (r[0], r[1], r[2], r[3], r[4], r[5], status(r[7], r[6])) for r in LIC)
    card = ('<section class="fd-sec cc-sec" id="ac09-lic" data-code="AC-09-licences"><h2 class="fd-sec__t">Licences and expiry dates</h2>'
            '<p class="fd-sec__d">Licences, permits, insurance and software licences of the assets. The GM and the Financial Controller are alerted 30 days before an expiry and again every week until it is renewed (ACS-05, alert FA-X03 in Alerts DA-05).</p>'
            '<div class="fd-banner fd-banner--bad">' + SVG % 'bell' + '<div class="fd-banner__t"><strong>3 licences need attention – the GM was alerted.</strong> Airport car insurance ends 05 Nov and its PUC 12 Nov; the antivirus licence of the terminals expired on 10 Oct. <a class="fd-link" href="/dashboards-and-approvals/da-05-alerts/" data-leads-to="DA-05">Open the alerts</a></div></div>'
            '<div class="pgw"><div class="s-scroll"><table class="dt__table" data-code="AC-09-lic" data-mc><caption class="sr-only">Licences and expiry dates</caption><thead><tr><th scope="col">Asset</th><th scope="col">Licence / permit</th><th scope="col">Issued by</th><th scope="col">Expiry</th><th scope="col">Status</th></tr></thead><tbody>'
            + rows + '</tbody></table></div></div></section>\n          ')
    k = s.find('<nav class="hv st-views" aria-label="Asset classes">')
    s = s[:k] + card + s[k:]
    wr(P, s); print('AC-09 licences')

# ---------------------------------------------------------------- ACS-05 setting
P = 'general-ledger-setup/acs-05-asset-classes-and-export-mapping/index.html'
s = rd(P)
if 'name="lic_days"' not in s:
    m = re.search(r'<section class="fd-sec[^"]*"[^>]*>\s*<h2 class="fd-sec__t">B · ', s)
    k = m.start() if m else s.find('</form>', s.find('Fixed asset classes'))
    sec = ('<section class="fd-sec cc-sec" id="acs05-lic"><h2 class="fd-sec__t">Licence expiry alert</h2>'
           '<p class="fd-sec__d">Assets with a licence, permit, insurance or software licence (entered on the Fixed Asset Register, AC-09) raise an alert before the expiry date.</p>'
           '<div class="s-grid2">'
           '<div class="field" data-fw="s"><label class="field__label" for="acs-ld">Days before expiry <span class="field__req">*</span></label><input class="field__input num" id="acs-ld" name="lic_days" type="number" min="7" max="120" value="30" required></div>'
           '<fieldset class="field fd-fieldset"><legend class="field__label">Alert goes to</legend><div class="row fd-multi">'
           '<label class="check"><input class="check__input" type="checkbox" name="lic_to" value="GM" checked><span class="check__box"></span>General Manager</label>'
           '<label class="check"><input class="check__input" type="checkbox" name="lic_to" value="FC" checked><span class="check__box"></span>Financial Controller</label>'
           '<label class="check"><input class="check__input" type="checkbox" name="lic_to" value="CE"><span class="check__box"></span>Chief Engineer</label></div></fieldset>'
           '<div class="field" data-fw="m"><label class="field__label" for="acs-lr">Repeat until renewed</label><div class="field__wrap"><select class="field__input field__input--select" id="acs-lr" name="lic_repeat"><option>Every week</option><option>Every 3 days</option><option>Every day</option><option>Only once</option></select>' + SVG % 'chevron-down' + '</div></div>'
           '</div></section>\n          ')
    s = s[:k] + sec + s[k:]
    wr(P, s); print('ACS-05 licence alert setting', bool(m))

# ---------------------------------------------------------------- DA-05 alerts
D = 'dashboards-and-approvals/da-05-alerts/'
P = D + 'index.html'
s = rd(P)
if 'AL-2026-0242' not in s:
    a = s.find('<tr class="gl-row al-new" id="a-0241">'); b = s.find('</tr>', a) + 5
    row = s[a:b]
    new = ''
    for n, when, txt, sev in [('0243', '22-10 07:00', 'Licence expiry: airport car insurance (FA-1260) ends 05 Nov 2026 – 14 days. Renew before the car goes out.', 'High'),
                              ('0242', '22-10 07:00', 'Licence expired: antivirus licence of the terminals (FA-1251) ended 10 Oct 2026. PUC of the airport car ends 12 Nov.', 'High')]:
        r = row.replace('0241', n)
        r = r.replace('22-10 09:36', when).replace('>Cashier<', '>Finance – assets<')
        r = re.sub(r'<td class="dt__td" data-label="Alert">[^<]*</td>', '<td class="dt__td" data-label="Alert">%s <a class="fd-link" href="/general-ledger/ac-09-fixed-asset-register/#ac09-lic" data-leads-to="AC-09">Licences</a></td>' % txt, r)
        r = re.sub(r'cc--bad"><svg[^>]*><use href="/assets/icons/sprite.svg#alert"/></svg>Critical', lambda m: 'cc--warn">' + SVG % 'bell' + sev, r, count=1)
        new += r
    s = s[:a] + new + s[a:]
    # toasts / markers that carry the id
    for tid in ('t-ok-0241', 't-as-0241'):
        ta = s.find('<div class="fd-toast" id="%s"' % tid)
        if ta > 0:
            tb = s.find('</div></div>', ta)
            tb = s.find('</a></div>', ta) + len('</a></div>')
            blk = s[ta:tb]
            s = s[:tb] + blk.replace('0241', '0242') + blk.replace('0241', '0243') + s[tb:]
    for mk in re.findall(r'<i class="pm[^"]*" id="[^"]*0241"></i>', s):
        s = s.replace(mk, mk + mk.replace('0241', '0242') + mk.replace('0241', '0243'), 1)
    s = s.replace('<span>All</span><b class="num">12</b>', '<span>All</span><b class="num">14</b>', 1)
    s = s.replace('<span>New</span><b class="num">4</b>', '<span>New</span><b class="num">6</b>', 1)
    wr(P, s)
    css = D + 'da-05-alerts.css'
    c = rd(css)
    lines = [l for l in c.split('\n') if '0241' in l]
    c += '\n/* item 80: licence alerts */\n' + '\n'.join(l.replace('0241', n) for n in ('0242', '0243') for l in lines) + '\n'
    wr(css, c)
    print('DA-05 alerts', len(lines), 'css lines')
