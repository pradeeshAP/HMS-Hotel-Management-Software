from kit import *
import datetime as dt
FD="front-desk/"; log={}
MON=dict(Jan=1,Feb=2,Mar=3,Apr=4,May=5,Jun=6,Jul=7,Aug=8,Sep=9,Oct=10,Nov=11,Dec=12)
F=FD+"fd-08-guest-folio/index.html"; s=rd(F)
if not has(s,'fd08-meal'):
    s7=rd('reservation/rs-07-reservation-details/index.html')
    pl={}
    for m in re.finditer(r'class="variant v-(FK\d{5})[^"]*".*?<dt>Rate plan</dt>\s*<dd>([A-Z0-9-]+)[^<]*</dd>\s*<dt>Meal plan</dt>\s*<dd>(\w+)</dd>',s7,re.S): pl[m.group(1)]=(m.group(2),m.group(3))
    out,pos,n=[],0,0
    for m in re.finditer(r'<div>\s*<dt>Room</dt>',s):
        head=s[m.start():m.start()+1500]
        b=re.search(r'FK\d{5}',s[max(0,m.start()-1500):m.start()+1500])
        rp,mp=pl.get(b.group(0),('BAR-CP','CP')) if b else ('BAR-CP','CP')
        out.append(s[pos:m.start()]+f'<div data-flow="fd08-meal"><dt>Rate and meal plan</dt><dd>{rp} · {mp}</dd></div>'); pos=m.start(); n+=1
    s=''.join(out)+s[pos:]; wr(F,s); log['fd08']=n
F=FD+"fd-09-room-move/index.html"; s=rd(F)
if not has(s,'fd09-conn'):
    NOTE='<p class="field__hint" data-flow="fd09-conn">Connecting rooms come from the room record (RSS-04). When the guest needs connecting or adjoining rooms, choose a room shown with a connecting door.</p>'
    s,n=re.subn(r'(<h2[^>]*>\s*Available rooms\s*</h2>)',lambda m:m.group(1)+NOTE,s); 
    if not n:
        i=s.find('<main');m=re.search(r'Available rooms',s[i:]);print(repr(s[i+m.start()-200:i+m.start()+60]))
    wr(F,s); log['fd09']=n
F=FD+"fd-10-extend-shorten-stay/index.html"; s=rd(F)
if not has(s,'fd10-nights'):
    def table(ty,dep):
        base=TYPES[ty]['rate'];rows='';d=dep
        for i in range(3):
            we=d.weekday() in(4,5); r=round(base*(1.10 if we else 1)); gst=round(r*0.18); sp=special(d)[0]
            rows+=f'<tr><td class="dt__td" data-label="Night" data-w2 data-t>+{i+1} · {d.strftime("%a")} {d.day} {d.strftime("%b")}</td><td class="dt__td" data-label="Season" data-w2>{season(d)}{" · "+sp if sp else ""}</td><td class="dt__td dt__td--right num" data-label="Loaded rate" data-w2>₹{r:,}{" (Fri / Sat +10%)" if we else ""}</td><td class="dt__td dt__td--right num" data-label="GST" data-w2>₹{gst:,}</td><td class="dt__td" data-label="Discount" data-w2><input class="field__input num" type="number" value="0" min="0" aria-label="Discount %, night {i+1}"></td></tr>'
            d+=dt.timedelta(days=1)
        return ('<section class="fd-sec" data-flow="fd10-nights"><h2 class="fd-sec__t">Rate for each extra night</h2><p class="field__hint">Each extra night takes the rate loaded for its own date (RSS-08), the same as Modify Reservation (RS-08). Longest stay 30 nights (RSS-14). New dates are checked against stop-sell and closed dates (RSS-10). A discount above your limit goes for approval.</p><div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Rate for each extra night</caption><thead><tr><th scope="col">Night</th><th scope="col">Season</th><th scope="col" class="dt__th--right">Loaded rate</th><th scope="col" class="dt__th--right">GST 18%</th><th scope="col">Discount %</th></tr></thead><tbody>'+rows+'</tbody></table></div></section>')
    out,pos,n=[],0,0
    for m in re.finditer(r'<form class="fd-form"[^>]*action="/front-desk/fd-07-in-house-guests/#ext-[^"]*"',s):
        head=s[max(0,m.start()-3500):m.start()]
        ty=re.findall(r'× (GDLX|PDLX|DLXS|PRMS)',head)
        st=re.findall(r'<dt>Stay</dt>\s*<dd>\d{1,2} \w{3} → (\d{1,2}) (\w{3})',head)
        if not st: continue
        d=dt.date(2026,MON[st[-1][1]],int(st[-1][0]))
        i=s.find('<section class="fd-sec">',m.start()); e=close_of(s,i,'section')
        out.append(s[pos:e]+table(ty[-1] if ty else 'GDLX',d)); pos=e; n+=1
    s=''.join(out)+s[pos:]
    # flat single rate field now says it is only the default
    s=re.sub(r'(Rate for extra nights)( <span[^>]*>\*</span>)?',r'Rate basis for extra nights\2',s); wr(F,s); log['fd10']=n
F=FD+"fd-23-lost-found/index.html"; s=rd(F)
if 'Electronics</option>' not in s:
    s,n=re.subn(r'(<select class="hf-f__c" name="category">\s*<option>All categories</option>)(.*?)(</select>)',lambda m:m.group(1)+m.group(2)+''.join(f'<option>{c}</option>' for c in ('Electronics','Mobile phone','Jewellery','Watch','Cash','Cards / documents','Passport / ID','Clothing','Bag / luggage','Spectacles','Medicines','Toys','Perishable','Other'))+m.group(3),s,flags=re.S); wr(F,s); log['fd23']=n
F=FD+"fd-38-guest-communication/index.html"; s=rd(F)
if not has(s,'fd38-lang'):
    FLD='<div class="field" data-fw="s" data-flow="fd38-lang"><label class="field__label">Language</label><div class="field__wrap"><select class="field__input field__input--select"><option selected>English</option><option>Malayalam</option><option>Hindi</option></select></div></div>'
    s,n=re.subn(r'(<div class="field"[^>]*>\s*<label class="field__label" for="[^"]*">Template <span)',lambda m:FLD+m.group(1),s); wr(F,s); log['fd38']=n
F=FD+"fd-o01-registration-card/index.html"; s=rd(F)
if 'Pets are not allowed. Parking' not in s:
    s,n=re.subn(r'(<h2>House rules</h2>\s*<p class="paper__small">)',r'\1Pets are not allowed. Parking is free; please give your vehicle number at the desk. Guest Wi-Fi is free. ',s); wr(F,s); log['fdo01']=n
print(log)
