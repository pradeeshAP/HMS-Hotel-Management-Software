"""Item 75 – Add asset (MTS-P02 in MTS-06, opened from MT-07 Add asset).
* Category: all asset categories (engineering, rooms, F&B, laundry, housekeeping, IT, security, leisure, vehicles, other);
  the same list in the MT-07 category filter and the MT-12 shift log asset category.
* Location: when "Guest rooms" is chosen a Room no. field appears (CSS :has()).
* Documents upload replaced by an asset photo (image upload).
* No QR printing on save (button "Save asset").
Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

EXTRA = ['Solar plant', 'Electrical fittings', 'Plumbing fixtures', 'Furniture and fixtures', 'Soft furnishings',
         'Minibar fridge', 'Kettle / room appliance', 'Housekeeping machine', 'IT – computer / server', 'Network / Wi-Fi equipment',
         'CCTV / access control', 'Audio-visual / banquet equipment', 'Gym equipment', 'Pool equipment', 'Vehicle', 'Signage', 'Other']
P = 'engineering-setup/mts-06-assets/index.html'
s = rd(P)
if 'name="room_no"' not in s:
    # categories – the last option is Safe (selected or not)
    s = re.sub(r'(<option value="Safe"(?: selected)?>Safe</option>)(</select>)',
               lambda m: m.group(1) + ''.join('<option value="%s">%s</option>' % (c, c) for c in EXTRA) + m.group(2), s)
    # room no. after the location field of every modal
    def room(m):
        mid = m.group(1)
        return (m.group(0) + '<div class="field mts-room" data-fw="x"><label class="field__label" for="%s-rn">Room no.</label>'
                '<input class="field__input" id="%s-rn" name="room_no" type="text" maxlength="3" pattern="[1-5][0-9]{2}" inputmode="numeric" placeholder="e.g. 214">'
                '<span class="field__hint">Rooms of Reservation Setup – 101 … 517</span></div>' % (mid, mid))
    s = re.sub(r'<div class="field"><label class="field__label" for="(mts-p02[a-z0-9-]*)-l">Location.*?<span class="field__hint">Locations of MTS-05 or a guest room</span></div>', room, s, flags=re.S)
    # documents -> asset photo
    s = re.sub(r'<div class="field"><label class="field__label" for="(mts-p02[a-z0-9-]*)-doc">Documents</label><input class="field__input" id="\1-doc" type="file" name="documents" accept=".pdf,image/\*" multiple><span class="field__hint">Manual, warranty card, test certificate</span></div>',
               lambda m: '<div class="field"><label class="field__label" for="%s-doc">Asset photo</label><input class="field__input" id="%s-doc" type="file" name="photo" accept="image/*" capture="environment"><span class="field__hint">Image of the asset (JPG / PNG) – shown on the asset detail</span></div>' % (m.group(1), m.group(1)), s)
    # no QR printing
    s = s.replace('<button class="btn btn--primary" type="submit" aria-label="Save &amp; print QR">', '<button class="btn btn--primary" type="submit" aria-label="Save asset">')
    s = s.replace('Save &amp; print<span class="ph-x"> QR</span></button>', 'Save<span class="ph-x"> asset</span></button>')
    s = s.replace('Create or edit an asset – saving prints its QR label.', 'Create or edit an asset.')
    wr(P, s); print('MTS-P02 categories, room no., photo, no QR')

css = 'engineering-setup/mts-06-assets/mts-06-assets.css'
c = rd(css)
if '.mts-room' not in c:
    c += ('\n/* item 75: room no. only when the location is a guest room */\n'
          '.modal__box .mts-room { display: none; }\n'
          '.modal__box:has(select[name="location"] option[value="Guest rooms"]:checked) .mts-room { display: flex; }\n')
    wr(css, c); print('css')

for P in ['engineering-and-maintenance/mt-07-asset-register/index.html', 'engineering-and-maintenance/mt-12-engineering-shift-log/index.html']:
    s = rd(P)
    if '>Solar plant</option>' not in s:
        n0 = s
        s = re.sub(r'(<option(?: value="Safe")?(?: selected)?>Safe</option>)(</select>)',
                   lambda m: m.group(1) + ''.join(('<option value="%s">%s</option>' % (c, c)) if 'value=' in m.group(1) else '<option>%s</option>' % c for c in EXTRA) + m.group(2), s)
        if s != n0:
            wr(P, s); print('categories in', P.split('/')[1])
