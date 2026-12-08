"""Item 78 – new screen MT-16 External Work Orders (repairs given to an outside company).
List of external work orders (company with logo, job, item sent, linked WO, dates, value, acknowledgement, status),
"New external work order" pop-up (company name, logo, contact, GSTIN, address, linked work order / asset, items sent,
expected return, estimated cost, gate pass, how the acknowledgement is asked) and one printable external work order per
row (company letterhead with logo, hotel details, job, items, terms, acknowledgement block).
The page shell (head, menu, top bar) is taken from MT-10. Re-running rebuilds the page.
After building: tools/add-table-sort.py, add-mobile-cards.py, add-responsive.py, add-theme.py, menu entry (menu pass)."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

SVG = '<svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#%s"/></svg>'
CHEV = '<svg class="icon" width="14" height="14" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#chevron-down"/></svg>'
D = 'engineering-and-maintenance/mt-16-external-work-orders/'
os.makedirs(D, exist_ok=True)

COS = {  # key: name, initials, colour tint, address, GSTIN, contact, phone, email
    'crw': ('Cochin Motor Rewinding Works', 'CM', '#2B6CB0', 'Kaloor Industrial Estate, Kochi 682 017', '32ABCFC4421K1Z3', 'Biju Mathew', '+91 98470 21184', 'service@cochinrewinding.example'),
    'dai': ('Daikin Airconditioning India – Kochi service', 'DK', '#0E7490', 'NH 66 Bypass, Edappally, Kochi 682 024', '32AAACD3127Q1ZT', 'Rahul Menon', '+91 98950 44310', 'kochi.service@daikin.example'),
    'kes': ('Kerala Electronics Service Centre', 'KE', '#B7791F', 'MG Road, Ernakulam 682 035', '32AAKFK8890M1Z6', 'Sreejith P', '+91 94470 11203', 'repairs@keralaelectronics.example'),
    'hks': ('Hotel Kitchen Systems Kochi', 'HK', '#2F855A', 'Vyttila, Kochi 682 019', '32AADFH2231L1ZQ', 'Anoop George', '+91 98461 77420', 'amc@hksystems.example'),
    'sgp': ('Sree Gokulam Power Systems', 'SG', '#C05621', 'Aluva, Ernakulam 683 101', '32AAGFS6618D1Z0', 'Manikandan S', '+91 98471 66002', 'dg@sreegokulam.example'),
    'fur': ('Kochi Furniture Restorers', 'KF', '#6B4F2A', 'Thevara, Kochi 682 013', '32BBKPF7712C1Z9', 'Joseph Varkey', '+91 99610 23345', 'works@kochifurniture.example'),
}
ROWS = [  # no, company, job, item, linked WO, sent, expected, value, ack, ack_by, status, pill
    ('EXT-2026-0031', 'crw', 'Rewind washer drum motor (WE-02)', 'Motor 7.5 kW · serial EM-55821', 'WO-2231', '20 Oct 2026', '24 Oct 2026', '₹18,500.00', True, 'Biju Mathew · 20 Oct 16:10', 'At vendor', 'tentative'),
    ('EXT-2026-0030', 'dai', 'Replace compressor – split AC room 214', 'Compressor ZR34 · outdoor unit 214', 'WO-2210', '19 Oct 2026', '24 Oct 2026', '₹42,800.00', True, 'Rahul Menon · 19 Oct 11:42', 'At vendor', 'tentative'),
    ('EXT-2026-0029', 'kes', 'Repair TV main board – room 318', 'LG 43" TV · serial 312KC4410', 'WO-2224', '18 Oct 2026', '23 Oct 2026', '₹6,400.00', False, '', 'Sent – to acknowledge', 'dirty'),
    ('EXT-2026-0028', 'hks', 'Re-gas and test cold room condensing unit', 'Condensing unit · cold room – kitchen', 'WO-2235', '22 Oct 2026', '22 Oct 2026', '₹22,000.00', False, '', 'Sent – to acknowledge', 'dirty'),
    ('EXT-2026-0027', 'fur', 'Re-polish and re-upholster lobby sofa set', '3-seater sofa + 2 chairs', 'WO-2201', '08 Oct 2026', '20 Oct 2026', '₹31,500.00', True, 'Joseph Varkey · 08 Oct 15:20', 'Overdue 2 d', 'cancelled'),
    ('EXT-2026-0026', 'sgp', 'Overhaul DG 2 fuel injection pump', 'Fuel injection pump · DG 2', 'WO-2188', '02 Oct 2026', '10 Oct 2026', '₹27,350.00', True, 'Manikandan S · 02 Oct 10:05', 'Returned · 09 Oct', 'ready'),
    ('EXT-2026-0025', 'kes', 'Repair PA system amplifier – Periyar hall', 'Ahuja amplifier SSA-250M', 'WO-2179', '28 Sep 2026', '05 Oct 2026', '₹4,950.00', True, 'Sreejith P · 28 Sep 17:30', 'Returned · 04 Oct', 'ready'),
]

shell = rd('engineering-and-maintenance/mt-10-contractors-and-amc/index.html')
head, rest = shell[:shell.find('<main')], shell[shell.find('</main>') + len('</main>'):]
head = head.replace('<title>Contractors &amp; AMC · Aviv PMS</title>', '<title>External Work Orders · Aviv PMS</title>')
head = head.replace('href="mt-10-contractors-and-amc.css"', 'href="mt-16-external-work-orders.css"')
head = head.replace('<body data-screen="MT-10" data-code="MT-10" data-static="1">', '<body data-screen="MT-16" data-code="MT-16" data-static="1">')
ff = shell[shell.find('<div class="modal modal--sm" id="flow-filter"'):]
ff = ff[:ff.find('</div></div></div>') + len('</div></div></div>')] if 'id="flow-filter"' in shell else ''


def logo(k):
    c = COS[k]
    return '<span class="xw-logo" style="--xw:%s" aria-hidden="true">%s</span>' % (c[2], c[1])


def pill(cls, txt):
    ic = {'ready': 'check', 'tentative': 'clock', 'dirty': 'alert', 'cancelled': 'alert'}[cls]
    return '<span class="pill pill--%s">%s%s</span>' % (cls, SVG % ic, txt)


body = ''
for r in ROWS:
    no, k, job, item, wo, sent, exp, val, ack, ackby, st, pc = r
    c = COS[k]
    ackc = ('<span class="la-ok">' + SVG % 'check' + 'Acknowledged</span><span class="fd-sub">%s</span>' % ackby) if ack else \
           ('<span class="la-warn">' + SVG % 'clock' + 'Asked by e-mail</span><span class="fd-sub"><a class="fd-link" href="#x-%s">resend</a></span>' % no.lower())
    body += ('<tr><td class="dt__td nw" data-label="External WO" data-t><a class="fd-link" href="#x-%s" data-leads-to="MT-O16"><strong>%s</strong></a><span class="fd-sub">sent %s · back %s</span><span class="fd-sub"><a class="fd-link" href="/engineering-and-maintenance/mt-04-work-orders/" data-leads-to="MT-04">%s</a></span></td>'
             '<td class="dt__td" data-label="Company"><span class="xw-co">%s<span><strong>%s</strong><span class="fd-sub">%s</span></span></span></td>'
             '<td class="dt__td" data-label="Job">%s<span class="fd-sub">%s</span></td>'
             '<td class="dt__td dt__td--right num nw" data-label="Estimate">%s</td>'
             '<td class="dt__td" data-label="Acknowledgement">%s</td><td class="dt__td nw" data-label="Status" data-s>%s</td>'
             '<td class="dt__td nw" data-a><a class="btn btn--xs" href="#x-%s" data-leads-to="MT-O16">Open</a></td></tr>'
             ) % (no.lower(), no, sent[:6], exp[:6], wo, logo(k), c[0], c[5], job, item, val, ackc, pill(pc, st), no.lower())

vendors = ''.join('<option value="%s">%s</option>' % (k, c[0]) for k, c in COS.items())
new = ('<div class="modal modal--full" id="xw-new" data-code="MT-P16" role="dialog" aria-modal="true" aria-labelledby="xw-new-t"><a class="modal__backdrop" href="#main" aria-label="Close without saving" tabindex="-1"></a>'
       '<form class="modal__box" action="#t-xw-sent" method="get"><div class="modal__head"><a class="modal__back" href="#main">← Back</a><div><h2 class="modal__title" id="xw-new-t">New external work order <span class="code-chip">MT-P16</span></h2>'
       '<p class="modal__desc">A repair given to an outside company. The company receives the work order by e-mail with a link to acknowledge it; the item leaves the hotel on a gate pass.</p></div>'
       '<a class="modal__close" href="#main" aria-label="Close">' + SVG % 'x' + '</a></div><div class="modal__body">'
       '<h3 class="lf-card__t">' + SVG % 'building' + 'Company</h3><div class="s-grid2">'
       '<div class="field field--ro" data-fw="s"><span class="field__label">External WO no.</span><span class="la-ro">EXT-2026-0032</span><span class="field__hint">Running number (AD-06)</span></div>'
       '<div class="field" data-fw="l"><label class="field__label" for="xw-co">Company name <span class="field__req">*</span></label><input class="field__input" id="xw-co" name="company" type="text" required maxlength="80" list="xw-cos" placeholder="Type or pick a company"><datalist id="xw-cos">' + vendors + '</datalist><span class="field__hint">Vendor master (Purchase) or a new company</span></div>'
       '<div class="field" data-fw="m"><label class="field__label" for="xw-logo">Company logo</label><input class="field__input" id="xw-logo" name="logo" type="file" accept="image/*"><span class="field__hint">PNG / JPG – printed on the work order</span></div>'
       '<div class="field" data-fw="m"><label class="field__label" for="xw-cp">Contact person <span class="field__req">*</span></label><input class="field__input" id="xw-cp" name="contact" type="text" required maxlength="60"></div>'
       '<div class="field" data-fw="s"><label class="field__label" for="xw-ph">Phone <span class="field__req">*</span></label><input class="field__input" id="xw-ph" name="phone" type="tel" required maxlength="16"></div>'
       '<div class="field" data-fw="m"><label class="field__label" for="xw-em">E-mail <span class="field__req">*</span></label><input class="field__input" id="xw-em" name="email" type="email" required maxlength="80"><span class="field__hint">The acknowledgement link is sent here</span></div>'
       '<div class="field" data-fw="m"><label class="field__label" for="xw-gst">GSTIN</label><input class="field__input" id="xw-gst" name="gstin" type="text" maxlength="15" pattern="[0-9]{2}[A-Z0-9]{13}"></div>'
       '<div class="field" data-fw="l"><label class="field__label" for="xw-ad">Address</label><input class="field__input" id="xw-ad" name="address" type="text" maxlength="120"></div></div>'
       '<h3 class="lf-card__t">' + SVG % 'wrench' + 'Job</h3><div class="s-grid2">'
       '<div class="field" data-fw="m"><label class="field__label" for="xw-wo">Linked work order</label><div class="field__wrap"><select class="field__input field__input--select" id="xw-wo" name="wo"><option value="">None</option><option>WO-2237 · AC not cooling – room 305</option><option>WO-2235 · Cold room temperature high</option><option>WO-2231 · Washer not draining – WE-02</option><option>WO-2224 · TV no signal – room 318</option><option>WO-2210 · AC compressor – room 214</option></select>' + CHEV + '</div></div>'
       '<div class="field" data-fw="m"><label class="field__label" for="xw-as">Asset</label><div class="field__wrap"><select class="field__input field__input--select" id="xw-as" name="asset"><option value="">Not an asset</option><option>AS-ENG-001 · DG set 1</option><option>AS-ENG-002 · DG set 2</option><option>AS-LDY-002 · Washer extractor WE-02</option><option>AS-ENG-014 · Cold room – kitchen</option></select>' + CHEV + '</div><span class="field__hint">Asset register (MT-07)</span></div>'
       '<div class="field field--wide"><label class="field__label" for="xw-j">Work to be done <span class="field__req">*</span></label><textarea class="field__input" id="xw-j" name="job" rows="2" required maxlength="400"></textarea></div>'
       '<div class="field" data-fw="l"><label class="field__label" for="xw-it">Item(s) sent with serial no.</label><input class="field__input" id="xw-it" name="items" type="text" maxlength="160"></div>'
       '<div class="field" data-fw="s"><label class="field__label" for="xw-sd">Sent on <span class="field__req">*</span></label><input class="field__input" id="xw-sd" name="sent" type="date" value="2026-10-22" required></div>'
       '<div class="field" data-fw="s"><label class="field__label" for="xw-ed">Expected back <span class="field__req">*</span></label><input class="field__input" id="xw-ed" name="expected" type="date" required></div>'
       '<div class="field" data-fw="s"><label class="field__label" for="xw-est">Estimated cost (₹)</label><input class="field__input num" id="xw-est" name="estimate" type="number" min="0" step="0.01"><span class="field__hint">Above ₹25,000.00 needs the GM (MTS-12)</span></div>'
       '<div class="field" data-fw="s"><label class="field__label" for="xw-gp">Gate pass no.</label><input class="field__input" id="xw-gp" name="gate_pass" type="text" maxlength="20" placeholder="Returnable"></div>'
       '<div class="field" data-fw="m"><label class="field__label" for="xw-ph2">Photo of the item</label><input class="field__input" id="xw-ph2" name="photo" type="file" accept="image/*"></div></div>'
       '<h3 class="lf-card__t">' + SVG % 'pen-line' + 'Acknowledgement</h3><div class="s-grid2">'
       '<fieldset class="field fd-fieldset field--wide"><legend class="field__label">Ask the company to acknowledge by</legend><div class="row fd-multi">'
       '<label class="check"><input class="check__input" type="checkbox" name="ack" value="email" checked><span class="check__box"></span>E-mail link</label>'
       '<label class="check"><input class="check__input" type="checkbox" name="ack" value="whatsapp"><span class="check__box"></span>WhatsApp link</label>'
       '<label class="check"><input class="check__input" type="checkbox" name="ack" value="sign"><span class="check__box"></span>Signature on the printed copy at hand-over</label></div>'
       '<span class="field__hint">The company confirms the job, the items received and the expected date; the time and name are stored on the work order.</span></fieldset></div>'
       '</div><div class="modal__foot"><a class="btn" href="#main">Cancel</a><span class="s-spacer"></span><button class="btn btn--primary" type="submit">' + SVG % 'send' + 'Send external work order</button></div></form></div>'
       '<div class="fd-toast" id="t-xw-sent" role="status" aria-live="polite">' + SVG % 'check-circle' + '<div class="fd-toast__text">External work order sent<small>EXT-2026-0032 e-mailed to the company with the acknowledgement link; the gate pass is ready to print.</small></div><a class="fd-toast__x" href="#main" aria-label="Dismiss">' + SVG % 'x' + '</a></div>')

docs = ''
for r in ROWS:
    no, k, job, item, wo, sent, exp, val, ack, ackby, st, pc = r
    c = COS[k]
    ackblock = ('<div class="xw-ack xw-ack--ok">' + SVG % 'check-circle' + '<div><strong>Acknowledged by %s</strong><span>%s · via e-mail link · ref. ACK-%s</span></div></div>' % (c[5], ackby.split(' · ')[1], no[-4:])) if ack else \
               ('<div class="xw-ack">' + SVG % 'clock' + '<div><strong>Waiting for the company to acknowledge</strong><span>Link e-mailed to %s on %s</span></div><a class="btn btn--xs" href="#t-xw-resent">Resend link</a></div>' % (c[7], sent))
    docs += ('<div class="modal modal--lg" id="x-%s" data-code="MT-O16" role="dialog" aria-modal="true" aria-labelledby="x-%s-t"><a class="modal__backdrop" href="#main" aria-label="Close" tabindex="-1"></a>'
             '<div class="modal__box"><div class="modal__head"><div><h2 class="modal__title" id="x-%s-t">External work order %s <span class="code-chip">MT-O16</span></h2></div><a class="modal__close" href="#main" aria-label="Close">' + SVG % 'x' + '</a></div>'
             '<div class="modal__body"><article class="paper xw-doc"><header class="xw-doc__h">%s<div><strong class="xw-doc__co">%s</strong><span>%s</span><span>GSTIN %s · %s · %s</span></div>'
             '<div class="xw-doc__no"><b>%s</b><span>External work order</span></div></header>'
             '<dl class="xw-doc__dl"><div><dt>From</dt><dd>The Aviv Kochi – Engineering<br>Bristow Road, Willingdon Island, Kochi 682 003 · GSTIN 32AACCE1226H1Z9</dd></div>'
             '<div><dt>Contact</dt><dd>%s · %s</dd></div><div><dt>Work order</dt><dd>%s</dd></div><div><dt>Sent on</dt><dd>%s</dd></div><div><dt>Expected back</dt><dd>%s</dd></div><div><dt>Estimate</dt><dd>%s + GST</dd></div></dl>'
             '<table class="xw-doc__t"><thead><tr><th>Work to be done</th><th>Item(s) sent</th></tr></thead><tbody><tr><td>%s</td><td>%s</td></tr></tbody></table>'
             '<p class="xw-doc__terms">Returnable gate pass GP-%s. Please quote the work order number on the invoice; any extra work above the estimate must be approved in writing before it is done. Warranty on the repair as per your terms.</p>'
             '%s<div class="xw-doc__sign"><span>Issued by: Rajeev Krishnan, Chief Engineer</span><span>Received by (company): ____________________</span></div></article></div>'
             '<div class="modal__foot"><a class="btn" href="#main">Close</a><span class="s-spacer"></span><a data-doc="pdf" class="btn" href="#t-xw-file">' + SVG % 'download' + 'PDF</a><a data-doc="print" class="btn btn--primary" href="#t-xw-file">' + SVG % 'printer' + 'Print</a></div></div></div>'
             ) % (no.lower(), no.lower(), no.lower(), no, logo(k), c[0], c[3], c[4], c[6], c[7], no, c[5], c[6], wo, sent, exp, val, job, item, no[-4:], ackblock)
docs += ('<div class="fd-toast" id="t-xw-resent" role="status" aria-live="polite">' + SVG % 'send' + '<div class="fd-toast__text">Acknowledgement link sent again<small>The company gets the e-mail with the work order and the link.</small></div><a class="fd-toast__x" href="#main" aria-label="Dismiss">' + SVG % 'x' + '</a></div>'
         '<div class="fd-toast" id="t-xw-file" role="status" aria-live="polite">' + SVG % 'check-circle' + '<div class="fd-toast__text">External work order ready<small>The document is created for printing or as a PDF.</small></div><a class="fd-toast__x" href="#main" aria-label="Dismiss">' + SVG % 'x' + '</a></div>')

crumb = lambda t: ('<li>\n                    <svg class="icon" width="14" height="14" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#chevron-right"/></svg>\n                    %s\n                  </li>' % t)
filt = ('<div class="page-header__filters"><div class="hctl">'
        '<label class="hfilter__btn" for="mt-16-f" title="Show or hide the filters">' + SVG % 'filter' + '<span>Filter</span><i class="hfilter__dot" aria-hidden="true"></i>' + CHEV + '</label>'
        '<input class="hfilter__tg" type="checkbox" id="mt-16-f" aria-label="Show filters">'
        '<form class="hfilter" method="get" action="" role="search" aria-label="Filters"><span class="hfilter__hic" title="Filters">' + SVG % 'filter' + '</span>'
        '<div class="hfilter__grid"><label class="hf-f"><span class="hf-f__l">Company</span><select class="hf-f__c" name="company"><option>All</option>' + ''.join('<option>%s</option>' % c[0] for c in COS.values()) + '</select>' + CHEV + '</label>'
        '<label class="hf-f"><span class="hf-f__l">Status</span><select class="hf-f__c" name="status"><option>All</option><option>Waiting for acknowledgement</option><option>At vendor</option><option>Overdue</option><option>Returned</option></select>' + CHEV + '</label>'
        '<label class="hf-f"><span class="hf-f__l">From</span><input class="hf-f__c" type="date" name="from" value="2026-09-01"></label><label class="hf-f"><span class="hf-f__l">To</span><input class="hf-f__c" type="date" name="to" value="2026-10-22"></label></div>'
        '<div class="hfilter__acts"><button class="hfilter__clear" type="reset">' + SVG % 'x' + '<span>Clear</span></button><a class="hfilter__done" href="#flow-filter">' + SVG % 'check' + 'Apply</a></div></form></div></div>')
main = ('<main class="app__content" id="main" data-code="MT-16" tabindex="-1">\n'
        '          <header class="page-header">\n            <div class="page-header__top">\n              <nav class="breadcrumb" aria-label="Breadcrumb">\n                <ol>\n'
        '                  <li><a href="/common/cm-06-home-launcher/">Home</a></li>\n                  '
        + crumb('<a href="/engineering-and-maintenance/mt-01-engineering-dashboard/">Engineering &amp; Maintenance</a>') + '\n                  '
        + crumb('<span aria-current="page">External work orders</span>') + '\n                </ol>\n              </nav>\n            </div>\n'
        '            <div class="page-header__row">\n              <div class="page-header__text">\n                <h1 class="page-header__title">External Work Orders</h1>\n              </div>\n'
        '              <span class="code-chip" title="Screen code">MT-16</span>\n              ' + filt + '\n'
        '              <div class="page-header__actions"><a data-doc="export" class="btn ph-ic" href="#t-xw-file">' + SVG % 'download' + '<span class="ph-x">Export</span></a>'
        '<a class="btn btn--primary" href="#xw-new" data-leads-to="MT-P16">' + SVG % 'plus' + 'New external work order</a></div>\n            </div>\n          </header>\n'
        '          <div class="law xww">\n'
        '            <ul class="hkh__k loc-k"><li><b class="num">5</b>with outside companies</li><li><b class="num">2</b>waiting for acknowledgement</li><li><b class="num">1</b>overdue</li><li><b class="num">₹1,21,000.00</b>estimates open</li><li><b class="num">2</b>returned this month</li></ul>\n'
        '            <p class="ln-k">' + SVG % 'info' + 'Repairs given to an outside company: what was sent, to whom, when it comes back and the company\'s acknowledgement. Open a row for the printable work order with the company logo.</p>\n'
        '            <div class="pgw"><div class="s-scroll"><table class="dt__table" data-code="MT-16-list" data-mc><caption class="sr-only">External work orders</caption>'
        '<thead><tr><th scope="col">External WO</th><th scope="col">Company</th><th scope="col">Job</th><th scope="col" class="dt__th--right">Estimate</th><th scope="col">Acknowledgement</th><th scope="col">Status</th><th scope="col"><span class="sr-only">Actions</span></th></tr></thead><tbody>'
        + body + '</tbody></table></div></div>\n          </div>\n          ' + new + docs + ff + '\n        </main>')
wr(D + 'index.html', head + main + rest)

css = '''/* MT-16 External Work Orders */
.xw-logo { display: inline-grid; place-items: center; inline-size: 32px; block-size: 32px; border-radius: 8px; flex: none;
  font: 700 12px/1 var(--font-ui); letter-spacing: .04em; color: #fff; background: var(--xw, var(--em-600)); }
.xw-co { display: flex; align-items: center; gap: 10px; }
.xw-doc { padding: 24px; }
.xw-doc__h { display: flex; align-items: center; gap: 14px; padding-bottom: 14px; border-bottom: 1px solid var(--line); }
.xw-doc__h .xw-logo { inline-size: 52px; block-size: 52px; font-size: 18px; border-radius: 12px; }
.xw-doc__h > div:nth-child(2) { display: grid; gap: 2px; flex: 1; font-size: 12px; color: var(--ink-3); }
.xw-doc__co { font: 600 18px/1.2 var(--font-display); color: var(--em-900); }
.xw-doc__no { display: grid; text-align: right; font-size: 12px; color: var(--ink-3); }
.xw-doc__no b { font: 600 16px/1.2 var(--font-ui); color: var(--em-900); }
.xw-doc__dl { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px 18px; margin: 14px 0; }
.xw-doc__dl > div:first-child { grid-column: span 2; }
.xw-doc__dl dt { font-size: 11px; text-transform: uppercase; letter-spacing: .06em; color: var(--ink-3); }
.xw-doc__dl dd { margin: 2px 0 0; font-size: 13px; }
.xw-doc__t { inline-size: 100%; border-collapse: collapse; font-size: 13px; }
.xw-doc__t th, .xw-doc__t td { text-align: left; padding: 8px 10px; border: 1px solid var(--line); vertical-align: top; }
.xw-doc__t th { font-size: 11px; text-transform: uppercase; letter-spacing: .06em; color: var(--ink-3); }
.xw-doc__terms { font-size: 12px; color: var(--ink-3); margin: 12px 0; }
.xw-ack { display: flex; align-items: center; gap: 10px; padding: 10px 12px; border: 1px solid var(--line); border-radius: 10px; }
.xw-ack > div { display: grid; flex: 1; font-size: 12px; color: var(--ink-3); }
.xw-ack strong { font-size: 13px; color: var(--em-900); }
.xw-ack--ok { border-color: #2F855A; background: color-mix(in srgb, #2F855A 7%, transparent); }
.xw-ack--ok > .icon { color: #2F855A; }
.xw-doc__sign { display: flex; justify-content: space-between; gap: 16px; margin-top: 18px; font-size: 12px; color: var(--ink-3); }
.xww .lf-card__t { margin-top: 6px; }
#xw-new .lf-card__t { margin: 6px 0 8px; }
@media (min-width: 1025px) {
  .xww td[data-label="Company"] { min-width: 190px; }
  .xww td[data-label="Job"] { min-width: 190px; }
}
'''
wr(D + 'mt-16-external-work-orders.css', css)
print('MT-16 built', len(ROWS), 'rows')
