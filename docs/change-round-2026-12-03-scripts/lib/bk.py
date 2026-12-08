"""Bookings of RS-06 as dicts, with derived demo fields (meal plan, segment, agent, rate)."""
import re,json,html,zlib
ROOT='D:/PMS (OR) HMS/live screens'
MON={'Jan':1,'Feb':2,'Mar':3,'Apr':4,'May':5,'Jun':6,'Jul':7,'Aug':8,'Sep':9,'Oct':10,'Nov':11,'Dec':12}
MN=['','Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
AGENTS_TA=['Kerala Trails Travel Co','Southern Skies Travel','Heritage Routes Travel','Global Pathways DMC']
AGENTS_CO=['Periyar Infotech Solutions','Cochin Marine Services Ltd','Malabar Spice Exports Pvt Ltd','TechPark Kochi Systems','Backwater Analytics Pvt Ltd']
SEG={'Booking.com':'Online travel agency','Agoda':'Online travel agency','Expedia':'Online travel agency','MakeMyTrip / Goibibo':'Online travel agency','EaseMyTrip':'Online travel agency','Trip.com':'Online travel agency',
     'Travel agent':'Travel agent','Company booking':'Corporate','Walk-in':'Leisure (FIT)','Phone':'Leisure (FIT)','Email':'Corporate','WhatsApp':'Leisure (FIT)','Aviv mobile app':'Club member','Aviv website':'Leisure (FIT)'}
def h(s): return zlib.crc32(s.encode())
def money(v):
    v=round(v); s=str(abs(v))
    if len(s)>3:
        head,tail=s[:-3],s[-3:]; parts=[]
        while len(head)>2: parts.insert(0,head[-2:]); head=head[:-2]
        if head: parts.insert(0,head)
        s=','.join(parts)+','+tail
    return ('-' if v<0 else '')+'₹'+s
def num(t): return float(re.sub(r'[^\d.]','',t) or 0)
R7=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__file__),'rs07.json'),encoding='utf8'))
def _rs01():
    t=open(ROOT+'/reservation/rs-01-reservation-dashboard/index.html',encoding='utf8').read()
    return dict(re.findall(r'(FK\d{5}) · (EP|CP|MAP|AP)<',t))
def load():
    M1=_rs01()
    s=open(ROOT+'/reservation/rs-06-reservation-search-list/index.html',encoding='utf8').read()
    s=s[s.find('<main'):]; t=s.find('<tbody'); e=s.find('</tbody>',t)
    out=[]
    for r in re.findall(r'(?s)<tr[^>]*>(.*?)</tr>',s[t:e]):
        tx=[re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',x))).strip() for x in re.findall(r'(?s)<td[^>]*>(.*?)</td>',r)]
        b={}
        tx[1]=re.sub(r' Room \d+ of \d+','',tx[1])  # RS-06 lists one line per room (2026-12-03)
        m=re.match(r'(FK\d+) (.+?)(?: · (.+))?$',tx[1]); b['id'],b['source'],b['ref']=m.group(1),m.group(2),m.group(3) or ''
        nm=re.sub(r' Aviv Club \w+$','',tx[2]); b['vip']=nm.endswith(' VIP'); nm=re.sub(r' VIP$','',nm); b['tier']=(re.search(r'Aviv Club (\w+)$',tx[2]) or [None,''])[1]
        b['guest']=nm; b['name']=re.sub(r'^(Mr|Mrs|Ms|Dr|Miss) ','',nm)
        m=re.match(r'(\d+)(?: (\w{3}))? – (\d+) (\w{3})',tx[3]); d1,m1,d2,m2=m.groups(); m1=m1 or m2
        y1=2026 if MON[m1]>=9 else 2027; y2=2026 if MON[m2]>=9 else 2027
        import datetime as dt
        a=dt.date(y1,MON[m1],int(d1)); d=dt.date(y2,MON[m2],int(d2)); b['arr'],b['dep']=a,d; b['nights']=(d-a).days
        parts,_,b['roomno']=tx[4].partition(' · '); pr=re.findall(r'(\d+) × (\w+)',parts); b['rooms']=sum(int(a) for a,_ in pr); b['rt']=' + '.join(x for _,x in pr); b['rtlabel']=parts
        b['status']=tx[5]; b['total']=num(tx[6]); b['balance']=num(tx[7])
        k=h(b['id'])
        b['meal']=['CP','CP','CP','MAP','EP','CP','AP','MAP'][k%8]
        b['segment']=SEG.get(b['source'],'Leisure (FIT)')
        b['agent']=AGENTS_TA[k%4] if b['source']=='Travel agent' else AGENTS_CO[k%5] if b['source'] in('Company booking','Email') else '–'
        b['rate']=b['total']/max(1,b['nights']*b['rooms'])/1.12
        b['adults']=1+(k%2); b['children']=1 if k%7==0 else 0
        b['gp']=(re.search(r'gp-\d+\.html',r) or [None])[0]
        x=R7.get(b['id'])
        if x:
            if x['meal']: b['meal']=x['meal']
            if x['agent'] and x['agent'] not in('Self booking',b['source']): b['agent']=x['agent']
            mm=re.search(r'[\d,]+\.\d+',x['tariff'] or '')
            if mm: b['rate']=num(mm.group(0))
        if b['id'] in M1: b['meal']=M1[b['id']]
        prev=next((o for o in out if o['id']==b['id']),None)
        if prev:  # another room of the same booking
            prev['rooms']+=b['rooms']; prev['total']+=b['total']; prev['balance']+=b['balance']
            if b['rt'] not in prev['rt'].split(' + '): prev['rt']+=' + '+b['rt']
            prev['roomno']=', '.join(x for x in (prev['roomno'],b['roomno']) if x)
            continue
        out.append(b)
    return out
def d(x): return x.strftime('%d-%m-%Y')
def dshort(x): return f'{x.day:02d} {MN[x.month]} {x.year}'
