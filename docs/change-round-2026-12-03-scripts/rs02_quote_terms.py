"""Item 214: the quote format and its terms & conditions come from setup.
RSS-21 gets the template QUOTE-DOC 'Quote document (PDF)' (layout, what the PDF shows, validity, terms & conditions,
footer). Every Send quote pop-up (RS-02, RS-03a) says where the message, format and terms come from and attaches
the PDF; every quote preview (RS-O01) shows the terms. Idempotent."""
import os, re, sys, glob
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr, ROOT

TERMS = ['Rates are per room per night; GST is shown separately as per the slab of each night.',
         'This quote is valid until the date shown and is subject to availability when you confirm.',
         'Check-in from 15:00, check-out by 12:00. Guests must be 18 or older; pets are not allowed.',
         'Cancellation and advance payment follow the hotel policy written on the booking confirmation.',
         'To confirm, reply to this quote or pay the advance to the hotel bank account shown on the confirmation.']
CHEV = '<svg class="icon field__chevron" viewBox="0 0 24 24" aria-hidden="true"><use href="/assets/icons/sprite.svg#chevron-down"/></svg>'
X = '<svg class="icon" width="18" height="18" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#x"/></svg>'


def sel(fid, label, opts, cur):
    return ('<div class="field"><label class="field__label" for="%s">%s</label><div class="field__wrap"><select class="field__input field__input--select" id="%s">%s</select>%s</div></div>'
            % (fid, label, fid, ''.join('<option%s>%s</option>' % (' selected' if o == cur else '', o) for o in opts), CHEV))


def sw(label, on=True):
    return '<label class="sw"><input type="checkbox" role="switch"%s><span class="sw__track"></span>%s</label>' % (' checked' if on else '', label)


# ---------- RSS-21 ----------
p = 'setup/rss-21-message-and-document-templates/index.html'
s = rd(p)
if 'QUOTE-DOC' not in s:
    row = [m.group(0) for m in re.finditer(r'[ \t]*<tr[^>]*>(?:(?!</tr>).)*</tr>\n', s, re.S) if 'QUOTE-EMAIL' in m.group(0)][0]
    nr = (row.replace('QUOTE-EMAIL', 'QUOTE-DOC').replace('Quote – Email', 'Quote document (PDF)')
          .replace('data-label="Channel" data-w2>Email', 'data-label="Channel" data-w2>PDF attachment'))
    s = s.replace(row, row + nr, 1)
    body = ('<div class="s-grid2">'
            '<div class="field"><label class="field__label" for="qd-1">Code <span class="field__req">*</span></label><input class="field__input" id="qd-1" type="text" value="QUOTE-DOC" required></div>'
            '<div class="field"><label class="field__label" for="qd-2">Name <span class="field__req">*</span></label><input class="field__input" id="qd-2" type="text" value="Quote document (PDF)" required></div>'
            + sel('qd-3', 'Layout', ['Letterhead with night-by-night prices', 'Letterhead with one total per room type', 'Compact – one page summary'], 'Letterhead with night-by-night prices')
            + sel('qd-4', 'Language', ['English', 'Malayalam', 'Hindi'], 'English') +
            '<div class="field"><label class="field__label" for="qd-5">Quote valid for (hours)</label><input class="field__input" id="qd-5" type="number" min="1" max="720" value="48"><span class="field__hint">Fills “Quote valid until” on Send quote; staff can shorten it</span></div>'
            '<div class="field"><label class="field__label" for="qd-6">Title on the document</label><input class="field__input" id="qd-6" type="text" value="Quotation"></div>'
            '</div>'
            '<fieldset class="form-section"><legend class="form-section__title">What the PDF shows</legend><div class="s-grid2">'
            + sw('Hotel logo, address and GSTIN (from RSS-02)') + sw('Night-by-night room price') + sw('GST break-up by slab') + sw('Meal plan and extras')
            + sw('Hotel bank account for the advance (FDS-11)') + sw('Cancellation policy text (RSS-12)') + '</div></fieldset>'
            '<div class="field"><label class="field__label" for="qd-7">Terms &amp; conditions <span class="field__req">*</span></label>'
            '<textarea class="field__input field__input--area" id="qd-7" rows="6">' + '\n'.join(TERMS) + '</textarea>'
            '<span class="field__hint">One condition per line – printed as a numbered list on every quote and attached to the quote message</span></div>'
            '<div class="field"><label class="field__label" for="qd-8">Footer / signature</label><input class="field__input" id="qd-8" type="text" value="Reservations team · The Aviv Kochi · +91 484 266 8888"></div>'
            + sw('Active') +
            '<a class="btn" href="#RSS-P18-QUOTE-DOC" data-opens="RSS-P18">Preview</a>')
    md = ('<div class="modal modal--full" id="RSS-21a-QUOTE-DOC" data-code="RSS-21a" role="dialog" aria-modal="true" aria-labelledby="RSS-21a-QUOTE-DOC-t">'
          '<a class="modal__backdrop" href="#" aria-label="Close without saving" tabindex="-1"></a><form class="modal__box" action="#" novalidate>'
          '<div class="modal__head"><div><h2 class="modal__title" id="RSS-21a-QUOTE-DOC-t">Template editor</h2><p class="modal__desc">Quote document (PDF) – format and terms of every quote sent from RS-02 / RS-03a</p></div>'
          '<a class="modal__close" href="#" aria-label="Close">' + X + '</a></div><div class="modal__body">' + body + '</div>'
          '<div class="modal__foot"><a class="btn" href="#">Cancel</a><a class="btn btn--primary" href="#flow-done">Save template</a></div></form></div>')
    pv = ('<div class="modal modal--lg" id="RSS-P18-QUOTE-DOC" data-code="RSS-P18" role="dialog" aria-modal="true" aria-labelledby="RSS-P18-QUOTE-DOC-t">'
          '<a class="modal__backdrop" href="#" aria-label="Close" tabindex="-1"></a><div class="modal__box"><div class="modal__head"><div>'
          '<h2 class="modal__title" id="RSS-P18-QUOTE-DOC-t">Preview</h2><p class="modal__desc">Quote document (PDF) · example data</p></div>'
          '<a class="modal__close" href="#" aria-label="Close">' + X + '</a></div><div class="modal__body"><div class="card" style="background:var(--surface-2)">'
          '<p><strong>The Aviv Kochi</strong><br>Bristow Road, Willingdon Island, Kochi 682 003 · GSTIN 32AACCE1226H1Z9</p>'
          '<p><strong>Quotation</strong> QT-26-27-0009 · Ms Priya Noel · 24 – 26 Oct 2026 · 1 × Garden Deluxe Room, CP</p>'
          '<p>Amount payable <strong>₹19,821.64</strong> including GST · valid until 24 Oct 2026 10:00</p>'
          '<p><strong>Terms &amp; conditions</strong></p><ol class="rs-qterms">' + ''.join('<li>%s</li>' % t for t in TERMS) + '</ol>'
          '<p class="field__hint">Reservations team · The Aviv Kochi · +91 484 266 8888</p></div></div>'
          '<div class="modal__foot"><a class="btn" href="#">Close</a><a class="btn btn--primary" data-doc="pdf" href="#RSS-P18-QUOTE-DOC">Download PDF</a></div></div></div>')
    i = s.find('<div class="modal modal--full" id="RSS-21a-QUOTE-EMAIL"')
    s = s[:i] + md + pv + s[i:]
    wr(p, s)
    print('RSS-21: QUOTE-DOC added')

# ---------- RS-02 and RS-03a ----------
NOTE = ('<p class="field__hint rs-qsrc">The message, the PDF format and the terms &amp; conditions come from setup – '
        '<a href="/setup/rss-21-message-and-document-templates/">RSS-21 templates</a> QUOTE-WA, QUOTE-EMAIL and QUOTE-DOC.</p>'
        '<label class="check"><input class="check__input" type="checkbox" checked><span class="check__box"></span>Attach the quote PDF with terms &amp; conditions</label>')
TBLK = ('<div class="rs-qterms-b"><p><strong>Terms &amp; conditions</strong></p><ol class="rs-qterms">' + ''.join('<li>%s</li>' % t for t in TERMS) +
        '</ol><p class="field__hint">Format and terms: RSS-21 template QUOTE-DOC.</p></div>')
pages = ['reservation/rs-02-enquiry-entry/index.html'] + [os.path.relpath(x, ROOT).replace(os.sep, '/') for x in glob.glob(os.path.join(ROOT, 'reservation/rs-03a-enquiry-detail/*.html'))]
for p in pages:
    s = rd(p)
    o = s
    if 'rs-qsrc' not in s:
        s = re.sub(r'(<p class="field__hint" data-flow="rs02-more">Quote number [^<]*is given when the quote is sent\.</p>)', lambda m: m.group(1) + NOTE, s)
    if 'rs-qterms-b' not in s:
        s = re.sub(r'(<p><strong>Amount payable [^\n]*?</p>)(\s*</div>\s*</div>\s*<div class="modal__foot">)', lambda m: m.group(1) + TBLK + m.group(2), s)
    if s != o:
        wr(p, s)
        print(p, s.count('rs-qsrc'), s.count('rs-qterms-b'))

CSS = '\n/* 2026-12-03 (client 214): quote terms from RSS-21 QUOTE-DOC */\n.rs-qterms { margin: 4px 0 6px 18px; padding: 0; font-size: 12px; line-height: 1.5; color: var(--ink-2); }\n.rs-qterms-b { margin-top: 10px; padding-top: 8px; border-top: 1px solid var(--line); }\n'
c = 'css/aviv/refresh.css'
t = rd(c)
if '.rs-qterms' not in t:
    wr(c, t + CSS)
