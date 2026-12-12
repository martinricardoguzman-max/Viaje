import sys,json;sys.path.insert(0,'tools')
from opt import *
legs,rts=load(['datos/r_ow.json','datos/r_sao.json','datos/r_poa_rt.json','datos/r_rt2.json'])
ST={'E1':('1.ª etapa (8–11 abr)',dt.date(2027,4,11)),'E2':('2.ª etapa (3–6 jun)',dt.date(2027,6,6)),'E3':('3.ª etapa (29 jul–1 ago)',dt.date(2027,8,1)),'E4':('4.ª etapa (7–10 oct)',dt.date(2027,10,10))}
DIAS=['lun','mar','mié','jue','vie','sáb','dom']
def fd(d): return f"{DIAS[d.weekday()]} {d:%d/%m/%Y}"
def dur(a,b):
    s=int((b-a).total_seconds()//60); return f"{s//60} h {s%60:02d} min"
def ser(c):
    legs_=[]
    for part in ('out','ret'):
        if c[part]:
            for x in c[part]['legs']:
                legs_.append(dict(sentido=('ida y vuelta (billete i/v; precio total del i/v)' if x.get('rt') else ('ida' if part=='out' else 'vuelta')),airline=x['airline'],ruta=f"{x['from']}-{x['to']}"+(f" / regreso POA-{x['from']} el {c['r']:%d/%m}" if x.get('rt') else ''),sale=f"{x['dep_dt']:%d/%m %H:%M}" if x.get('dep_dt') else '',llega=f"{x['arr_dt']:%d/%m %H:%M}" if x.get('arr_dt') else '',escalas=x['stops']+(f" ({x['lay']})" if x['lay'] and x['stops']!='Nonstop' else ''),dur=x['dur'],usd=x['price'],url=x['url']))
    out=c['out']; ret=c['ret']
    return dict(kind=c['kind'],d=str(c['d']),r=str(c['r']),ida=fd(c['d']),vuelta=fd(c['r']),usd=c['price'],
        ruta_ida=out['route'],ruta_vta=(ret or {}).get('route','(incluida en el billete)'),
        dur_ida=dur(out['dep'],out['arr']), sale_mdz=f"{out['dep']:%a %d/%m %H:%M}", llega_poa=f"{out['arr']:%a %d/%m %H:%M}",
        sale_poa=f"{ret['dep']:%a %d/%m %H:%M}" if ret and ret.get('dep') else '', llega_mdz=f"{ret['arr']:%a %d/%m %H:%M}" if ret and ret.get('arr') else '',
        dur_vta=dur(ret['dep'],ret['arr']) if ret and ret.get('dep') else '', notas=out.get('notes',[])+((ret or {}).get('notes') or []), legs=legs_)
res={}
for k,(name,S) in ST.items():
    cs=enumerate_stage(legs,rts,S)
    seen=set();top=[]
    for c in cs:
        key=(c['d'],c['r'])
        if key in seen: continue
        seen.add(key);top.append(ser(c))
        if len(top)==5: break
    # best plain round trip single ticket MDZ-POA
    rt=[]
    for (o,dd,d1,d2),v in rts.items():
        if o=='MDZ' and dd=='POA' and abs((d1-S).days)<=5 and v: rt.append((min(x['price'] for x in v),str(d1),str(d2),min(v,key=lambda x:x['price'])['airline'],min(v,key=lambda x:x['price'])['url']))
    res[k]=dict(name=name,S=str(S),top=top,rt_min=sorted(rt)[:3])
json.dump(res,open('datos/final.json','w'),indent=1,ensure_ascii=False,default=str)
for k,v in res.items():
    print('=====',v['name'],'| billete único MDZ⇄POA más barato:',v['rt_min'][:1])
    for t in v['top'][:4]:
        print(t['usd'],t['ida'],'→',t['vuelta'],'|',t['ruta_ida'],'|',t['ruta_vta'],'| ida',t['dur_ida'],t['sale_mdz'],'->',t['llega_poa'],'| vta',t['sale_poa'],'->',t['llega_mdz'],t['dur_vta'],'|',t['notas'])
        for l in t['legs']: print('      ',l['sentido'],l['airline'],l['ruta'],l['sale'],l['llega'],l['escalas'],l['usd'])
