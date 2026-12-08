"""RV-09 Rate Parity (client notes 62-68 + user request: toggle a fixed rate across all booking platforms).
* Fixed rate on every booking platform – switch, source, channels receiving it.
* Parity data source: the hotel's Google listing (recommended) or others – user selects.
* Investigate opens a pop-up with the likely cause (incl. the OTA undercut chain example) and the action; Mark resolved stays.
* An "undercut chain" panel shows how MakeMyTrip, Booking.com and Agoda follow each other down."""
import re
from cr import *

f = 'revenue-management/rv-09-rate-parity/index.html'
s = rd(f)
CH = ['Aviv website', 'Aviv app', 'Booking.com', 'Agoda', 'Expedia', 'MakeMyTrip', 'Goibibo', 'EaseMyTrip', 'Trip.com', 'Google Hotels (free booking links)']

FIXED = ('<section class="fd-sec cc-sec rv-fixed" id="rv09-fixed" data-code="RV-09-fixed"><h2 class="fd-sec__t">Fixed rate on every booking platform</h2>'
         '<p class="fd-sec__d">When this is on, one rate – the single-occupancy base rate of the rate grid – is sent to every booking platform and tier. Example: ₹10,000 set for a day shows ₹10,000 on the website, the app and every OTA. Discounts, if any, are made by hand in the OTA\'s own extranet.</p>'
         '<div class="rv-fixed__g"><div class="s-grid2">'
         + sw('rv09-fixed-on', 'Keep a fixed rate across all booking platforms', True)
         + sel('rv09-fixed-src', 'Rate sent', ['Rate grid base rate (single, room only) – RV-06', 'Rate grid BAR of each room type and meal plan'], 'Rate grid base rate (single, room only) – RV-06', fw='l')
         + sel('rv09-fixed-tol', 'Allowed difference before a breach', ['₹0 – exactly the same', '₹100', '1 %'], '₹100', 'RVS-07 parity tolerance', fw='m')
         + sw('rv09-fixed-block', 'Block channel-level rate rules (one rate to all channels)', True)
         + '</div>'
         + '<ul class="rv-fixed__ch">' + ''.join(f'<li><span class="pill pill--ready">{ic("check", 14)}Fixed</span> {c}</li>' for c in CH) + '</ul></div>'
         + '<div class="rv-fixed__f"><span class="fd-muted">Last pushed to the channel manager 22-10-2026 10:12 · 10 platforms in step</span>'
         + btn('Push the fixed rate now', '#flow-done', icon='send') + btn('Save', '#flow-done', True, 'check') + '</div></section>')

SOURCE = ('<section class="fd-sec cc-sec" id="rv09-src" data-code="RV-09-src"><h2 class="fd-sec__t">Where parity is checked</h2><div class="s-grid2">'
          + radios('Parity data source', 'rv09-src', ['Our Google hotel listing (Google Hotels price module) – recommended', 'Rate shopper provider (RVS-02)', 'Channel manager rates', 'Manual check'],
                   'Our Google hotel listing (Google Hotels price module) – recommended', 'Google shows the price of every OTA side by side for the same date and room, so it is the most reliable place to compare.')
          + inp('rv09-gurl', 'Google listing', 'https://www.google.com/travel/hotels/entity/aviv-kochi', 'url', wide=True)
          + sel('rv09-freq', 'Check', ['Every 4 hours', 'Twice a day (07:00, 15:00)', 'Daily at 07:00'], 'Twice a day (07:00, 15:00)', fw='m')
          + '</div></section>')

CHAIN = ('<section class="fd-sec cc-sec" id="rv09-chain" data-code="RV-09-chain"><h2 class="fd-sec__t">Undercut chain – Sat 24 Oct, Garden Deluxe</h2>'
         '<p class="fd-sec__d">OTAs follow each other down: one OTA funds a discount, the next matches it, and the first drops again. The chain shows who moved first so the right OTA is called.</p>'
         '<ol class="rv-chain">'
         '<li><b>Agoda</b> ₹8,000 · 09:10 <span class="fd-muted">– Agoda-funded promotion (“Insider deal”)</span></li>'
         '<li><b>MakeMyTrip</b> ₹8,000 · 11:40 <span class="fd-muted">– matched Agoda</span></li>'
         '<li><b>Booking.com</b> ₹8,000 · 13:05 <span class="fd-muted">– matched MakeMyTrip (Genius)</span></li>'
         '<li><b>Agoda</b> ₹7,800 · 15:20 <span class="fd-muted">– dropped again</span></li>'
         '<li><b>Our rate</b> ₹8,359 on the website and app</li></ol>'
         '<p class="field__hint">Start with the OTA that moved first (Agoda). <a class="fd-link" href="#rv09-inv-ago-2026-10-28">Investigate →</a></p></section>')

CAUSES = ['OTA promotion funded by the OTA (e.g. Agoda Insider, Booking.com Genius)', 'OTA matched another OTA (undercut chain)', 'Member / mobile-only price shown',
          'Wrong room or rate mapping (RSS-16)', 'Wholesale / B2B rate leaked to a retail site', 'Currency or tax shown differently', 'Our rate not yet pushed']


def inv_modal(key, date, ch, brand, chan, diff):
    body = ('<dl class="s-kv"><dt>Stay date</dt><dd>' + date + '</dd><dt>Channel</dt><dd>' + ch + '</dd><dt>Brand site</dt><dd>' + brand + '</dd><dt>On the channel</dt><dd>' + chan + ' (' + diff + ')</dd>'
            '<dt>Checked on</dt><dd>Our Google hotel listing, 22-10-2026 10:05</dd></dl>'
            '<div class="s-grid2">'
            + sel(f'{key}-cause', 'Likely cause', CAUSES, CAUSES[1] if ch in ('MakeMyTrip', 'Booking.com') else CAUSES[0], 'Worked out from the order in which the channels changed', req=True)
            + sel(f'{key}-act', 'Action', ['Ask the OTA to stop the promotion', 'Fix the room / rate mapping (RSS-16)', 'Push our rate again', 'Accept – member price', 'No action'], 'Ask the OTA to stop the promotion', fw='m')
            + inp(f'{key}-who', 'OTA contact / ticket no.', '', ph='e.g. market manager, ticket 4471')
            + area(f'{key}-note', 'Investigation note', '', 2)
            + '</div>')
    foot = btn('Close', '#main') + btn('Save investigation', '#t-inv-' + key, icon='check') + btn('Mark resolved', '#pr-ok-' + key, True, 'check-circle')
    return modal('rv09-inv-' + key, 'Investigate parity breach · ' + ch + ' · ' + date, 'Why the channel is cheaper and what to do.', body, foot, '', 'RV-09i')


if 'RV-09-fixed' not in s:
    i = s.find('<section class="fd-sec cc-sec" data-code="RV-09-breaches">')
    s = s[:i] + FIXED + SOURCE + s[i:]
    j = s.find('</section>', s.find('data-code="RV-09-breaches"')) + len('</section>')
    s = s[:j] + CHAIN + s[j:]
    # investigate pop-ups from the breach rows
    mods = ''
    for m in re.finditer(r'<tr class="gl-row"><td[^>]*><b>([^<]+)</b></td><td[^>]*>([^<]+)</td><td[^>]*>[^<]*</td><td[^>]*>([^<]+)</td><td[^>]*>([^<]+)</td><td[^>]*><b[^>]*>([^<]+)</b></td>.*?href="#pr-inv-([a-z]+-\d{4}-\d\d-\d\d)"', s):
        date, ch, brand, chan, diff, key = m.groups()
        mods += inv_modal(key, date, ch, brand, chan, diff)
    n = len(re.findall(r'href="#pr-inv-', s))
    s = re.sub(r'href="#pr-inv-([a-z]+-\d{4}-\d\d-\d\d)">Investigate</a>', r'href="#rv09-inv-\1">Investigate</a>', s)
    s = s.replace('A channel more than ₹100 below it is a breach and is raised in the 08:00 briefing.',
                  'A channel more than ₹100 below it is a breach and is raised in the 08:00 briefing. Investigate shows the likely cause; Mark resolved closes it.')
    s = insert_before(s, '<div class="modal modal--sm" id="flow-filter"', mods)
    if 'id="flow-done"' not in s:
        s = insert_before(s, '</main>', modal('flow-done', 'Done', '', '<p class="field__hint">Saved with your name and the time.</p>', btn('OK', '#main', True), 'sm'))
    wr(f, s)
    cf = 'revenue-management/rv-09-rate-parity/rv-09-rate-parity.css'
    wr(cf, rd(cf) + '\n/* 2026-11-24 fixed rate, source, undercut chain (client notes 62-68) */\n.rv-fixed__g { display: grid; grid-template-columns: minmax(0, 1.4fr) minmax(0, 1fr); gap: 16px; align-items: start; }\n@media (max-width: 1024px) { .rv-fixed__g { grid-template-columns: 1fr; } }\n.rv-fixed__ch { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 6px 12px; }\n.rv-fixed__ch li { display: flex; gap: 8px; align-items: center; }\n.rv-fixed__f { display: flex; flex-wrap: wrap; align-items: center; justify-content: flex-end; gap: 8px; margin-top: 12px; }\n.rv-fixed__f .fd-muted { margin-right: auto; }\n.rv-chain { margin: 0; padding-left: 20px; display: grid; gap: 6px; }\n')
    print('rv09 ok; investigate links', n, 'modals', mods.count('rv09-inv-') // 2)
