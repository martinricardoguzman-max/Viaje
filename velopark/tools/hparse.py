import json,re,sys,glob
LABELS={'GREAT PRICE','DEAL','VACATION RENTAL','','Sponsored'}
def parse(f):
    d=json.load(open(f)); t=[x.strip() for x in d['txt'].split('\n')]
    out=[]
    for i,l in enumerate(t):
        m=re.match(r'^\$(\d[\d,]*)$',l)
        if not m: continue
        j=i-1
        while j>=0 and t[j] in LABELS: j-=1
        name=t[j]
        if name.startswith('$') or re.match(r'^[\d(]',name) or 'Amenities' in name or len(name)<4: continue
        rating=t[i+1] if i+1<len(t) and re.match(r'^\d\.\d$',t[i+1]) else ''
        if i+1<len(t) and t[i+1].startswith('for a'): rating=t[i+2] if re.match(r'^\d\.\d$',t[i+2]) else ''
        am=next((x for x in t[i+1:i+6] if x.startswith('Amenities for '+name)),'')
        kind=''
        mm=re.search(r'a (\d-star hotel)',am)
        if mm: kind=mm.group(1)
        elif ':' in am: kind=am.split(':',1)[1].split(',')[0].strip()
        out.append(dict(name=name,usd_night=int(m.group(1).replace(',','')),rating=rating,kind=kind))
    seen=set();res=[]
    for o in out:
        if o['name'] in seen: continue
        seen.add(o['name']);res.append(o)
    return d,res
if __name__=='__main__':
    for f in sorted(glob.glob('datos/h_*.json')):
        d,res=parse(f); print(f,d['vals'][-2:], len(res))
        for r in sorted([r for r in res if (r['rating'] or '0')>='4.0'],key=lambda x:x['usd_night'])[:7]: print('   ',r)
