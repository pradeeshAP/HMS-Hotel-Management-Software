"""Round 2026-11-14 C: guest email is mandatory; the booking confirmation always goes by email
with the booking number and the hotel bank account (FDS-11) for the advance."""
import re
BANK = 'HDFC Bank, Willingdon Island branch · A/c 5020 0012 3456 78 · IFSC HDFC0000123'

# ---------- RS-11 Confirmation & Voucher ----------
p = 'reservation/rs-11-confirmation-and-voucher/index.html'
s = open(p, encoding='utf-8').read()
if 'data-flow="rs11-bank"' not in s:
    s, n1 = re.subn(r'<input class="check__input" type="checkbox">(\s*<span class="check__box">\s*</span>Guest – Email \(([^)]*)\))</label>',
                    r'<input class="check__input" type="checkbox" checked disabled>\1 · always sent</label>', s)
    s = s.replace('<option selected>Booking confirmation – WhatsApp</option>', '<option>Booking confirmation – WhatsApp</option>')
    s = s.replace('<option>Booking confirmation – Email</option>', '<option selected>Booking confirmation – Email</option>')
    def conf(m):
        sec = m.group(0)
        fm = re.search(r'<dt>Booking</dt>\s*<dd>([^<]+)</dd>', sec)
        if not fm or '<dt>Balance</dt>' not in sec:
            print('skipped a confirmation panel'); return sec
        fk = fm.group(1).strip()
        sec = sec.replace('<h3 class="s-card-title">Booking confirmation</h3>',
                          f'<h3 class="s-card-title">Booking confirmation</h3>\n                          <p class="field__hint" data-flow="rs11-subject">Email subject: Booking confirmation {fk} · The Aviv Kochi</p>', 1)
        i = sec.index('<dt>Balance</dt>')
        j = sec.index('</dl>', i) + len('</dl>')
        bank = (f'\n                          <dl class="s-kv" data-flow="rs11-bank"><dt>Confirmation no.</dt><dd><b>{fk}</b></dd>'
                f'<dt>Pay the advance to</dt><dd>{BANK} · quote {fk} as the reference '
                f'<a class="field__hint" href="/front-desk-setup/fds-11-invoice-credit-note-settings/" data-leads-to="FDS-11">(set in FDS-11)</a></dd></dl>')
        return sec[:j] + bank + sec[j:]
    s, n2 = re.subn(r'<section class="stabs__panel" data-code="RS-O02".*?</section>', conf, s, flags=re.S)
    open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('RS-11 email always:', n1, 'confirmations with bank + number:', n2)

# ---------- RS-05 New reservation (17 copies) ----------
p = 'reservation/rs-05-new-reservation/index.html'
s = open(p, encoding='utf-8').read()
s, a = re.subn(r'<label class="field__label" for="(f\d+)">Email</label>(\s*)<input class="field__input" id="\1" type="(?:email|text)" value="([^"]*)">',
               r'<label class="field__label" for="\1">Email <span class="field__req">*</span></label>\2<input class="field__input" id="\1" type="email" value="\3" required autocomplete="email">'
               r'\2<span class="field__hint">The booking confirmation is emailed here</span>', s)
s, b = re.subn(r'<input class="check__input" type="checkbox" checked><span class="check__box"></span>Email</label>',
               '<input class="check__input" type="checkbox" checked disabled><span class="check__box"></span>Email · always</label>', s)
s = s.replace('<option selected>Booking confirmation – WhatsApp</option>', '<option>Booking confirmation – WhatsApp</option>')
s, c = re.subn(r'<option>Booking confirmation – Email</option>', '<option selected>Booking confirmation – Email</option>', s)
s = s.replace('Messages go from the hotel business WhatsApp number and email address, never a staff phone.',
              'The confirmation always goes to the guest email with the booking number and the hotel bank account for the advance; WhatsApp and SMS are extra. Messages go from the hotel business number and email address, never a staff phone.')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('RS-05 email fields required:', a, 'email always:', b, 'template Email:', c)
