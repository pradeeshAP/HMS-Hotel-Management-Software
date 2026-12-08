"""SL-02 (client notes 35-38): contract rates created from a sales visit can be sent to the company / agent, and are
bookable from a date (next day by default) with their own rate code."""
import re
from cr import *

f = 'sales/sl-02-corporate-and-agent-rates/index.html'
s = rd(f)
if 'id="SL-02-send"' not in s:
    s = s.replace('<a class="btn btn--xs" href="#SL-02-new">Copy</a></td>', '<a class="btn btn--xs" href="#SL-02-new">Copy</a> <a class="btn btn--xs" href="#SL-02-send">Send</a></td>')
    extra = ('<div class="field" data-fw="s"><label class="field__label" for="sl02-book">Bookable from</label><input class="field__input num" id="sl02-book" type="date" value="2026-10-23">'
             '<span class="field__hint">Next day by default – from then the account books with this rate code (RS-05)</span></div>'
             + sel('sl02-src', 'Created from', ['Sales visit (DSR)', 'Rate request / RFP', 'Contract renewal', 'Manual'], 'Sales visit (DSR)', 'Links the plan to the visit in the Daily Sales Report (SL-03)', fw='m')
             + sw('sl02-lra', 'Last room availability', True))
    s = once(s, '<div class="field" data-fw="s"><label class="field__label" for="sl02-to">Valid to</label><input class="field__input num" id="sl02-to" type="date" value="2027-03-31"></div>',
             '<div class="field" data-fw="s"><label class="field__label" for="sl02-to">Valid to</label><input class="field__input num" id="sl02-to" type="date" value="2027-03-31"></div>' + extra, 'valid to')
    s = s.replace('<a class="btn btn--primary" href="#flow-done">Save rate plan</a>',
                  '<a class="btn" href="#flow-done">Save rate plan</a><a class="btn btn--primary" href="#SL-02-send">' + ic('send') + 'Save and send</a>', 1)
    body = ('<div class="s-grid2">'
            + sel('sl02s-plan', 'Rate plan', ['CORP-MSE · Corporate rate – Kochi', 'CORP-IT · IT parks rate', 'CORP-PHA · Pharma and logistics', 'AGT-NET · Agent net rate', 'AGT-DMC · DMC series rate'], 'CORP-MSE · Corporate rate – Kochi', req=True)
            + sel('sl02s-acc', 'Send to account', ['MSE · Malabar Spice Exports Pvt Ltd', 'CMS · Cochin Marine Services Ltd', 'PIS · Periyar Infotech Solutions', 'KTT · Kerala Trails Travel Co', 'GPD · Global Pathways DMC'], 'PIS · Periyar Infotech Solutions', req=True)
            + inp('sl02s-to', 'Email', 'ramesh.pillai@periyarinfotech.example', 'email', 'Contact of the account (SL-01)', req=True)
            + inp('sl02s-wa', 'WhatsApp', '+91 98470 22311', 'tel', fw='m')
            + checks('Send by', 'sl02s-ch', ['Email with the rate letter (PDF)', 'WhatsApp with the rate letter (PDF)'], ['Email with the rate letter (PDF)'])
            + area('sl02s-msg', 'Message', 'Dear Ramesh,\n\nPlease find attached our contract rates for your company. Quote the rate code on the letter when you book; it works from 23-10-2026.\n\nWarm regards,\nDevika Jacob, Sales executive', 5)
            + '</div>')
    m = modal('SL-02-send', 'Send the contract rate', 'The rate letter (PDF) goes to the company or agent; the sending is logged on the account.', body,
              btn('Cancel', '#') + btn('Preview letter', '/sales/sl-o01-daily-sales-report-pdf/#rate-letter', icon='eye', leads='SL-O01') + btn('Send', '#flow-done', True, 'send'), '', 'SL-02b')
    s = insert_before(s, '<div class="modal modal--sm" id="flow-done"', m)
    s = s.replace('One plan can serve many accounts.', 'One plan can serve many accounts. Plans made from a sales visit (Daily Sales Report, SL-03) can be sent to the company or agent with Send.')
    wr(f, s)
print('ok', s.count('#SL-02-send'))
