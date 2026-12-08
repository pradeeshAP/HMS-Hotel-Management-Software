"""Items 254–257: Restrictions (RV-07).
254 – the 'Close or open a channel' section is removed.
255 – restrictions apply to bookings made in Aviv PMS (reservations, front desk, website / app booking engine).
256 – they are not applied to external bookings unless the Channel Manager connection supports them (switch in RSS-10,
      per-OTA support shown in the Channel Manager RV-13).
257 – the Channel Manager connects to the external platforms; a white-label channel manager is the fallback (RV-13, RSS-10).
Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

INFO = '<svg class="icon" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#info"/></svg>'
P = 'revenue-management/rv-07-restrictions-and-overbooking/index.html'
s = rd(P)
if 'id="rv07-cm"' in s:
    a = s.index('<section class="fd-sec cc-sec" id="rv07-cm"')
    b = s.index('</section>', a) + len('</section>')
    s = s[:a] + ('<div class="fd-banner fd-banner--info cc-banner rv07-scope" id="rv07-scope">' + INFO +
                 '<div class="fd-banner__t"><strong>Where these restrictions apply</strong>'
                 'Only to bookings made in Aviv PMS – reservations, the front desk and the Aviv website / app booking engine. '
                 'Bookings from OTAs and other external platforms are not checked against them; a restriction reaches an OTA only where the '
                 '<a class="fd-link" href="/revenue-management/rv-13-channel-manager/#cm-conn" data-leads-to="RV-13">Channel Manager connection</a> supports it '
                 '(otherwise set it on the OTA extranet). Rule in <a class="fd-link" href="/setup/rss-10-restrictions/#rss10-scope" data-leads-to="RSS-10">Restrictions setup (RSS-10)</a>.'
                 '</div></div>') + s[b:]
    s = s.replace('Applies to BAR for all channels; suites are never overbooked.',
                  'Applies to bookings made in Aviv PMS; sent to an OTA only where the Channel Manager supports it. Suites are never overbooked.', 1)
    wr(P, s)
    print('RV-07: channel section removed', s.count('cm-0'))

R = 'setup/rss-10-restrictions/index.html'
r = rd(R)
if 'rss10-scope' not in r:
    sw = lambda i, txt, on=True: ('<div class="field field--toggle"><label class="sw" for="%s"><input id="%s" type="checkbox" role="switch"%s><span class="sw__track"></span>%s</label></div>'
                                  % (i, i, ' checked' if on else '', txt))
    block = ('<section class="fd-sec cc-sec rss10-scope" id="rss10-scope"><h2 class="fd-sec__t">Where restrictions apply</h2>'
             '<p class="fd-sec__d">Minimum stay, CTA / CTD and stop-sell are checked on bookings made in Aviv PMS. External platforms follow them only when the channel manager passes them on.</p>'
             '<div class="s-grid2">'
             + sw('rss10-int', 'Apply to bookings made in Aviv PMS (reservations, front desk, website and app booking engine)')
             + sw('rss10-ext', 'Send restrictions to the OTAs through the Channel Manager – only for the platforms whose connection supports them')
             + '<div class="field" data-fw="m"><label class="field__label" for="rss10-noconn">When a platform is not supported</label><div class="field__wrap">'
               '<select class="field__input field__input--select" id="rss10-noconn"><option selected>Do not apply – set it on the OTA extranet</option>'
               '<option>Use the white-label channel manager</option></select>'
               '<svg class="icon" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#chevron-down"/></svg></div>'
               '<span class="field__hint">Which platforms are supported: <a class="fd-link" href="/revenue-management/rv-13-channel-manager/#cm-conn" data-leads-to="RV-13">Channel Manager (RV-13)</a></span></div>'
             '</div></section>\n')
    i = r.index('<div class="s-toolbar" data-flow="add-row"><a class="btn btn--sm" href="#rss-10-add-restriction"')
    r = r[:i] + block + r[i:]
    wr(R, r)
    print('RSS-10 scope added')
