"""Item 100 – Enquiry entry (BQ-P01): no rooms; several banquet halls; timing; buffet rate per head (replaces budget per head);
"Others" customisation; arrival date with time and from / to dates (no alternate date); package options 1+1, 2+2, 3+3, 4+4 with
a price per person (set up in BQS-03); extra costs added by hand; total with 18 % GST."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr
from ui import svg, field, modal, ensure_flow_done
import tbl

COMBOS = [('1+1', 'One starter + one main', 1200), ('2+2', 'Two starters + two mains', 1650), ('3+3', 'Three starters + three mains', 2100), ('4+4', 'Four starters + four mains', 2600)]
VENUES = ['Periyar Hall', 'Meenachil Hall', 'Vembanad Boardroom', 'Poolside Lawn', 'Pre-function Foyer']

# ---- setup: BQS-03 -------------------------------------------------------------------------------------
P = 'banquets-and-events-setup/bqs-03-menus-and-packages/index.html'
s = rd(P)
if 'data-code="BQS-03-combo"' not in s:
    body = ''.join('<tr><td class="dt__td" data-label="Combination" data-t><strong>%s</strong></td><td class="dt__td" data-label="Meaning">%s</td><td class="dt__td dt__td--right num" data-label="Buffet per head">₹%s</td>'
                   '<td class="dt__td" data-label="Status" data-s><span class="pill pill--ready">Active</span></td><td class="dt__td" data-a><a class="btn btn--xs" href="#bqs03-combo-edit">Edit</a></td></tr>' % (c, d, '{:,}'.format(p)) for c, d, p in COMBOS)
    card = ('<section class="lf-card" data-code="BQS-03-combo"><h3 class="lf-card__t">%sBuffet combinations – per head <small>chosen in the enquiry (BQ-P01) and the event booking</small>'
            '<a class="btn btn--xs btn--primary" href="#bqs03-combo-add" style="margin-left:auto">%sAdd combination</a></h3>'
            '<div class="s-scroll"><table class="dt__table" data-code="BQS-03-combo-t"><caption class="sr-only">Buffet combinations</caption><thead><tr><th scope="col">Combination</th><th scope="col">Meaning</th>'
            '<th scope="col" class="dt__th--right">Buffet per head</th><th scope="col">Status</th><th scope="col"><span class="sr-only">Actions</span></th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="field__hint">The rate is called “Buffet per head” (meal charges per head) in the enquiry and on the proposal; taxes are extra (18 %% GST). Changes need GM approval like any package.</p></section>' % (svg('utensils', 16), svg('plus', 14), body))
    flds = (field('Combination', 'bqc-n', 'combo', req=True, fw='x', ph='For example 5+5') + field('Meaning', 'bqc-d', 'meaning', fw='l', ph='Five starters + five mains') +
            field('Buffet per head (₹)', 'bqc-p', 'price', 'number', req=True, fw='x') + field('Valid from', 'bqc-f', 'from', 'date', fw='s', value='2026-04-01') + field('Valid to', 'bqc-t', 'to', 'date', fw='s', value='2027-03-31'))
    mods = (modal('bqs03-combo-add', 'Add buffet combination', 'A new choice for the enquiry and the booking.', '<div class="s-grid2">%s</div>' % flds, close='#main') +
            modal('bqs03-combo-edit', 'Edit buffet combination', 'The new price applies to enquiries and bookings made after it is approved.', '<div class="s-grid2">%s</div>' % flds, close='#main'))
    k = s.find('<div class="fd-toast"')
    if k < 0:
        k = s.rfind('</main>')
    s = s[:k] + card + '\n          ' + s[k:]
    k = s.rfind('</main>'); s = s[:k] + mods + s[k:]
    wr(P, ensure_flow_done(s)); tbl.tool_run(P)

# ---- BQ-P01 ----------------------------------------------------------------------------------------------
P = 'banquets-and-events/bq-02-enquiries/index.html'
C = 'banquets-and-events/bq-02-enquiries/bq-02-enquiries.css'
s = rd(P)
i = s.find('id="bq-p01"'); j = s.find('id="bq-p02"')
seg = s[i:j]
if 'name="buffet"' not in seg:
    # rooms out
    seg = re.sub(r'<div class="field field--toggle" data-fw="s"><label class="sw" for="p1-r">.*?</div>', '', seg, count=1, flags=re.S)
    seg = re.sub(r'<div class="field bq-if bq-if--rooms" data-fw="x">.*?</div>', '', seg, count=1, flags=re.S)
    # dates
    m = re.search(r'<div class="field " data-fw="s"><label class="field__label" for="p1-d">.*?</div><div class="field " data-fw="s"><label class="field__label" for="p1-a">.*?</div>', seg, re.S)
    seg = seg[:m.start()] + (field('Arrival date and time', 'p1-d', 'arrival', 'datetime-local', req=True, fw='s', value='2027-01-17T18:00') +
                             field('Event from', 'p1-df', 'from', 'date', req=True, fw='s', value='2027-01-17') + field('Event to', 'p1-dt', 'to', 'date', req=True, fw='s', value='2027-01-17')) + seg[m.end():]
    # buffet rate instead of budget
    m = re.search(r'<div class="field " data-fw="x"><label class="field__label" for="p1-b">.*?</div>', seg, re.S)
    seg = seg[:m.start()] + field('Buffet per head (₹)', 'p1-b', 'buffet', 'number', req=True, fw='x', value='2200', hint='Meal charges per head – from the combination below or typed') + seg[m.end():]
    # venues: several halls
    m = re.search(r'<div class="field "><label class="field__label" for="p1-v">.*?</span></div>', seg, re.S)
    vb = ''.join('<label class="check"><input class="check__input" type="checkbox" name="venue" value="%s"%s><span class="check__box"></span>%s</label>' % (v, ' checked' if v == 'Periyar Hall' else '', v) for v in VENUES)
    seg = seg[:m.start()] + ('<fieldset class="field fd-fieldset field--wide "><legend class="field__label">Banquet halls <span class="field__req" title="Required">*</span></legend><div class="row fd-multi">%s</div>'
                             '<span class="field__hint">Tick one or more – venues and capacities of BQS-01</span></fieldset>' % vb) + seg[m.end():]
    # timing, packages, extra costs, others, total – before follow-up date
    tm = ''.join([field('Timing', 'p1-tm', 'timing', 'select', ['Morning 09:00 – 13:00', 'Afternoon 13:00 – 17:00', 'Evening 18:00 – 23:00', 'Full day 09:00 – 23:00', 'Custom'], fw='s', hint='Sessions of BQS-02'),
                  field('Start time', 'p1-ts', 'start', 'time', fw='x', value='18:00'), field('End time', 'p1-te', 'end', 'time', fw='x', value='23:00')])
    pk = ''.join('<label class="check check--radio"><input class="check__input" type="radio" name="combo" value="%s"%s><span class="check__box"></span>%s <small>₹%s per head</small></label>'
                 % (c, ' checked' if c == '3+3' else '', c, '{:,}'.format(p)) for c, d, p in COMBOS) + \
         '<label class="check check--radio"><input class="check__input" type="radio" name="combo" value="Other"><span class="check__box"></span>Other</label>'
    pkf = ('<fieldset class="field fd-fieldset field--wide "><legend class="field__label">Package</legend><div class="row fd-multi">%s</div>'
           '<span class="field__hint">Buffet combinations with the price per person – set up in Menus &amp; Packages (BQS-03)</span></fieldset>' % pk)
    ex = ('<fieldset class="field fd-fieldset field--wide bq-extra"><legend class="field__label">Additional costs <small>added by hand</small></legend>'
          '<div class="bq-xr"><input class="field__input" name="extra1" type="text" placeholder="Description, for example Stage decoration"><input class="field__input num" name="extra1_amt" type="number" min="0" placeholder="Amount (₹)"></div>'
          '<div class="bq-xr"><input class="field__input" name="extra2" type="text" placeholder="Description"><input class="field__input num" name="extra2_amt" type="number" min="0" placeholder="Amount (₹)"></div>'
          '<span class="field__hint">Add as many lines as needed – each is added to the total before GST</span></fieldset>')
    oth = field('Others – customisation', 'p1-ot', 'others', 'textarea', fw='l', ph='Anything outside the packages: live counters, theme, special diets, sound…')
    tot = ('<div class="field field--ro" data-fw="s"><span class="field__label">Total cost with 18 % GST</span><span class="la-ro"><b>₹9,08,600.00</b></span>'
           '<span class="field__hint">350 pax × ₹2,200 = ₹7,70,000 + GST ₹1,38,600 – recalculated when saved</span></div>')
    k = seg.find('<div class="field " data-fw="s"><label class="field__label" for="p1-f">')
    seg = seg[:k] + tm + pkf + ex + oth + tot + seg[k:]
    seg = seg.replace('Record a banquet enquiry; a follow-up reminder is set for the owner.', 'Record a banquet enquiry with the halls, timing, buffet rate and package; a follow-up reminder is set for the owner.')
    s = s[:i] + seg + s[j:]
    s = s.replace(' · 25 rooms', '').replace('; 30 rooms', '').replace('Pax / budget', 'Pax / buffet rate')
    wr(P, s)
    c = rd(C)
    wr(C, c + '\n.bq-xr { display: grid; grid-template-columns: 1fr 160px; gap: 8px; margin-bottom: 6px; }\n')
print('BQ enquiry done')
