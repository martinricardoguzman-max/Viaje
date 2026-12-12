import json,datetime as dt
F=json.load(open('datos/final.json'))
FX=5.70
HOTEL={'E1':36,'E2':43,'E3':48,'E4':50}   # Hotel Master Express Dom Pedro II (Canoas, 3*, 4,3) USD/noche Google Hotels
CHEAP={'E1':18,'E2':18,'E3':18,'E4':None} # Pousada Villa Serena Sunset (Canoas)
VERIF="12/12/2026, 20:00–21:30 hs (ART)"
def usd(brl): return brl/FX
def gl(u,t='Google Flights'): return f"[{t}]({u.replace(' ','%20')})"
def legs_txt(t):
    return '<br>'.join(f"{l['sentido']}: {l['airline']} {l['ruta']} {l['sale']}→{l['llega']} · {l['escalas'].replace('Nonstop','directo').replace('1 stop','1 escala').replace('2 stops','2 escalas').replace('Change of airport','cambio de aeropuerto')} · USD {l['usd']}" for l in t['legs'])
rows=[]
for k,v in F.items():
    for t in v['top'][:3]:
        rows.append((t['usd'],v['name'],t,k))
rows.sort(key=lambda r:r[0])
out=[]
out.append("| # | Competencia | Ida (llegada a POA) | Regreso (salida de POA) | Aerolíneas y tramos | Escalas / duración | Aeropuerto | Precio i/v USD | Links de compra |")
out.append("|---|---|---|---|---|---|---|---|---|")
for i,(p,name,t,k) in enumerate(rows,1):
    links=' · '.join(gl(l['url'],f"{l['ruta']}") for l in t['legs'])
    vta=t['sale_poa'] or 'según billete i/v'
    durs=f"ida {t['dur_ida']}"+(f"; vuelta {t['dur_vta']}" if t['dur_vta'] else '')
    notas=('; '.join(t['notas'])).replace('pernocte','noche en el aeropuerto')
    out.append(f"| {i} | {name} | {t['ida']} (llega {t['llega_poa']}) | {t['vuelta']} ({vta}) | {legs_txt(t)} | {t['ruta_ida']} / {t['ruta_vta']}. {durs}. {notas} | POA | **{p}** | {links} |")
T1='\n'.join(out)
# viaje completo
full=[]
for k,v in F.items():
    for t in v['top'][:5]:
        arr=dt.datetime.strptime(t['llega_poa'][4:]+'/2027','%d/%m %H:%M/%Y')
        if t['sale_poa']: dep=dt.datetime.strptime(t['sale_poa'][4:]+'/2027','%d/%m %H:%M/%Y')
        else: dep=dt.datetime.combine(dt.date.fromisoformat(t['r']),dt.time(7,0))
        nights=(dep.date()-arr.date()).days
        S=dt.date.fromisoformat(v['S'])
        days=len([d for d in range(3) if arr.date()<=S-dt.timedelta(2-d)])  # vie, sáb, dom
        if arr.hour>=15 and arr.date()==S-dt.timedelta(2): days-=1
        hotel=nights*HOTEL[k]
        entrada=usd(15)
        traslados=usd(2*35+days*2*45)
        tot=t['usd']+hotel+entrada+traslados
        full.append(dict(k=k,name=v['name'],t=t,nights=nights,hotel=hotel,entrada=entrada,traslados=traslados,days=days,tot=tot))
full.sort(key=lambda f:f['tot'])
seen=set();best5=[]
for f in full:
    key=(f['k'],f['t']['d'],f['t']['r'])
    if key in seen: continue
    seen.add(key);best5.append(f)
best5=best5[:5]
o2=["| # | Fecha | Vuelos | Alojamiento | Entrada | Traslados | Total USD |","|---|---|---|---|---|---|---|"]
for i,f in enumerate(best5,1):
    t=f['t']
    o2.append(f"| {i} | {f['name']}: {t['ida']} → {t['vuelta']} | USD {t['usd']} ({t['ruta_ida']} / {t['ruta_vta']}) | USD {f['hotel']:.0f} ({f['nights']} noches × USD {HOTEL[f['k']]}, Hotel Master Express Dom Pedro II, Canoas) | USD {f['entrada']:.0f} (tribuna, pase 4 días, ref. 2026) | USD {f['traslados']:.0f} (Uber: aeropuerto↔Canoas + {f['days']} días hotel↔autódromo) | **{f['tot']:.0f}** |")
T2='\n'.join(o2)
open('datos/tablas.md','w').write("## Cuadro 1\n\n"+T1+"\n\n## Cuadro 2\n\n"+T2+"\n")
json.dump([dict(k=f['k'],tot=round(f['tot']),vuelos=f['t']['usd'],hotel=f['hotel'],noches=f['nights'],entr=round(f['entrada']),tras=round(f['traslados']),dias=f['days'],ida=f['t']['ida'],vta=f['t']['vuelta']) for f in best5],open('datos/best5.json','w'),ensure_ascii=False,indent=1)
print(T2)
