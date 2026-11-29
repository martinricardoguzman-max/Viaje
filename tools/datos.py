"""Datos de la investigación (verificación: 2026-11-29 ~17:30-18:05 UTC). Fuente vuelos: Google Flights (1 adulto, USD, tarifa base)."""
VERIF = "29/11/2026 15:00–15:05 hs ART"
FX_BRL = 5.40  # BRL por USD (supuesto)

VUELOS = {
  "JS": dict(nombre="JetSMART (vía EZE)", ida="Vie 28/05 23:53 MDZ → Sáb 29/05 11:00 MCZ (1 escala EZE, 11h07)",
             salida="28/05/2027", llegada="29/05/2027", regreso="06/06/2027", tarifa=553, tarifa9=568,
             equipaje=90, estado="CONFIRMADO en Google Flights (tarifa base); equipaje ESTIMADO",
             link="https://www.google.com/travel/flights?q=Flights%20to%20MCZ%20from%20MDZ%20on%202027-05-28%20through%202027-06-06&curr=USD",
             checkin="29/05/2027", checkout="06/06/2027"),
  "LA": dict(nombre="LATAM (vía GRU)", ida="Vie 28/05 13:05 MDZ → 23:00 MCZ (1 escala GRU, 9h55)",
             salida="28/05/2027", llegada="28/05/2027", regreso="05/06/2027", tarifa=645, tarifa9=None,
             equipaje=80, estado="CONFIRMADO en Google Flights (1 y 6 pax a USD 645); equipaje ESTIMADO",
             link="https://www.google.com/travel/flights?q=Flights%20to%20MCZ%20from%20MDZ%20on%202027-05-28%20through%202027-06-05&curr=USD",
             checkin="28/05/2027", checkout="05/06/2027"),
  "G3": dict(nombre="GOL (vía GRU)", ida="Vie 28/05 14:00 MDZ → 01:30 (+1) MCZ (1 escala GRU, 11h30)",
             salida="28/05/2027", llegada="29/05/2027", regreso="06/06/2027", tarifa=687, tarifa9=687,
             equipaje=70, estado="CONFIRMADO en Google Flights (1 y 9 pax a USD 687); equipaje ESTIMADO",
             link="https://www.google.com/travel/flights?q=Flights%20to%20MCZ%20from%20MDZ%20on%202027-05-28%20through%202027-06-06&curr=USD",
             checkin="29/05/2027", checkout="06/06/2027"),
}

# Precio por noche ESTIMADO (BRL, temporada baja mayo + recargo fin de semana largo Corpus Christi 27-30/05).
# limpieza y comisión plataforma (~14%) incluidas en el total.
CASAS = [
  dict(id="P1", nombre="Casa junto al mar – Paripueira", zona="Paripueira", link="https://www.airbnb.com/rooms/31201700",
       cap=15, dorm=5, banos="s/d", playa="Contigua a la Praia de Paripueira", piscina="Sí + jacuzzi", rating="s/d",
       noche=1300, limpieza=500, traslado=200, tier="Económica"),
  dict(id="P2", nombre="Tabuba Beach: Familia, Sol y Mar (hasta 24)", zona="Praia de Tabuba – Barra de Sto. Antônio", link="https://www.airbnb.com/rooms/33285090",
       cap=24, dorm=5, banos="6", playa="Frente a playa de Tabuba", piscina="Sí", rating="Anfitriona Karoline, 7 años",
       noche=1400, limpieza=500, traslado=260, tier="Económica"),
  dict(id="P8", nombre="5 suites, piscina, sauna, 300 m de la playa", zona="Praia do Francês", link="https://www.airbnb.com/rooms/48121729",
       cap=15, dorm=5, banos="5+", playa="300 m", piscina="Sí + sauna", rating="s/d",
       noche=1500, limpieza=500, traslado=170, tier="Media"),
  dict(id="P7", nombre="Vila Ipioca – casa frente al mar con piscina", zona="Ipioca (Maceió)", link="https://airbnb.com/h/vilaipioca",
       cap=16, dorm=4, banos="s/d", playa="Frente al mar", piscina="Sí", rating="s/d",
       noche=1600, limpieza=500, traslado=200, tier="Media"),
  dict(id="P3", nombre="Ipioca Hibiscus 6 qt 18 guests pool top", zona="Cond. Hibiscus Beach Club – Ipioca", link="https://www.airbnb.com/rooms/1299264514397669248",
       cap=18, dorm=6, banos="4,5", playa="Acceso por beach club del condominio", piscina="Sí", rating="s/d",
       noche=1700, limpieza=600, traslado=200, tier="Media"),
  dict(id="P5", nombre="Casa 6 quartos Ipioca (anfitriona Carla)", zona="Ipioca (Maceió)", link="https://www.airbnb.com/rooms/37360313",
       cap=16, dorm=6, banos="6", playa="s/d (verificar)", piscina="s/d", rating="4,83 ★ (12 reseñas)",
       noche=1800, limpieza=600, traslado=200, tier="Media-alta"),
  dict(id="P6", nombre="Casarão da Praia 6 Suítes com Ar", zona="Barra de São Miguel", link="https://www.gites.fr/gites_casarao-da-praia-6-suites-com-ar_barra-de-sao-miguel_h7821229_it.htm",
       cap=14, dorm=6, banos="6", playa="s/d (verificar)", piscina="Sí, privada", rating="s/d",
       noche=1800, limpieza=600, traslado=170, tier="Media-alta"),
  dict(id="P4", nombre="Casa 02 / Villa.sauah", zona="Lot. Sauaçuhy – Ipioca", link="https://www.airbnb.com/rooms/29568474",
       cap=16, dorm=6, banos="5,5", playa="Cerca de la playa, vista al mar", piscina="s/d (verificar)", rating="Superanfitriona Renata, 8 años",
       noche=1900, limpieza=600, traslado=200, tier="Media-alta"),
  dict(id="P9", nombre="Casablanca – Lujo 6 suites frente a la playa (Starlink)", zona="Tabuba – Barra de Sto. Antônio", link="https://www.airbnb.com/rooms/750560333377156594",
       cap=16, dorm=6, banos="7", playa="Frente al mar, piscina elevada", piscina="Sí, elevada vista mar", rating="Superanfitriona Teresinha",
       noche=2800, limpieza=700, traslado=260, tier="Premium"),
  dict(id="P10", nombre="Casas Flamboyant – 8 suites a 50 m de la playa", zona="São Miguel dos Milagres", link="https://www.airbnb.com/sao-miguel-dos-milagres-brazil/stays/beach-houses",
       cap=16, dorm=8, banos="8", playa="50 m", piscina="s/d", rating="s/d",
       noche=3000, limpieza=800, traslado=450, tier="Premium"),
]
NOCHES = 8
def casa_usd(c):
    return round((c["noche"]*NOCHES*1.14 + c["limpieza"]) / FX_BRL)

COMBOS = [("JS","P1"),("JS","P2"),("JS","P8"),("JS","P7"),("JS","P3"),("LA","P1"),("JS","P4"),("JS","P6"),("LA","P4"),("LA","P9")]
