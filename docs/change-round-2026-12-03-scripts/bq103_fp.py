"""Item 103 – Event booking: Function Prospects (FP) inside every event page (BQ-05).
The FP holds the event date and basic details, the menu, advance received, balance and the hotel bank details; Save and Send
(after creation View / Edit / Send); the banquet KOT goes to the kitchen from the FP; the Event-Day Sheet is opened from the FP
(not from the menu); Billing and Settlement open the billing page (BQ-08) where the balance can go to the City Ledger."""
import os, re, sys, glob
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import ROOT, rd, wr
from ui import svg, field, modal, ensure_flow_done

BANK = 'HDFC Bank, Willingdon Island branch · A/c 5020 0012 3456 78 · IFSC HDFC0000123'
files = sorted(glob.glob(os.path.join(ROOT, 'banquets-and-events/bq-05-event-booking/*.html')))
done = 0
for f in files:
    rel = os.path.relpath(f, ROOT).replace(os.sep, '/')
    s = rd(rel)
    if 'data-code="BQ-05-fp"' in s or 'data-code="BQ-05-header"' not in s:
        continue
    no = re.search(r'<b>(EVT-\d{4}-\d{4})</b>', s).group(1)
    fp = no.replace('EVT', 'FP')
    dd = dict(re.findall(r'<div><dt>([^<]+)</dt><dd[^>]*>(.*?)</dd></div>', s))
    ev = re.sub(r'<[^>]+>', '', dd.get('Event', ''))
    client = re.sub(r'<[^>]+>', '', dd.get('Client', ''))
    dates = re.sub(r'<[^>]+>', '', dd.get('Dates', ''))
    venues = re.sub(r'<[^>]+>', '', dd.get('Venues', ''))
    pax = re.sub(r'<[^>]+>', '', dd.get('Pax', ''))
    val = re.sub(r'<[^>]+>', '', dd.get('Value incl. GST', ''))
    adv = re.sub(r'<[^>]+>', '', dd.get('Advance received', ''))
    bal = re.sub(r'<[^>]+>', '', dd.get('Balance', ''))
    definite = 'ls--ok' in s[s.find('data-code="BQ-05-header"'):s.find('data-code="BQ-05-header"') + 700]
    ref = no[-4:]
    state = ('FP created · sent to the client' if definite else 'FP not created yet – created when the event is Definite')
    pill = '<span class="pill hk-pill %s">%s</span>' % ('ls--ok' if definite else 'ls--pend', 'FP ready' if definite else 'Not created')
    acts = ('<a class="btn btn--sm" href="#fp-view-%s" data-leads-to="BQ-P05">%sView</a><a class="btn btn--sm" href="#fp-edit-%s" data-leads-to="BQ-P05">%sEdit</a>'
            '<a class="btn btn--sm btn--primary" href="#fp-send-%s" data-leads-to="BQ-P05">%sSend</a><a class="btn btn--sm" href="#fp-kot-%s">%sBanquet KOT to kitchen</a>'
            '<a class="btn btn--sm" href="/banquets-and-events/bq-07-event-day-sheet/" data-leads-to="BQ-07">%sEvent-day sheet</a>'
            % (ref, svg('eye', 14), ref, svg('pencil', 14), ref, svg('send', 14), ref, svg('utensils', 14), svg('clipboard-list', 14))) if definite else \
           ('<a class="btn btn--sm btn--primary" href="#fp-edit-%s">%sCreate FP</a>' % (ref, svg('plus', 14)))
    card = ('<section class="lf-card" data-code="BQ-05-fp"><h3 class="lf-card__t">%sFunction Prospects (FP) <small>%s · %s</small><span style="margin-left:auto">%s</span></h3>'
            '<div class="ev-acts">%s</div>'
            '<div class="ev-acts"><a class="btn btn--sm" href="/banquets-and-events/bq-08-banquet-billing/" data-leads-to="BQ-08">%sBilling</a>'
            '<a class="btn btn--sm btn--primary" href="/banquets-and-events/bq-08-banquet-billing/#settle" data-leads-to="BQ-08">%sSettlement</a>'
            '<span class="field__hint">The balance %s can be settled by cash, card, UPI, bank transfer or on the City Ledger of the client.</span></div></section>'
            % (svg('file-text', 16), fp, state, pill, acts, svg('receipt', 14), svg('banknote', 14), bal))
    k = s.find('<p class="ln-k">Tabs Functions')
    if k < 0:
        k = s.find('<div class="fd-toast" id="t-saved"')
    s = s[:k] + card + '\n            ' + s[k:]
    # pop-ups
    summ = ('<dl class="ev-sum"><div><dt>Function Prospects</dt><dd class="num">%s</dd></div><div><dt>Event</dt><dd>%s</dd></div><div><dt>Client</dt><dd>%s</dd></div><div><dt>Date and time</dt><dd class="num">%s</dd></div>'
            '<div><dt>Venue</dt><dd>%s</dd></div><div><dt>Pax</dt><dd class="num">%s</dd></div></dl>'
            '<h4 class="ol-sec">Menu</h4><p class="field__hint">As agreed in the contract and the BEO – package, courses, live counters and extras (Menus &amp; extras tab). Changes after the BEO is issued go through a change notice.</p>'
            '<h4 class="ol-sec">Payment</h4><dl class="ev-sum"><div><dt>Value incl. GST</dt><dd class="num">%s</dd></div><div><dt>Advance received</dt><dd class="num">%s</dd></div><div><dt>Balance</dt><dd class="num">%s</dd></div></dl>'
            '<h4 class="ol-sec">Bank details</h4><p class="field__hint">%s (hotel account of Front Desk Setup, FDS-11)</p>'
            % (fp, ev, client, dates, venues, pax, val, adv, bal, BANK))
    m_view = modal('fp-view-' + ref, 'Function Prospects – ' + fp, 'The prospects sheet as the client receives it.', summ,
                   foot='<a class="btn" href="#main">Close</a><a class="btn" href="#fp-edit-%s">Edit</a><a class="btn btn--primary" href="#fp-send-%s">Send</a>' % (ref, ref), size='modal--lg', code='BQ-P05', close='#main')
    ed_fields = (field('Event', 'fp-e-' + ref, 'event', value=ev.replace('&amp;', '&'), fw='l') + field('Date and time', 'fp-d-' + ref, 'when', value=dates, fw='s') +
                 field('Venue', 'fp-v-' + ref, 'venue', value=venues, fw='s') + field('Pax', 'fp-p-' + ref, 'pax', value=pax, fw='x') +
                 field('Menu', 'fp-m-' + ref, 'menu', 'textarea', fw='l', value='Package and courses as in the contract; live counters and extras as in the BEO.') +
                 field('Advance received', 'fp-a-' + ref, 'advance', value=adv, fw='s') + field('Balance', 'fp-b-' + ref, 'balance', value=bal, fw='s') +
                 field('Bank details', 'fp-k-' + ref, 'bank', value=BANK, fw='l', hint='Hotel account – maintained in Front Desk Setup (FDS-11)'))
    m_edit = modal('fp-edit-' + ref, ('Edit ' if definite else 'Create ') + 'Function Prospects – ' + fp, 'Save keeps it in the event; Send mails it to the client with the bank details.',
                   '<div class="s-grid2">%s</div>' % ed_fields,
                   foot='<a class="btn" href="#main">Cancel</a><a class="btn" href="#flow-done">Save</a><a class="btn btn--primary" href="#fp-send-%s">Save and send</a>' % ref, size='modal--lg', code='BQ-P05', close='#main')
    m_send = modal('fp-send-' + ref, 'Send ' + fp, 'The prospects sheet goes by e-mail (PDF) and, if the client agrees, by WhatsApp.',
                   field('To', 'fp-t-' + ref, 'to', 'email', value='events@client.example', fw='l') + field('Message', 'fp-x-' + ref, 'msg', 'textarea', fw='l', value='Dear client, please find the Function Prospects for %s with the menu, payment schedule and our bank details.' % ev.replace('&amp;', '&')),
                   foot='<a class="btn" href="#main">Cancel</a><a class="btn btn--primary" href="#flow-done">%sSend</a>' % svg('send', 14), size='modal--sm', code='BQ-P05', close='#main')
    m_kot = modal('fp-kot-' + ref, 'Banquet KOT to the kitchen', 'The menu of the FP goes to the kitchen as a banquet KOT for the production list (Kitchen Display).',
                  '<p class="field__hint">%s · %s pax · %s. The KOT appears on Banquet Production (KT-06) of the kitchen display.</p>' % (ev, pax, dates),
                  foot='<a class="btn" href="#main">Cancel</a><a class="btn btn--primary" href="#flow-done">Send KOT</a>', size='modal--sm', code='BQ-P05', close='#main')
    k = s.rfind('</main>')
    s = s[:k] + m_view + m_edit + m_send + m_kot + s[k:]
    s = ensure_flow_done(s, 'Done – written to the event log with your name and the time.')
    wr(rel, s)
    done += 1
print('FP added to', done, 'event pages')

# billing: settlement block with City Ledger
P = 'banquets-and-events/bq-08-banquet-billing/index.html'
s = rd(P)
if 'id="settle"' not in s:
    opts = ['Cash', 'Card', 'UPI', 'Bank transfer', 'Cheque', 'City Ledger – client account']
    f = (field('Event', 'st-e', 'event', 'select', ['EVT-2026-0138 Infosys – leadership conference', 'EVT-2026-0142 Kurian family get-together', 'EVT-2026-0150 Thomas–Abraham wedding dinner'], fw='l') +
         field('Balance to settle (₹)', 'st-a', 'amount', 'number', value='97645', fw='s') + field('Mode of settlement', 'st-m', 'mode', 'select', opts, fw='s') +
         field('Reference', 'st-r', 'ref', fw='s', ph='Cheque / UTR / ledger voucher'))
    sec = ('<section class="lf-card" id="settle" data-code="BQ-08-settle"><h3 class="lf-card__t">%sSettlement <small>settle the balance of an event</small></h3><div class="s-grid2">%s</div>'
           '<p class="field__hint">City Ledger – the balance is posted to the client’s account in the City Ledger (FN-02) and settled later; only for companies with an approved credit limit.</p>'
           '<div class="la-add__a"><a class="btn btn--primary" href="#flow-done">Settle</a></div></section>' % (svg('banknote', 16), f))
    k = s.find('</main>')
    j = s.rfind('</div>', 0, k)
    k2 = s.find('<div class="fd-toast"')
    k = k2 if k2 > 0 else k
    s = s[:k] + sec + '\n          ' + s[k:]
    wr(P, ensure_flow_done(s))
print('billing settlement ok')
