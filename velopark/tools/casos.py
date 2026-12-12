import json,datetime as dt
F=json.load(open('datos/final.json'))
FX=5.70; TRIB=15/FX; TRIB_D=10/FX; BOX=85/FX
HOTEL={'E1':36,'E2':43,'E3':48,'E4':50}
DIAS={'Mon':'lun','Tue':'mar','Wed':'mié','Thu':'jue','Fri':'vie','Sat':'sáb','Sun':'dom'}
def es(s):
    for a,b in DIAS.items(): s=s.replace(a,b)
    return s
def al(a): return a.replace('Aerolineas ArgentinasGol','Aerolíneas Argentinas + GOL').replace('Aerolineas ArgentinasLATAM','Aerolíneas Argentinas + LATAM').replace('Aerolineas Argentinas','Aerolíneas Argentinas')
def esc(e): return e.replace('Nonstop','Directo').replace('1 stop','1 escala').replace('2 stops','2 escalas').replace('Change of airport','cambio de aeropuerto').replace(' hr',' h')
INFO={
 'E1':dict(t='1.ª etapa · Copa FT de Arrancada',f='jueves 8 al domingo 11 de abril de 2027'),
 'E2':dict(t='2.ª etapa · Copa FT de Arrancada',f='jueves 3 al domingo 6 de junio de 2027'),
 'E3':dict(t='3.ª etapa · Copa FT de Arrancada',f='jueves 29 de julio al domingo 1 de agosto de 2027'),
 'E4':dict(t='4.ª etapa · Copa FT de Arrancada',f='jueves 7 al domingo 10 de octubre de 2027'),
}
PICK={'E1':(0,2),'E2':(0,3),'E3':(0,1),'E4':(0,2)}
def opt_html(k,t,label):
    rows=''.join(f"<tr><td>{l['sentido'].replace('ida y vuelta (billete i/v; precio total del i/v)','ida + vuelta (1 billete i/v)')}</td><td>{al(l['airline'])}</td><td>{l['ruta']}</td><td>{l['sale']}</td><td>{l['llega']}</td><td>{esc(l['escalas'])}</td><td class=n>USD {l['usd']}</td><td><a href=\"{l['url']}\">ver</a></td></tr>" for l in t['legs'])
    vta=es(t['sale_poa']) if t['sale_poa'] else 'lunes, horario a elegir en el billete i/v de LATAM'
    notas='; '.join(t['notas']).replace('pernocte','noche en aeropuerto').replace('verificar','verificar al reservar')
    p=t['usd']
    arr=dt.datetime.strptime(t['llega_poa'][4:]+'/2027','%d/%m %H:%M/%Y').date()
    dep=dt.datetime.strptime(t['sale_poa'][4:]+'/2027','%d/%m %H:%M/%Y').date() if t['sale_poa'] else dt.date.fromisoformat(t['r'])
    n=(dep-arr).days; ht=n*HOTEL[k]+60
    return f"""<div class=opt><h3>{label}: USD {p} en vuelos</h3>
<p><b>Llegada a Porto Alegre:</b> {es(t['llega_poa'])} · <b>Salida de Porto Alegre:</b> {vta}<br><b>Notas:</b> {notas or 'sin observaciones'}</p>
<table><tr><th>Tramo</th><th>Aerolínea</th><th>Ruta</th><th>Sale</th><th>Llega</th><th>Escalas</th><th>Precio</th><th>Link</th></tr>{rows}</table>
<table class=tot><tr><th>Concepto</th><th>Entrada general (tribuna)</th><th>Entrada con acceso a boxes</th></tr>
<tr><td>Vuelos ida y vuelta</td><td>USD {p}</td><td>USD {p}</td></tr>
<tr><td>Entrada</td><td>USD {TRIB:.0f} (pase 4 días R$ 15)</td><td>USD {BOX:.0f} (pase boxes R$ 85)</td></tr>
<tr class=big><td>TOTAL vuelos + entrada</td><td>USD {p+TRIB:.0f}</td><td>USD {p+BOX:.0f}</td></tr>
<tr class=ref><td colspan=3>Referencia aparte (no incluida): {n} noches en Canoas (Hotel Master Express, USD {HOTEL[k]}/noche) + Uber ≈ USD {ht}. Total viaje completo ≈ USD {p+TRIB+ht:.0f} (tribuna) / USD {p+BOX+ht:.0f} (boxes).</td></tr></table></div>"""
cases=[];resumen=[]
for k,v in F.items():
    a,b=PICK[k]; A=v['top'][a]; B=v['top'][b]
    extra='<p class=warn>⚠ Octubre está incompleto: Aerolíneas Argentinas aún no cargó tarifas para octubre 2027 y JetSMART solo muestra su tarifa alta. Cuando se publiquen, se espera un precio similar a julio (≈ USD 485). Volver a consultar en enero 2027.</p>' if k=='E4' else ''
    cases.append(f"""<section><h2>{INFO[k]['t']}</h2><p class=fecha>{INFO[k]['f']} · Días clave: sábado (clasificación) y domingo (eliminatorias y finales)</p>{extra}
{opt_html(k,A,'Opción A – la más barata')}{opt_html(k,B,'Opción B – alternativa')}</section>""")
    resumen.append((INFO[k]['t'].split(' ·')[0],INFO[k]['f'],A['usd'],B['usd']))
# E5
cases.append(f"""<section><h2>5.ª etapa + Festival FuelTech (gran final)</h2><p class=fecha>miércoles 1 al domingo 5 de diciembre de 2027 · Finales: domingo 5/12</p>
<p class=warn>⚠ Todavía NO hay tarifas publicadas: Google Flights solo muestra hasta el 07/11/2027 (≈330 días) y Aerolíneas solo hasta fines de septiembre 2027. Volver a consultar desde el 5–10 de enero de 2027 (LATAM/GOL) y a fines de febrero 2027 (Aerolíneas y promos de JetSMART).</p>
<div class=opt><h3>Estimación (NO es cotización): misma estructura que junio/julio</h3>
<table><tr><th>Tramo</th><th>Aerolínea</th><th>Ruta</th><th>Fecha sugerida</th><th>Precio de referencia</th></tr>
<tr><td>ida</td><td>JetSMART o Aerolíneas</td><td>MDZ-AEP</td><td>jue 02/12 noche</td><td>USD 39–55</td></tr>
<tr><td>ida</td><td>LATAM directo</td><td>AEP-POA</td><td>vie 03/12 10:00</td><td>USD 229</td></tr>
<tr><td>vuelta</td><td>Aerolíneas Argentinas</td><td>POA-MDZ (vía AEP)</td><td>dom 05/12 ≈21:00</td><td>USD 177–201</td></tr></table>
<table class=tot><tr><th>Concepto</th><th>Entrada general (tribuna)</th><th>Entrada con acceso a boxes</th></tr>
<tr><td>Vuelos ida y vuelta (estimado)</td><td>USD 445–485</td><td>USD 445–485</td></tr>
<tr><td>Entrada (precios Festival 2026)</td><td>USD 3 (pase 4 días R$ 15) · R$ 10 por día</td><td>USD 15 (pase boxes 6 días R$ 85)</td></tr>
<tr class=big><td>TOTAL vuelos + entrada (estimado)</td><td>USD 448–488</td><td>USD 460–500</td></tr>
<tr class=ref><td colspan=3>Diciembre es temporada alta: es probable que el precio real sea mayor. Hotel en Canoas para diciembre 2027 aún no publicado.</td></tr></table></div></section>""")
res_rows=''.join(f"<tr><td>{a}</td><td>{b}</td><td>USD {c}</td><td>USD {c+TRIB:.0f}</td><td>USD {c+BOX:.0f}</td></tr>" for a,b,c,d in resumen)
res_rows+="<tr><td>5.ª + Festival</td><td>1 al 5 de diciembre de 2027</td><td>sin publicar (≈ USD 445–485 estimado)</td><td>≈ USD 448–488</td><td>≈ USD 460–500</td></tr>"
css="""@page{size:A4;margin:11mm}body{font-family:'DejaVu Sans',Arial,sans-serif;font-size:10.5px;color:#1f2937}
h1{font-size:20px;color:#0f3d6e;border-bottom:3px solid #e4572e;padding-bottom:4px;margin:0 0 6px}
h2{font-size:16px;color:#fff;background:#0f3d6e;padding:6px 9px;margin:0 0 4px}h3{font-size:12.5px;color:#0f3d6e;margin:8px 0 3px;border-left:5px solid #e4572e;padding-left:6px}
section{page-break-before:always}.fecha{font-weight:bold;color:#e4572e;margin:2px 0 6px}
table{border-collapse:collapse;width:100%;margin:4px 0;font-size:9.5px}th{background:#dbe5f1;text-align:left;padding:4px}td{border:1px solid #d1d5db;padding:3px 5px;vertical-align:top}
td.n{white-space:nowrap}.tot td{font-size:10.5px}.big td{background:#fde8e1;font-weight:bold;font-size:12px}.ref td{color:#555;font-size:9px;background:#f8fafc}
.warn{background:#fff7ed;border-left:4px solid #f59e0b;padding:5px 8px}.opt{border:1px solid #e5e7eb;padding:4px 8px 6px;margin:6px 0;break-inside:avoid}a{color:#1d4ed8}"""
html=f"""<!DOCTYPE html><html lang=es><head><meta charset=utf-8><title>Casos por fecha – Velopark 2027</title><style>{css}</style></head><body>
<h1>Viaje FuelTech Velopark 2027 · Un caso por fecha: vuelos + entradas</h1>
<p>Mendoza (MDZ) ⇄ Porto Alegre (POA), 1 adulto, clase económica, precios finales con impuestos en USD (Google Flights, consulta 12/12/2026), sin valija despachada. Entradas: precios de referencia del Festival FT 2026 (los de 2027 aún no se publicaron), tipo de cambio R$ 5,70 = USD 1. No se realizó ninguna compra.</p>
<h3>Resumen</h3><table><tr><th>Etapa</th><th>Fechas</th><th>Mejor vuelo i/v</th><th>Vuelos + tribuna</th><th>Vuelos + boxes</th></tr>{res_rows}</table>
<p><b>Entradas (referencia 2026):</b> tribuna "Arquibancada Solidária" R$ 10 por día o R$ 15 el pase de 4 días (jue–dom); área de boxes pase de 6 días R$ 85 (según lote); Lounge VIP BR Sport + Box sábado/domingo sin precio publicado. Menores de 5 años gratis; media entrada por ley. Venta en autodromofueltech.com.br.</p>
<p><b>Cómo leer cada caso:</b> la Opción A es la combinación más barata encontrada; la Opción B es la mejor alternativa (en general, regreso el domingo a la noche después de las finales, lo que ahorra una noche de hotel). Los billetes separados (p. ej., JetSMART + LATAM) no protegen la conexión: por eso se dejó noche previa o margen amplio entre vuelos.</p>
{''.join(cases)}</body></html>"""
open('/tmp/claude-0/s/014409031616/scratchpad/casos.html','w').write(html)
for r in resumen: print(r)
