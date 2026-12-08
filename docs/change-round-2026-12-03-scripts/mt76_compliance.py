"""Item 76 – Statutory compliance register: option for adding MC (Municipal Corporation) licences and the contractor.
MTS-11 Compliance Items: Contractor field (vendors of MTS-10 / in-house) in the Add form and a Contractor column;
two Kochi Municipal Corporation licences (CMP-12 D&O trade licence, CMP-13 health licence).
MT-11 register: Contractor column, the two MC licences with Renew / Upload, Authority filter "Municipal Corporation",
header "Add item" pop-up (type MC licence / contractor certificate / other, authority, contractor, licence no., dates, document).
Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

SVG = '<svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#%s"/></svg>'
VENDORS = ['In-house', 'V-2020 · Daikin Airconditioning India', 'V-2011 · Kone Elevator India', 'V-2014 · Sree Gokulam Power Systems',
           'V-2022 · Kerala Fire Protection Services', 'V-2031 · PCI Pest Control', 'V-2035 · Aqua Enviro Solutions',
           'V-2040 · Hotel Kitchen Systems Kochi', 'V-2044 · SecureVision Kochi', 'V-2052 · Legal & Licence Consultants Kochi']
CON = {'01': 'Kerala Fire Protection Services', '02': 'Kone Elevator India', '03': 'Sree Gokulam Power Systems',
       '04': 'Aqua Enviro Solutions', '05': 'Aqua Enviro Solutions', '06': 'Aqua Enviro Solutions', '07': 'In-house (sampling)',
       '08': 'In-house – Security', '09': 'Kerala Fire Protection Services', '10': 'In-house', '11': 'PCI Pest Control',
       '12': 'Legal &amp; Licence Consultants Kochi', '13': 'Legal &amp; Licence Consultants Kochi'}
MC = 'Kochi Municipal Corporation (MC)'
NEW = [('12', 'D&amp;O and trade licence', 'Yearly · valid to 31 Mar 2027', '31 Mar 2027', 'valid', '1 Apr 2026', '2028-03-31', '31 Mar 2028', 'Sunita Ranjan'),
       ('13', 'Health licence – eating house', 'Yearly · valid to 31 Mar 2027', '31 Mar 2027', 'valid', '1 Apr 2026', '2028-03-31', '31 Mar 2028', 'Executive Chef')]

# ---------------------------------------------------------------- MTS-11
P = 'engineering-setup/mts-11-compliance-items/index.html'
s = rd(P)
if 'name="contractor"' not in s:
    s = s.replace('<div class="s-grid2 la-cols la-cols--5"><div class="field"><label class="field__label" for="cp-i">Item',
                  '<div class="s-grid2 la-cols la-cols--6"><div class="field"><label class="field__label" for="cp-i">Item', 1)
    s = s.replace('<input class="field__input" id="cp-a" name="authority" type="text" value="" required maxlength="60"></div>',
                  '<input class="field__input" id="cp-a" name="authority" type="text" value="" required maxlength="60" list="cp-auth"><datalist id="cp-auth"><option value="' + MC + '"><option value="Kerala Fire &amp; Rescue Services"><option value="Electrical Inspectorate, Kerala"><option value="Kerala State Pollution Control Board"><option value="FSSAI"><option value="Legal Metrology Department, Kerala"></datalist><span class="field__hint">e.g. ' + MC + '</span></div>'
                  '\n              <div class="field"><label class="field__label" for="cp-c">Contractor</label><div class="field__wrap"><select class="field__input field__input--select" id="cp-c" name="contractor">'
                  + ''.join('<option>%s</option>' % v.replace('&', '&amp;') for v in VENDORS) + '</select>' + SVG % 'chevron-down' + '</div><span class="field__hint">Vendors of Contractors &amp; AMC (MTS-10)</span></div>', 1)
    s = s.replace('<th scope="col">Authority</th><th scope="col">Frequency / validity</th>', '<th scope="col">Authority</th><th scope="col">Contractor</th><th scope="col">Frequency / validity</th>', 1)
    def con(m):
        return m.group(0) + '<td class="dt__td" data-label="Contractor" data-w2>%s</td>' % CON.get(m.group(1), 'In-house')
    s = re.sub(r'<span class="fd-sub">CMP-(\d\d)</span></td><td class="dt__td" data-label="Authority"[^>]*>[^<]*</td>', con, s)
    # two MC rows cloned from CMP-01
    a = s.find('<tr><td class="dt__td nw" data-label="Item" data-w2 data-t><strong>Fire NOC</strong>')
    b = s.find('</tr>', a) + 5
    row = s[a:b]
    add = ''
    for n, name, freq, *_r, owner in NEW:
        r = row.replace('Fire NOC', name).replace('CMP-01', 'CMP-' + n).replace('Kerala Fire &amp; Rescue Services', MC)
        r = r.replace(CON['01'], CON[n]).replace('Yearly · valid to 31 Mar 2027', freq)
        r = r.replace('<option selected>Rajeev Krishnan</option>', '<option>Rajeev Krishnan</option>').replace('<option>%s</option>' % owner, '<option selected>%s</option>' % owner)
        add += r
    k = s.find('</tbody>', b)
    s = s[:k] + add + s[k:]
    s = s.replace('Statutory licences, tests and certificates.', 'Statutory licences, tests and certificates – including the Municipal Corporation (MC) licences – with the contractor who handles each.', 1)
    wr(P, s); print('MTS-11 contractor + MC licences')

# ---------------------------------------------------------------- MT-11
D = 'engineering-and-maintenance/mt-11-statutory-compliance-register/'
P = D + 'index.html'
s = rd(P)
if 'id="cr-cmp-12"' not in s:
    s = s.replace('<option>FSSAI</option></select>', '<option>FSSAI</option><option>Municipal Corporation</option></select>', 1)
    s = s.replace('<th scope="col">Authority</th><th scope="col">Valid until / next due</th>', '<th scope="col">Authority · contractor</th><th scope="col">Valid until / next due</th>', 1)
    def con(m):
        return m.group(0)[:-5] + '<span class="fd-sub">Contractor: %s</span></td>' % CON.get(m.group(1), 'In-house')
    s = re.sub(r'<tr id="cr-cmp-(\d\d)">(?:(?!</tr>).)*?<td class="dt__td" data-label="Authority"[^>]*>[^<]*</td>', con, s, flags=re.S)
    # clone everything of CMP-01
    a = s.find('<tr id="cr-cmp-01">'); b = s.find('</tr>', a) + 5; row = s[a:b]
    ma = s.find('<div class="modal modal--sm" id="rn-cmp-01"'); mb = s.find('<div class="modal', ma + 10); modal = s[ma:mb]
    ta = s.find('<div class="fd-toast" id="t-rn-cmp-01"'); tb = s.find('<div class="fd-toast" id="t-rn-cmp-02"'); toasts = s[ta:tb]
    rows = mods = tsts = mks = ''
    for n, name, freq, valid, st, last, newiso, newtxt, owner in NEW:
        def rep(x):
            x = x.replace('cmp-01', 'cmp-' + n).replace('CMP-01', 'CMP-' + n).replace('Fire NOC', name)
            return x.replace('Kerala Fire &amp; Rescue Services', MC).replace('Contractor: ' + CON['01'], 'Contractor: ' + CON[n])
        r = rep(row).replace('Rajeev Krishnan', owner).replace('1 Apr 2026', last).replace('30 Mar 2028', newtxt)
        rows += r
        mods += rep(modal).replace('value="2028-03-30"', 'value="%s"' % newiso)
        tsts += rep(toasts)
        mks += '<i class="pm" id="renewed-cmp-%s"></i><i class="pm" id="up-cmp-%s"></i>' % (n, n)
    k = s.find('</tbody>', b); s = s[:k] + rows + s[k:]
    k = s.find('<div class="modal modal--sm" id="rn-cmp-01"'); s = s[:k] + mods + s[k:]
    k = s.find('<div class="fd-toast" id="t-rn-cmp-01"'); s = s[:k] + tsts + s[k:]
    s = s.replace('<i class="pm" id="renewed-cmp-01"></i>', mks + '<i class="pm" id="renewed-cmp-01"></i>', 1)
    s = re.sub(r'<b class="num">11</b>items', '<b class="num">13</b>items', s, 1)
    # Add item pop-up
    s = s.replace('<div class="page-header__actions"><a class="btn" href="/engineering-and-maintenance/mt-r09-compliance-status/"',
                  '<div class="page-header__actions"><a class="btn btn--primary" href="#mt11-add" data-leads-to="MT-P11A">' + SVG % 'plus' + 'Add item</a><a class="btn" href="/engineering-and-maintenance/mt-r09-compliance-status/"', 1)
    m = ('<div class="modal" id="mt11-add" data-code="MT-P11A" role="dialog" aria-modal="true" aria-labelledby="mt11-add-t"><a class="modal__backdrop" href="#main" aria-label="Close without saving" tabindex="-1"></a>'
         '<form class="modal__box" action="#t-mt11-added" method="get"><div class="modal__head"><div><h2 class="modal__title" id="mt11-add-t">Add compliance item <span class="code-chip">MT-P11A</span></h2>'
         '<p class="modal__desc">A licence of the Municipal Corporation (MC), a contractor certificate or another statutory item. It is added to Compliance Items (MTS-11) and reminders start 60, 30 and 7 days before it ends.</p></div>'
         '<a class="modal__close" href="#main" aria-label="Close">' + SVG % 'x' + '</a></div><div class="modal__body"><div class="s-grid2">'
         '<fieldset class="field fd-fieldset field--wide"><legend class="field__label">Type <span class="field__req">*</span></legend><div class="row fd-multi">'
         '<label class="check check--radio"><input class="check__input" type="radio" name="kind" value="MC" checked required><span class="check__box"></span>Municipal Corporation (MC) licence</label>'
         '<label class="check check--radio"><input class="check__input" type="radio" name="kind" value="Contractor" required><span class="check__box"></span>Contractor certificate / licence</label>'
         '<label class="check check--radio"><input class="check__input" type="radio" name="kind" value="Other" required><span class="check__box"></span>Other statutory item</label></div></fieldset>'
         '<div class="field" data-fw="l"><label class="field__label" for="ca-i">Item <span class="field__req">*</span></label><input class="field__input" id="ca-i" name="item" type="text" required maxlength="60" placeholder="e.g. Signboard licence"></div>'
         '<div class="field" data-fw="l"><label class="field__label" for="ca-a">Authority <span class="field__req">*</span></label><input class="field__input" id="ca-a" name="authority" type="text" required maxlength="60" value="' + MC + '"></div>'
         '<div class="field" data-fw="l"><label class="field__label" for="ca-c">Contractor</label><div class="field__wrap"><select class="field__input field__input--select" id="ca-c" name="contractor">' + ''.join('<option>%s</option>' % v.replace('&', '&amp;') for v in VENDORS) + '</select>' + SVG % 'chevron-down' + '</div><span class="field__hint">Vendors of Contractors &amp; AMC (MTS-10)</span></div>'
         '<div class="field" data-fw="m"><label class="field__label" for="ca-n">Licence / certificate no.</label><input class="field__input" id="ca-n" name="licence_no" type="text" maxlength="30"></div>'
         '<div class="field" data-fw="s"><label class="field__label" for="ca-f">Valid from</label><input class="field__input" id="ca-f" name="from" type="date"></div>'
         '<div class="field" data-fw="s"><label class="field__label" for="ca-u">Valid until <span class="field__req">*</span></label><input class="field__input" id="ca-u" name="until" type="date" required></div>'
         '<div class="field" data-fw="m"><label class="field__label" for="ca-o">Owner <span class="field__req">*</span></label><div class="field__wrap"><select class="field__input field__input--select" id="ca-o" name="owner" required><option>Rajeev Krishnan</option><option>Anil Dev – Security</option><option>Executive Chef</option><option>Sunita Ranjan</option></select>' + SVG % 'chevron-down' + '</div></div>'
         '<div class="field" data-fw="l"><label class="field__label" for="ca-d">Document</label><input class="field__input" id="ca-d" name="document" type="file" accept=".pdf,image/*"></div>'
         '</div></div><div class="modal__foot"><a class="btn" href="#main">Cancel</a><button class="btn btn--primary" type="submit">Add item</button></div></form></div>'
         '<div class="fd-toast" id="t-mt11-added" role="status" aria-live="polite">' + SVG % 'check-circle' + '<div class="fd-toast__text">Compliance item added<small>Saved in Compliance Items (MTS-11) with its contractor; reminders go to the owner and the GM.</small></div><a class="fd-toast__x" href="#main" aria-label="Dismiss">' + SVG % 'x' + '</a></div>')
    k = s.find('</main>'); s = s[:k] + m + s[k:]
    wr(P, s); print('MT-11 contractor, MC rows, add item')
    css = D + 'mt-11-statutory-compliance-register.css'
    c = rd(css)
    if 'cmp-12' not in c:
        lines = [l for l in c.split('\n') if 'cmp-01' in l]
        c += '\n/* item 76: MC licences */\n' + '\n'.join(l.replace('cmp-01', 'cmp-' + n) for n in ('12', '13') for l in lines) + \
             '\n#t-mt11-added { display: none; }\n#t-mt11-added:target { display: flex; animation: av-rise 320ms var(--ease); }\n'
        wr(css, c); print('css', len(lines))
