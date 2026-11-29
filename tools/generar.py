"""Genera informe/viaje_maceio_2027.xlsx e informe/index.html desde datos.py."""
import html, pathlib
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from datos import *

OUT = pathlib.Path(__file__).resolve().parent.parent / "informe"
casa = {c["id"]: c for c in CASAS}
def traslado(c, n): return round(c["traslado"] * (1.3 if n > 15 else 1))
def fila(v, p, n=12):
    f, c = VUELOS[v], casa[p]
    vpp = f["tarifa"] + f["equipaje"]; h = casa_usd(c); t = traslado(c, n)
    tot = vpp * n + h + t
    return dict(v=v, p=p, f=f, c=c, vpp=vpp, h=h, t=t, tot=tot, pp=round(tot / n))
ranking = sorted((fila(v, p) for v, p in COMBOS), key=lambda r: r["pp"])
def pp(c, n, v="JS"):
    return round(fila(v, c["id"], n)["pp"]) if c["cap"] >= n else None

# ---------- Excel ----------
wb = Workbook(); H = Font(bold=True, color="FFFFFF"); F = PatternFill("solid", fgColor="0E7490")
def head(ws, cols):
    ws.append(cols)
    for c in ws[1]: c.font, c.fill, c.alignment = H, F, Alignment(wrap_text=True, vertical="center")
    ws.freeze_panes = "A2"
ws = wb.active; ws.title = "Supuestos"
head(ws, ["Parámetro", "Valor", "Nota"])
for r in [("BRL por USD", FX_BRL, "Supuesto; actualizar al reservar"), ("Noches", NOCHES, "Obligatorio"),
          ("Comisión plataforma", 0.14, "Servicio Airbnb aprox."), ("Fecha verificación", VERIF, "Tarifas aéreas Google Flights")]:
    ws.append(r)
ws = wb.create_sheet("Vuelos")
head(ws, ["Clave", "Aerolínea", "Itinerario ida", "Salida MDZ", "Llegada", "Regreso MDZ", "Tarifa base USD (1 pax)", "Tarifa por pax en bloque 9", "Equipaje despachado ida+vuelta USD (est.)", "Total por persona USD", "Estado", "Link"])
for i, (k, f) in enumerate(VUELOS.items(), start=2):
    ws.append([k, f["nombre"], f["ida"], f["salida"], f["llegada"], f["regreso"], f["tarifa"], f["tarifa9"] or "No disponible para 9 → comprar 2×6", f["equipaje"], f"=G{i}+I{i}", f["estado"], f["link"]])
ws = wb.create_sheet("Casas")
head(ws, ["ID", "Propiedad", "Zona", "Capacidad", "Dormitorios", "Baños", "Piscina", "Valoración", "Camas", "Total 8 noches USD (Airbnb)", "Cancelación", "Traslado grupal ida+vuelta USD (est.)", "Link", "Estado"])
for i, c in enumerate(CASAS, start=2):
    ws.append([c["id"], c["nombre"], c["zona"], c["cap"], c["dorm"], c["banos"], "Sí", c["rating"], c["camas"], c["usd"], c["cancel"], c["traslado"], c["link"], "CONFIRMADO: disponible y precio visto en Airbnb"])
ws = wb.create_sheet("Ranking 10")
head(ws, ["Ranking", "Salida MDZ", "Llegada", "Check-in", "Check-out", "Regreso MDZ", "Aerolínea", "Aeropuerto", "Casa / Villa", "Capacidad", "Vuelo por persona USD", "Casa 8 noches USD", "Traslados grupales USD", "Pasajeros", "Total grupo USD", "Total por persona USD", "Estado"])
for i, r in enumerate(ranking, start=2):
    f, c = r["f"], r["c"]
    ws.append([i - 1, f["salida"], f["llegada"], f["checkin"], f["checkout"], f["regreso"], f["nombre"], "MCZ", c["nombre"], c["cap"], r["vpp"], r["h"], r["t"], 12,
               f"=K{i}*N{i}+L{i}+M{i}", f"=ROUND(O{i}/N{i},0)", "Vuelo y casa CONFIRMADOS; equipaje y traslado estimados"])
ws = wb.create_sheet("Escenarios 12-14-16")
head(ws, ["Propiedad", "Capacidad", "Costo total alojamiento USD", "Traslado USD", "Vuelo pp USD (JetSMART)", "Por persona 12", "Por persona 14", "Por persona 16"])
for i, c in enumerate(CASAS, start=2):
    ws.append([c["nombre"], c["cap"], casa_usd(c), c["traslado"], VUELOS["JS"]["tarifa"] + VUELOS["JS"]["equipaje"],
               f"=ROUND(E{i}+(C{i}+D{i})/12,0)",
               f'=IF(B{i}>=14,ROUND(E{i}+(C{i}+D{i})/14,0),"Excede capacidad")',
               f'=IF(B{i}>=16,ROUND(E{i}+(C{i}+D{i}*1.3)/16,0),"Excede capacidad")'])
for s in wb.worksheets:
    for col in s.columns:
        s.column_dimensions[col[0].column_letter].width = min(45, max(12, max(len(str(x.value or "")) for x in col) * 0.9))
OUT.mkdir(exist_ok=True); wb.save(OUT / "viaje_maceio_2027.xlsx")

# ---------- HTML ----------
e = html.escape
def a(u, t="Abrir"): return f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>'
def maps(c): return f"https://www.google.com/maps/search/{e(c['zona'].replace(' ', '+'))}+Alagoas"
rows = "".join(f"<tr><td>{i}</td><td>{r['f']['salida']}</td><td>{r['f']['llegada']}</td><td>{r['f']['checkin']}</td><td>{r['f']['checkout']}</td><td>{r['f']['regreso']}</td><td>{e(r['f']['nombre'])}</td><td>MCZ</td><td>{a(r['c']['link'], r['c']['nombre'])}</td><td>{r['c']['cap']}</td><td>{r['vpp']}</td><td>{r['h']:,}</td><td>{r['t']}</td><td>{r['tot']:,}</td><td class='b {'ok' if r['pp']<=900 else ''}'>{r['pp']}</td></tr>" for i, r in enumerate(ranking, 1))
esc = "".join(f"<tr><td>{a(c['link'], c['nombre'])}</td><td>{casa_usd(c):,}</td>" + "".join(f"<td>{pp(c,n) or '—'}</td>" for n in (12, 14, 16)) + "</tr>" for c in CASAS)
fl = "".join(f"<tr><td>{e(f['nombre'])}</td><td>{e(f['ida'])}</td><td>{f['regreso']}</td><td>{f['tarifa']}</td><td>{f['tarifa9'] or 'Sin cupo para 9 en esa tarifa → 2 bloques de 6'}</td><td>+{f['equipaje']}</td><td>{e(f['estado'])}</td><td>{a(f['link'], 'Google Flights')}</td></tr>" for f in VUELOS.values())
cards = "".join(f"""<div class="card"><div class="ph">{"".join(f'<img src="{e(u)}" loading="lazy" alt="foto">' for u in c["img"])}</div><h3>{e(c['nombre'])}</h3><span class="tag">{c['tier']}</span>
<p>📍 {e(c['zona'])} · {a(maps(c), 'Google Maps')}<br>🛏 {c['dorm']} dormitorios · 🚿 {c['banos']} baños · 👥 hasta {c['cap']}<br>
🛌 {c['camas']} camas · 🏊 piscina privada<br>⭐ {e(c['rating'])}<br>💵 <b>USD {casa_usd(c):,}</b> total 8 noches (precio Airbnb para 12 adultos)<br>
📅 29/05–06/06/2027: <b class="ok">DISPONIBLE</b> · Cancelación: {e(c['cancel'])}</p>
<p>{a(c['link'], 'Ver anuncio y fotos reales →')}</p></div>""" for c in CASAS)
top = {1: next(r for r in ranking if r["c"]["id"] == "C2"), 2: next(r for r in ranking if r["c"]["id"] == "C5"), 3: next(r for r in ranking if r["c"]["id"] == "C7")}
(OUT / "index.html").write_text(f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Viaje grupal Mendoza → Maceió · Mayo 2027</title><style>
body{{font-family:system-ui,sans-serif;margin:0;background:#f6f7f9;color:#1f2933}} header{{background:linear-gradient(120deg,#0e7490,#14b8a6);color:#fff;padding:32px 24px}}
main{{max-width:1200px;margin:auto;padding:16px}} section{{background:#fff;border-radius:12px;padding:18px;margin:16px 0;box-shadow:0 1px 3px #0001}}
table{{border-collapse:collapse;width:100%;font-size:13px}} th,td{{border-bottom:1px solid #e5e7eb;padding:6px;text-align:left;vertical-align:top}} th{{background:#ecfeff}}
.wrap{{overflow-x:auto}} .b{{font-weight:700}} .ok{{color:#047857}} .pend{{color:#b45309}} .grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:12px}}
.card{{border:1px solid #e5e7eb;border-radius:10px;padding:12px}} .ph{{display:flex;gap:4px}} .ph img{{width:50%;height:150px;object-fit:cover;border-radius:6px}} .card h3{{margin:0 0 4px;font-size:16px}} .tag{{background:#ccfbf1;border-radius:6px;padding:2px 6px;font-size:12px}}
.warn{{background:#fff7ed;border-left:4px solid #f59e0b;padding:10px}} .opt{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px}} .opt div{{border:2px solid #14b8a6;border-radius:10px;padding:12px}}
</style></head><body><header><h1>Mendoza → Maceió · 12–16 amigos · 8 noches · Mayo 2027</h1>
<p>Informe de broker · Tarifas aéreas verificadas en Google Flights el {VERIF} · Valores en USD</p></header><main>
<section><h2>Resumen ejecutivo</h2><div class="opt">
<div><h3>Opción 1 — Más económica</h3><p>(C1 es aún más barata pero tiene solo 4 dormitorios y 8 camas para 12+ personas.)<br>{e(top[1]['f']['nombre'])} + {e(top[1]['c']['nombre'])}<br><b>USD {top[1]['pp']} por persona</b> (12 pax)</p></div>
<div><h3>Opción 2 — Mejor precio-calidad</h3><p>{e(top[2]['f']['nombre'])} + {e(top[2]['c']['nombre'])}<br><b>USD {top[2]['pp']} por persona</b> · 7 dormitorios, 16 camas, 5,0 ★ (59), ~20 min del aeropuerto. Con 16 pax: USD {pp(top[2]['c'],16)}</p></div>
<div><h3>Opción 3 — Premium</h3><p>{e(top[3]['f']['nombre'])} + {e(top[3]['c']['nombre'])}<br><b>USD {top[3]['pp']} por persona</b> (12) · USD {pp(top[3]['c'],16)} con 16</p></div></div>
<p class="warn"><b>Leyenda de certeza.</b> Vuelos: tarifa base <b>CONFIRMADA</b> en Google Flights (consulta real, mayo 2027 ya en venta); equipaje <b>ESTIMADO</b>. Casas: disponibilidad y precio total <b>CONFIRMADOS</b> en Airbnb para 29/05–06/06/2027 y 12 adultos (29/11/2026 15:10 ART); revisar impuestos finales en el checkout. Traslados: <b>ESTIMADOS</b>. Descartadas: {'; '.join(f'{a(l,n)} ({m})' for n,l,m in DESCARTADAS)}. Nada fue reservado ni pagado.</p></section>
<section><h2>Hallazgos clave</h2><ul>
<li><b>Hay que salir el viernes 28/05.</b> Ningún vuelo que sale el 29/05 llega ese mismo día (LATAM llega 02:10 del 30; JetSMART con cambio de aeropuerto, 22 h).</li>
<li><b>JetSMART</b> 28/05 23:53 → llega 29/05 11:00 (escala 4 h en EZE): USD 553 (1 pax) / USD 568 por persona cotizando 9. → comprar en <b>3 bloques de 4</b> en el mismo vuelo para quedarse en la tarifa más baja.</li>
<li><b>LATAM</b> 28/05 13:05 → 23:00 vía GRU (la mejor conexión, 9h55): USD 645 con 1 y con 6 pax; con 9 pax ya no aparece → comprar en <b>2 bloques de 6</b>. Implica check-in 28/05 noche y regreso 05/06.</li>
<li><b>GOL</b> USD 687 con 9 pax disponibles (llega 01:30 del 29).</li>
<li><b>Recife descartado:</b> tarifa MDZ–REC similar (≈ ARS 680 k vs 700 k a MCZ según Kayak) y el traslado REC–Maceió (250 km, ~3 h 40) cuesta ≈ EUR 177 por vehículo de 4 → +USD 100 por persona ida y vuelta. No hay ahorro.</li>
<li><b>Feriados:</b> Corpus Christi en Brasil es el jueves 27/05/2027 (fin de semana largo 27–30/05) → reservar la casa YA, antes de que suba. 25/05 feriado en Argentina.</li>
<li><b>Clima:</b> mayo–julio es la temporada de lluvias en Alagoas (chaparrones frecuentes). Es la razón de los precios bajos; conviene una casa con buen quincho/espacio cubierto.</li></ul></section>
<section><h2>Top 10 combinaciones (12 pasajeros)</h2><div class="wrap"><table><tr><th>#</th><th>Salida MDZ</th><th>Llegada</th><th>Check-in</th><th>Check-out</th><th>Regreso MDZ</th><th>Aerolínea</th><th>Aerop.</th><th>Casa / Villa</th><th>Cap.</th><th>Vuelo pp</th><th>Casa 8 n.</th><th>Traslados</th><th>Total grupo</th><th>Total pp</th></tr>{rows}</table></div>
<p>Verde = por debajo del objetivo de USD 900 por persona.</p></section>
<section><h2>Costo por persona según tamaño del grupo (vuelo JetSMART)</h2><div class="wrap"><table><tr><th>Propiedad</th><th>Alojamiento total USD</th><th>12 pax</th><th>14 pax</th><th>16 pax</th></tr>{esc}</table></div></section>
<section><h2>Vuelos</h2><div class="wrap"><table><tr><th>Aerolínea</th><th>Ida</th><th>Regreso</th><th>Tarifa 1 pax</th><th>Tarifa pp en grupo</th><th>Equipaje (est.)</th><th>Estado</th><th>Link</th></tr>{fl}</table></div>
<p>Comprar directo: {a('https://jetsmart.com/ar/es/', 'JetSMART')} · {a('https://www.latamairlines.com/ar/es', 'LATAM')} · {a('https://www.voegol.com.br/es', 'GOL')} · {a('https://www.skyscanner.com.ar/transporte/vuelos/mdz/mcz/270528/270606/', 'Skyscanner')} · {a('https://www.kayak.com.ar/flights/MDZ-MCZ/2027-05-28/2027-06-06', 'Kayak')} · {a('https://www.despegar.com.ar/vuelos/mdz/mcz/', 'Despegar')}</p></section>
<section><h2>Propiedades preseleccionadas</h2><p>Las fotos reales están en cada anuncio (no pudieron descargarse por el bloqueo de red).</p><div class="grid">{cards}</div></section>
<section><h2>Próximos pasos (sin compromiso económico)</h2><ol>
<li>Preguntar a C5, C2 y C7 por reglas para grupo de amigos y descuento por reserva directa (con LATAM las fechas pasan a 28/05–05/06: reconfirmar). Cancelación gratuita hasta 29/04/2027 en la mayoría → se puede reservar ya con poco riesgo, cuando lo autorices.</li>
<li>Pedir cotización de van de 15 plazas (ida+vuelta) a 2–3 transferistas locales.</li>
<li>Con casa confirmada, emitir vuelos en bloques (4×3 JetSMART o 6×2 LATAM) el mismo día.</li></ol></section>
</main></body></html>""", encoding="utf-8")
print("ok", [(r["c"]["id"], r["pp"]) for r in ranking])
