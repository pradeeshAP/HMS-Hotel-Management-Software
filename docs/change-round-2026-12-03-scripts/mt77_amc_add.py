"""Item 77 – AMC: add option on Contractors & AMC (MT-10).
Header button "Add AMC" opens a pop-up (MT-P10A) with the fields of the Engineering Setup contract form (MTS-10):
contract, vendor, period, visit frequency, response time, value, document, covered assets. The contract is kept in MTS-10.
Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

SVG = '<svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#%s"/></svg>'
src = rd('engineering-setup/mts-10-contractors-and-amc/index.html')
i = src.find('<form class="la-add__f"'); j = src.find('</form>', i)
f = src[i:j]
grid = f[f.find('<div class="s-grid2'):f.find('<div class="la-add__a">')]
grid = grid.replace('class="s-grid2 la-cols la-cols--8"', 'class="s-grid2"')
grid = re.sub(r'(id|for)="am-', r'\1="mta-', grid)

P = 'engineering-and-maintenance/mt-10-contractors-and-amc/index.html'
s = rd(P)
if 'id="mt10-add"' not in s:
    s = s.replace('<div class="page-header__actions"></div>',
                  '<div class="page-header__actions"><a class="btn btn--primary" href="#mt10-add" data-leads-to="MT-P10A">' + SVG % 'plus' + 'Add AMC</a></div>', 1)
    m = ('<div class="modal modal--lg" id="mt10-add" data-code="MT-P10A" role="dialog" aria-modal="true" aria-labelledby="mt10-add-t"><a class="modal__backdrop" href="#main" aria-label="Close without saving" tabindex="-1"></a>'
         '<form class="modal__box" action="#t-mt10-added" method="get"><div class="modal__head"><div><h2 class="modal__title" id="mt10-add-t">Add annual maintenance contract <span class="code-chip">MT-P10A</span></h2>'
         '<p class="modal__desc">A new AMC with its vendor, period, visits and covered assets. It is saved in Contractors &amp; AMC of Engineering Setup (MTS-10); visits then show here and reminders start 60 days before it ends.</p></div>'
         '<a class="modal__close" href="#main" aria-label="Close">' + SVG % 'x' + '</a></div><div class="modal__body">' + grid + '</div>'
         '<div class="modal__foot"><a class="btn" href="#main">Cancel</a><a class="btn" href="/engineering-setup/mts-10-contractors-and-amc/" data-leads-to="MTS-10">Contracts in setup</a><button class="btn btn--primary" type="submit">Add AMC</button></div></form></div>'
         '<div class="fd-toast" id="t-mt10-added" role="status" aria-live="polite">' + SVG % 'check-circle' + '<div class="fd-toast__text">AMC added<small>Saved in Contractors &amp; AMC (MTS-10) – its visits are planned and the renewal reminder is set.</small></div><a class="fd-toast__x" href="#main" aria-label="Dismiss">' + SVG % 'x' + '</a></div>')
    k = s.find('</main>'); s = s[:k] + m + s[k:]
    wr(P, s); print('MT-10 Add AMC')
