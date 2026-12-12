import json,re,glob,datetime as dt,itertools
from parse import parse
def tparse(s):
    s=s.replace(' ',' ').replace('\xa0',' ').strip()
    plus=0
    m=re.search(r'\+(\d)',s)
    if m: plus=int(m.group(1)); s=s[:m.start()].strip()
    t=dt.datetime.strptime(s,'%I:%M %p').time()
    return t,plus
def load(files):
    legs={}; rts={}
    for f in files:
        for r in json.load(open(f)):
            if 'rows' not in r: continue
            p=r['id'].split('_')
            opts=[]
            for row in r['rows']:
                x=parse(row)
                if not x['price']: continue
                parts=[q.strip() for q in row.split('|')]
                ap=next((q for q in parts if re.match(r'^[A-Z]{3}–[A-Z]{3}$',q)),None)
                if not ap: continue
                x['from'],x['to']=ap.split('–')
                try:
                    dtm,_=tparse(x['dep']); atm,pl=tparse(x['arr'])
                except Exception: continue
                x['dep_t']=dtm;x['arr_t']=atm;x['plus']=pl
                x['airline']=re.sub(r'Operated by.*','',x['airline']).strip()
                x['url']=r['url']
                opts.append(x)
            if p[1]=='OW':
                o,d=p[2].split('-'); date=dt.date.fromisoformat(p[3])
                for x in opts:
                    x['date']=date; x['dep_dt']=dt.datetime.combine(date,x['dep_t']); x['arr_dt']=dt.datetime.combine(date+dt.timedelta(x['plus']),x['arr_t'])
                legs[(o,d,date)]=opts
            else:
                if p[1]=='POA': o,d='MDZ','POA'; d1,d2=p[2],p[3]
                else: o,d=p[2].split('-'); d1,d2=p[3],p[4]
                rts[(o,d,dt.date.fromisoformat(d1),dt.date.fromisoformat(d2))]=opts
    return legs,rts
def minconn(a,b):
    if a['to']==b['from']: return dt.timedelta(hours=2,minutes=30) if 'GRU' in (a['to'],) or True else None
    if {a['to'],b['from']}=={'AEP','EZE'}: return dt.timedelta(hours=4)
    if {a['to'],b['from']}<= {'GRU','CGH','VCP'}: return dt.timedelta(hours=5)
    return None

D=dt.timedelta
def chain(legs_by_seq):
    """legs_by_seq: list of lists of options; returns feasible chains (min price per first-leg choice)"""
    res=[]
    for combo in itertools.product(*legs_by_seq):
        ok=True; notes=[]
        for a,b in zip(combo,combo[1:]):
            mc=minconn(a,b)
            if mc is None or a['arr_dt']+mc>b['dep_dt']: ok=False;break
            gap=b['dep_dt']-a['arr_dt']
            if gap>D(hours=9): notes.append(f"espera {int(gap.total_seconds()//3600)} h en {a['to']}"+(" (pernocte)" if a['arr_dt'].date()<b['dep_dt'].date() or a['arr_dt'].hour>=21 else ""))
            if a['to']!=b['from']: notes.append(f"cambio de aeropuerto {a['to']}→{b['from']}")
        if ok: res.append(dict(legs=combo,price=sum(x['price'] for x in combo),dep=combo[0]['dep_dt'],arr=combo[-1]['arr_dt'],notes=notes))
    return res
def best(lst,n=1):
    return sorted(lst,key=lambda c:(c['price'],c['arr']-c['dep']))[:n]
def topk(lists,k):  # keep k cheapest per leg to limit combinatorics
    return [sorted(l,key=lambda x:x['price'])[:k] for l in lists]
def out_options(legs,d):
    o=[]
    for x in legs.get(('MDZ','POA',d),[]): o.append(dict(legs=(x,),price=x['price'],dep=x['dep_dt'],arr=x['arr_dt'],notes=(['cambio de aeropuerto EZE/AEP dentro del billete (verificar)'] if x['lay']=='Change of airport' else []),route='MDZ→POA (1 billete)'))
    for hub in ('BUE','SCL'):
        for d0 in (d-D(1),d):
            a=legs.get(('MDZ',hub,d0),[]); b=legs.get((hub,'POA',d),[])
            for c in chain(topk([a,b],12)): c['route']=f'MDZ→{hub}→POA (2 billetes)'; o.append(c)
    for d0 in (d-D(1),d):
        a=legs.get(('MDZ','BUE',d0),[]); b=legs.get(('BUE','SAO',d),[]); c_=legs.get(('SAO','POA',d),[])
        for c in chain(topk([a,b,c_],8)): c['route']='MDZ→BUE→SAO→POA (3 billetes)'; o.append(c)
    return o
def ret_options(legs,r):
    o=[]
    for x in legs.get(('POA','MDZ',r),[]): o.append(dict(legs=(x,),price=x['price'],dep=x['dep_dt'],arr=x['arr_dt'],notes=(['cambio de aeropuerto EZE/AEP dentro del billete (verificar)'] if x['lay']=='Change of airport' else []),route='POA→MDZ (1 billete)'))
    for hub in ('BUE','SCL'):
        for r1 in (r,r+D(1)):
            a=legs.get(('POA',hub,r),[]); b=legs.get((hub,'MDZ',r1),[])
            for c in chain(topk([a,b],12)): c['route']=f'POA→{hub}→MDZ (2 billetes)'; o.append(c)
    a=legs.get(('POA','SAO',r),[]); b=legs.get(('SAO','BUE',r),[]); c_=legs.get(('BUE','MDZ',r),[])
    for c in chain(topk([a,b,c_],8)): c['route']='POA→SAO→BUE→MDZ (3 billetes)'; o.append(c)
    return o

def fmt_leg(x): return f"{x['airline']} {x['from']}-{x['to']} {x['dep_dt']:%d/%m %H:%M}→{x['arr_dt']:%d/%m %H:%M} ({x['stops']}{', '+x['lay'] if x['lay'] and x['stops']!='Nonstop' else ''}) USD {x['price']}"
def enumerate_stage(legs,rts,S,outdays=(4,3,2,1),retdays=(0,1,2)):
    cands=[]
    for od in outdays:
        d=S-D(od)
        outs=[c for c in out_options(legs,d) if c['arr']<=dt.datetime.combine(S-D(1),dt.time(9,0))]
        bo=best(outs,1)
        for rd in retdays:
            r=S+D(rd)
            rets=[c for c in ret_options(legs,r) if c['dep']>=dt.datetime.combine(S,dt.time(19,0))]
            br=best(rets,1)
            if bo and br:
                cands.append(dict(kind='tramos separados',d=d,r=r,price=bo[0]['price']+br[0]['price'],out=bo[0],ret=br[0]))
            # single RT MDZ-POA
            for x in rts.get(('MDZ','POA',d,r),[]):
                if x['arr_dt']<=dt.datetime.combine(S-D(1),dt.time(9,0)) if 'arr_dt' in x else True:
                    pass
            rt=[x for x in rts.get(('MDZ','POA',d,r),[])]
            for x in rt:
                x['dep_dt']=dt.datetime.combine(d,x['dep_t']); x['arr_dt']=dt.datetime.combine(d+D(x['plus']),x['arr_t'])
            rt=[x for x in rt if x['arr_dt']<=dt.datetime.combine(S-D(1),dt.time(9,0))]
            if rt:
                x=min(rt,key=lambda x:x['price'])
                cands.append(dict(kind='ida y vuelta 1 billete',d=d,r=r,price=x['price'],out=dict(legs=(x,),route='MDZ⇄POA (1 billete i/v)',notes=['horario de regreso a elegir en el mismo billete'],dep=x['dep_dt'],arr=x['arr_dt']),ret=None))
            # hub RT BUE-POA
            hr=rts.get(('BUE','POA',d,r),[])
            for x in hr:
                x['rt']=True; x['dep_dt']=dt.datetime.combine(d,x['dep_t']); x['arr_dt']=dt.datetime.combine(d+D(x['plus']),x['arr_t']); x['date']=d
            best_hr=None
            for x in hr:
                for d0 in (d-D(1),d):
                    for c in chain([sorted(legs.get(('MDZ','BUE',d0),[]),key=lambda z:z['price'])[:12],[x]]):
                        if c['arr']<=dt.datetime.combine(S-D(1),dt.time(9,0)):
                            back=[y for r1 in (r,r+D(1)) for y in legs.get(('BUE','MDZ',r1),[]) if y['dep_dt']>=dt.datetime.combine(r,dt.time(12,0))]
                            if not back: continue
                            y=min(back,key=lambda z:z['price'])
                            tot=c['price']+y['price']
                            if best_hr is None or (tot,c['arr']-c['dep'])<(best_hr['price'],best_hr['out']['arr']-best_hr['out']['dep']):
                                best_hr=dict(kind='MDZ-BUE + BUE⇄POA i/v',d=d,r=r,price=tot,out=dict(c,route='MDZ→BUE + BUE⇄POA i/v'),ret=dict(legs=(y,),route='BUE→MDZ (regreso del i/v a elegir)',notes=['horario POA→BUE dentro del billete i/v a verificar'],dep=None,arr=None))
            if best_hr: cands.append(best_hr)
    return sorted(cands,key=lambda c:c['price'])
