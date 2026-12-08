"""Lost & Found items 51, 52, 53, 54, 58 (screens LF-08, LF-R04, LF-R05 are retired in retire_batch2.py).
51  FD-23: Report lost item (FD-P42) from the front office + "Lost reports and possible matches" with the suggested found items.
52  LF-02 found item entry: no Linked stay.
53  LF-P04 disposal: Finder dropdown shown for "Give to finder"; rule 3 months (LFS-04 setting).
54  no valuables safe log – storage only, with the exact place where the item is kept (LF-P01, FD-P40).
58  FD-23 (Guest Relations): record a guest complaint about a lost item (FD-11 complaint form).
Idempotent."""
import os, re, sys, glob
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import ROOT, rd, wr, span

SVG = '<svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#%s"/></svg>'

# ---------------------------------------------------------------- 52 linked stay
P = 'lost-and-found/lf-02-found-items-register/index.html'
s = rd(P); o = s
m = re.search(r'<div class="field field--ro lf-stay">', s)
if m:
    a, b = span(s, m.start(), 'div'); s = s[:a] + s[b:]
# 54 exact place where it is stored
if 'name="stored_at"' not in s:
    m = re.search(r'<div class="field "><label class="field__label" for="p01-l">Storage location', s)
    a, b = span(s, m.start(), 'div')
    s = s[:b] + ('<div class="field "><label class="field__label" for="p01-sa">Kept at <span class="field__req" title="Required">*</span></label>'
                 '<input class="field__input" id="p01-sa" name="stored_at" type="text" required maxlength="60" placeholder="e.g. safe drawer 2, shelf B, bin Oct">'
                 '<span class="field__hint">Exact place inside the storage location – shown on the tag and in the register</span></div>') + s[b:]
s = s.replace('the Executive Housekeeper and security are alerted and a safe log entry is needed.', 'the Executive Housekeeper and security are alerted; record where the item is kept.')
if s != o:
    wr(P, s); print('LF-02 linked stay left', s.count('Linked stay'), '| kept at', s.count('name="stored_at"'))

# ---------------------------------------------------------------- 54 safe log wording everywhere in L&F
for P in glob.glob(os.path.join(ROOT, 'lost-and-found', '*', '*.html')) + glob.glob(os.path.join(ROOT, 'lost-and-found-setup', '*', '*.html')) + [os.path.join(ROOT, 'front-desk', 'fd-23-lost-found', 'index.html')]:
    rel = os.path.relpath(P, ROOT).replace(os.sep, '/')
    if any(x in rel for x in ('lf-08-', 'lf-r04-', 'lf-r05-')):
        continue
    s = rd(rel); o = s
    s = re.sub(r' · <a class="fd-link" href="/lost-and-found/lf-08-valuables-safe-log/#lf-p07"[^>]*>Safe access entry</a>', '', s)
    s = re.sub(r'<p class="ln-k">Safe log: <a class="fd-link" href="/lost-and-found/lf-08-valuables-safe-log/[^"]*"[^>]*>.*?</a>[^<]*</p>', '', s, flags=re.S)
    s = s.replace(' · safe log SL-2026-0050', '').replace(' · safe log</small>', '</small>')
    s = s.replace('with a witness and a safe log entry (BR-02)', 'with a witness, and the place where each is kept is recorded (BR-02)')
    s = s.replace('full register, matching, storage, disposal and the valuables safe log.', 'full register, matching, storage and disposal.')
    s = re.sub(r'<tr><td class="dt__td" data-label="List" data-w2 data-t>Safe log purpose</td>.*?</tr>', '', s, flags=re.S)
    s = re.sub(r'<a class="btn" href="/lost-and-found/lf-08-valuables-safe-log/" data-leads-to="LF-08">(?:<svg.*?</svg>)?Safe log</a>', '', s, flags=re.S)
    if s != o:
        wr(rel, s); print('safe log wording', rel.split('/')[1][:6])

# ---------------------------------------------------------------- 53 finder
P = 'lost-and-found/lf-07-disposal/index.html'
s = rd(P); o = s
if 'name="finder"' not in s:
    m = re.search(r'<div class="field "><label class="field__label" for="p04-r">Recipient</label>', s)
    a, b = span(s, m.start(), 'div')
    s = s[:b] + ('<div class="field lf-finder"><label class="field__label" for="p04-f">Finder <span class="field__req" title="Required">*</span></label><div class="field__wrap">'
                 '<select class="field__input field__input--select" id="p04-f" name="finder"><option value="" disabled selected>Choose the finder</option>'
                 '<option>Latha K – Room attendant (found LF-2026-0061)</option><option>Biju K – Fitness attendant</option><option>Anil Dev – Security</option><option>Remya K – Room attendant</option><option>Restaurant captain – Travancore Restaurant</option></select></div>'
                 '<span class="field__hint">Shown for Give to finder – the finder recorded on the item comes first. Rule: an item nobody claims within 3 months is given to the finder (Lost &amp; Found Setup LFS-04).</span></div>') + s[b:]
    c = rd('lost-and-found/lf-07-disposal/lf-07-disposal.css')
    if '.lf-finder' not in c:
        c += ('\n/* 2026-12-06 – finder only for Give to finder */\n.lf-finder{display:none}\n'
              'form:has(#p04-m option[value="Give to finder"]:checked) .lf-finder{display:grid}\n')
        wr('lost-and-found/lf-07-disposal/lf-07-disposal.css', c)
if s != o:
    wr(P, s); print('LF-07 finder added')

P = 'lost-and-found-setup/lfs-04-disposal-methods-and-recipients/index.html'
s = rd(P); o = s
if 'name="finder_months"' not in s:
    k = s.find('To confirm with the GM')
    k = s.rfind('<', 0, k)
    k = s.rfind('<p', 0, k + 1) if s[k:k + 2] != '<p' else k
    box = ('<div class="la-card lfs-finder" data-code="LFS-04-finder"><h3 class="la-card__t">Give to finder <small>normal rule</small></h3><div class="s-grid2">'
           '<div class="field" data-fw="s"><label class="field__label" for="lfs4-fm">Unclaimed for (months) <span class="field__req">*</span></label><input class="field__input num" id="lfs4-fm" name="finder_months" type="number" min="1" max="12" value="3" required>'
           '<span class="field__hint">After this the item can go to the person who found it</span></div>'
           '<div class="field" data-fw="m"><label class="field__label" for="lfs4-fx">Never to the finder</label><input class="field__input" id="lfs4-fx" name="finder_excluded" type="text" value="Cash, Jewellery, Passport / ID, Mobile phone, Medicines">'
           '<span class="field__hint">These categories follow their own method (police, embassy, destroy)</span></div></div></div>')
    s = s[:k] + box + s[k:]
    s = s.replace('<td class="dt__td" data-label="Method" data-w2 data-t>Give to finder</td>', '<td class="dt__td" data-label="Method" data-w2 data-t>Give to finder<span class="fd-sub">after 3 months unclaimed</span></td>')
if s != o:
    wr(P, s); print('LFS-04 finder rule added')

# ---------------------------------------------------------------- FD-P40 kept at (54)
P = 'front-desk/fd-23-lost-found/index.html'
s = rd(P); o = s
if 'name="stored_at"' not in s:
    i = s.find('id="FD-P40"')
    m = re.search(r'<div class="field[^"]*"[^>]*>\s*<label class="field__label" for="[^"]*">\s*Storage', s[i:])
    if m:
        a, b = span(s, i + m.start(), 'div')
        s = s[:b] + ('<div class="field"><label class="field__label" for="p40-sa">Kept at</label><input class="field__input" id="p40-sa" name="stored_at" type="text" maxlength="60" placeholder="e.g. safe drawer 2, shelf B">'
                     '<span class="field__hint">Exact place inside the storage location</span></div>') + s[b:]

# ---------------------------------------------------------------- 51 + 58 FD-23 lost reports, matches, complaint
if 'id="FD-P42"' not in s:
    s = re.sub(r'(<div class="page-header__actions">\s*)(<a class="btn btn--primary" href="#FD-P40">)',
               r'\1<a class="btn" href="/front-desk/fd-11-requests-complaints/#FD-P20-new" data-leads-to="FD-P20">' + SVG.replace('%s', 'alert') + 'Record complaint</a>'
               r'<a class="btn" href="#FD-P42" data-leads-to="FD-P42">' + SVG.replace('%s', 'search') + r'Report lost item</a>\2', s, count=1)
    REP = [('LR-2026-0030', 'Mr Ethan Anderson · FK10001', 'Prescription glasses, black frame, in a grey case', 'Room 108 · 20 Oct', 'LF-2026-0105', 'Prescription spectacles, black frame · Housekeeping store', '94 %'),
           ('LR-2026-0028', 'Mr Sanjay Joseph · FK10018', 'Black leather wallet with cash and cards', 'Room 411 · 21 Oct morning', 'LF-2026-0107', 'Black leather wallet (Hidesign) · Front office safe', '96 %'),
           ('LR-2026-0026', 'Ms Divya Thomas · FK10155', 'Blood-pressure tablets (Telmisartan strip)', 'Room 512 · 20 Oct', 'LF-2026-0110', 'Medicine strips in a pharmacy cover · Housekeeping store', '88 %'),
           ('LR-2026-0029', 'Mrs Isha Neil · FK10123', 'Silver jhumka earring, one piece', 'Pool area · 21 Oct afternoon', '', '', '')]
    trs = ''
    for no, g, item, where, lf, lfd, sc in REP:
        if lf:
            match = '<strong>%s</strong> · %s<span class="fd-sub">%s match – description, place and day agree</span>' % (lf, lfd, sc)
            act = ('<a class="btn btn--sm btn--primary" href="/lost-and-found/lf-05-matching/" data-leads-to="LF-05">Confirm match</a> '
                   '<a class="btn btn--sm" href="#FD-P41-%s" data-leads-to="FD-P41">Return</a>' % lf) if lf != 'LF-2026-0105' else (
                   '<a class="btn btn--sm btn--primary" href="/lost-and-found/lf-05-matching/" data-leads-to="LF-05">Confirm match</a> <a class="btn btn--sm" href="#FD-P41" data-leads-to="FD-P41">Return</a>')
        else:
            match = '<span class="fd-muted">No found item matches yet</span><span class="fd-sub">checked again whenever a found item is saved (LF-X01)</span>'
            act = '<a class="btn btn--sm" href="/lost-and-found/lf-04-lost-reports/#lr-0029" data-leads-to="LF-04">Open report</a>'
        trs += ('<tr><td class="dt__td" data-label="Report" data-t><strong>%s</strong><span class="fd-sub">%s</span></td><td class="dt__td" data-label="Lost item">%s<span class="fd-sub">%s</span></td>'
                '<td class="dt__td" data-label="Possible match">%s</td><td class="dt__td" data-a>%s</td></tr>') % (no, g, item, where, match, act)
    sec = ('<section class="card fd23-lost" id="fd23-lost" data-code="FD-23-lost" aria-labelledby="fd23-lost-t"><div class="fd-cardhead"><h2 class="s-card-title" id="fd23-lost-t">Lost reports and possible matches</h2>'
           '<a class="btn btn--sm" href="#FD-P42">' + SVG % 'plus' + 'Report lost item</a></div>'
           '<p class="field__hint">When a guest reports a lost item, write what it looks like – a found item with a matching description, place and day is shown here at once.</p>'
           '<div class="s-scroll"><table class="dt__table dt--hug" data-mc><caption class="sr-only">Open lost reports</caption><thead><tr><th scope="col">Report</th><th scope="col">Lost item</th><th scope="col">Possible match</th><th scope="col"><span class="sr-only">Actions</span></th></tr></thead><tbody>'
           + trs + '</tbody></table></div></section>')
    k = s.find('<section class="st-tiles"')
    k2 = s.find('</section>', k) + len('</section>')
    s = s[:k2] + sec + s[k2:]
    s = re.sub(r'(<span class="st-tile__l">Reported lost</span>\s*<span class="st-tile__v">\s*<b class="st-tile__n">)2(</b>\s*<small class="st-tile__u">)1 possible match', r'\g<1>4\g<2>3 possible matches', s)
    cats = re.findall(r'<option value="([^"]+)">\1</option>', rd('lost-and-found/lf-02-found-items-register/index.html')[rd('lost-and-found/lf-02-found-items-register/index.html').find('id="p01-c"'):][:3000])
    modal = ('<div class="modal modal--lg" id="FD-P42" data-code="FD-P42" role="dialog" aria-modal="true" aria-labelledby="FD-P42-t"><a class="modal__backdrop" href="#main" aria-label="Close without saving" tabindex="-1"></a>'
             '<form class="modal__box" action="#fd-lost-saved" method="get"><div class="modal__head"><div><h2 class="modal__title" id="FD-P42-t">Report lost item <span class="code-chip">FD-P42</span></h2>'
             '<p class="modal__desc">The guest tells what was lost – it is saved as a lost report (LR-2026-0031) in the Lost &amp; Found register and compared with every found item.</p></div>'
             '<a class="modal__close" href="#main" aria-label="Close">' + SVG % 'x' + '</a></div><div class="modal__body"><div class="s-grid2">'
             '<div class="field" data-fw="m"><label class="field__label" for="p42-g">Guest <span class="field__req">*</span></label><input class="field__input" id="p42-g" name="guest" required placeholder="Name, room or booking no."></div>'
             '<div class="field" data-fw="m"><label class="field__label" for="p42-c">Contact <span class="field__req">*</span></label><input class="field__input" id="p42-c" name="contact" required placeholder="Mobile or e-mail"></div>'
             '<div class="field" data-fw="s"><label class="field__label" for="p42-h">Reported by</label><select class="field__input field__input--select" id="p42-h" name="how"><option>At the desk</option><option>Phone</option><option>Email</option><option>WhatsApp</option></select></div>'
             '<div class="field" data-fw="s"><label class="field__label" for="p42-cat">Category <span class="field__req">*</span></label><select class="field__input field__input--select" id="p42-cat" name="category" required>'
             + ''.join('<option>%s</option>' % c for c in cats) + '</select></div>'
             '<div class="field field--wide"><label class="field__label" for="p42-d">Description <span class="field__req">*</span></label><textarea class="field__input" id="p42-d" name="description" rows="2" required placeholder="Colour, brand, size, marks – e.g. black prescription glasses in a grey case"></textarea></div>'
             '<div class="field" data-fw="m"><label class="field__label" for="p42-w">Where lost</label><input class="field__input" id="p42-w" name="where" placeholder="Room, restaurant, pool, car…"></div>'
             '<div class="field" data-fw="s"><label class="field__label" for="p42-d2">When lost</label><input class="field__input" id="p42-d2" name="when" type="date" value="2026-10-22"></div>'
             '<div class="field field--wide"><label class="check"><input class="check__input" type="checkbox" name="complaint"><span class="check__box"></span>Also record a guest complaint (goes to Requests &amp; Complaints, FD-11)</label></div>'
             '</div></div><div class="modal__foot"><a class="btn" href="#main">Cancel</a><button class="btn btn--primary" type="submit">Save and find matches</button></div></form></div>'
             '<div class="fd-toast" id="fd-lost-saved" role="status" aria-live="polite"><div class="fd-toast__text">Lost report LR-2026-0031 saved<small>Matching found items are listed under Lost reports and possible matches; the guest is told when a match is confirmed.</small></div><a class="fd-toast__x" href="#main" aria-label="Dismiss">' + SVG % 'x' + '</a></div>')
    k = s.find('</main>')
    s = s[:k] + modal + s[k:]
    c = rd('front-desk/fd-23-lost-found/fd-23-lost-found.css')
    if '.fd23-lost' not in c:
        c += '\n/* 2026-12-06 – lost reports and matches */\n.fd23-lost{margin:16px 0}\n.fd23-lost .fd-cardhead{display:flex;align-items:center;justify-content:space-between;gap:12px}\n'
        wr('front-desk/fd-23-lost-found/fd-23-lost-found.css', c)
if s != o:
    wr(P, s); print('FD-23 lost reports, complaint, kept at')
