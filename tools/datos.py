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

# Precios CONFIRMADOS en Airbnb (total 8 noches mostrado para 12 adultos, USD, 29/05–06/06/2027), verificado 29/11/2026 15:10 ART.
M="https://a0.muscache.com/im/pictures/"
CASAS = [
  dict(id="C1", nombre="Casa de playa con piscina, cerca del mar", zona="Maceió (litoral norte)", link="https://www.airbnb.com/rooms/53702477",
       cap=16, dorm=4, camas=8, banos="3,5", rating="4,91 ★ (86 reseñas)", usd=739, cancel="Gratis hasta 28/05/2027", traslado=200, tier="Ultra-económica",
       img=[M+"hosting/Hosting-53702477/original/3beab473-a302-4a0d-b94b-9e3af328bb23.jpeg?im_w=720", M+"hosting/Hosting-53702477/original/ec12233f-2962-4db9-84fc-34657e5512a5.jpeg?im_w=720"]),
  dict(id="C2", nombre="Casa 6 dormitorios en Ipioca (Lot. Sauaçuhy)", zona="Ipioca, Maceió", link="https://www.airbnb.com/rooms/37360313",
       cap=16, dorm=6, camas=15, banos="6", rating="4,8 ★ (15 reseñas)", usd=1584, cancel="No visible – consultar", traslado=200, tier="Económica",
       img=[M+"17278932-f1b6-40dd-9517-ebb1b3c0a293.jpg?im_w=720", M+"37937b12-e85c-4262-a61f-8bfdfda80576.jpg?im_w=720"]),
  dict(id="C3", nombre="Casa junto al mar – Paripueira (piscina + jacuzzi)", zona="Paripueira", link="https://www.airbnb.com/rooms/31201700",
       cap=15, dorm=5, camas=13, banos="4", rating="4,91 ★ (22 reseñas)", usd=1972, cancel="Gratis hasta 29/04/2027", traslado=200, tier="Media",
       img=[M+"2104364d-9383-454c-b98d-d4960fb7ce34.jpg?im_w=720", M+"4992e908-7dff-4096-99ad-42d512a9faa8.jpg?im_w=720"]),
  dict(id="C4", nombre="5 suites, piscina y sauna, 300 m de la playa", zona="Praia do Francês", link="https://www.airbnb.com/rooms/48121729",
       cap=14, dorm=5, camas=10, banos="5", rating="4,75 ★ (28 reseñas)", usd=2157, cancel="Gratis hasta 24/05/2027", traslado=170, tier="Media",
       img=[M+"miso/Hosting-48121729/original/956ff0ce-2e60-4085-b3ff-b6cc19b777f5.jpeg?im_w=720", M+"miso/Hosting-48121729/original/ec189348-b8fd-438b-97e9-737d82e55df4.jpeg?im_w=720"]),
  dict(id="C5", nombre="Mansión 7 dormitorios, 16 camas", zona="Barra de São Miguel / Praia do Francês", link="https://www.airbnb.com/rooms/1063087529865701706",
       cap=16, dorm=7, camas=16, banos="6", rating="5,0 ★ (59 reseñas)", usd=2299, cancel="Gratis hasta 29/04/2027", traslado=170, tier="Mejor precio-calidad",
       img=[M+"hosting/Hosting-U3RheVN1cHBseUxpc3Rpbmc6MTA2MzA4NzUyOTg2NTcwMTcwNg%3D%3D/original/e131ea08-c938-47aa-9daa-6c735b1112ff.jpeg?im_w=720", M+"hosting/Hosting-U3RheVN1cHBseUxpc3Rpbmc6MTA2MzA4NzUyOTg2NTcwMTcwNg%3D%3D/original/4f239643-5562-4344-b6d0-6d97feb9f4bc.jpeg?im_w=720"]),
  dict(id="C6", nombre="Tabuba Beach: Familia, Sol y Mar (hasta 24)", zona="Praia de Tabuba – Barra de Sto. Antônio", link="https://www.airbnb.com/rooms/33285090",
       cap=24, dorm=5, camas=15, banos="6", rating="5,0 ★ (22 reseñas)", usd=2399, cancel="Gratis hasta 29/04/2027", traslado=260, tier="Media",
       img=[M+"4e56433c-416f-4209-9165-b183416350f7.jpg?im_w=720", M+"f607be2c-e383-4a17-81bd-2df5fa92627a.jpg?im_w=720"]),
  dict(id="C7", nombre="Casablanca – Lujo 6 suites frente al mar (Starlink)", zona="Tabuba – Barra de Sto. Antônio", link="https://www.airbnb.com/rooms/750560333377156594",
       cap=16, dorm=6, camas=9, banos="7", rating="4,97 ★ (72 reseñas) · Superanfitriona", usd=3718, cancel="Gratis hasta 29/04/2027", traslado=260, tier="Premium",
       img=[M+"hosting/Hosting-750560333377156594/original/3c3ba7b6-ebc9-4101-b239-5cb312f4360a.jpeg?im_w=720", M+"hosting/Hosting-750560333377156594/original/bdf2f047-324d-462e-a005-3e04012b88e2.jpeg?im_w=720"]),
]
DESCARTADAS = [("Casa 02 / Villa.sauah – Ipioca, 6 dorm., 4,99 ★ (78)", "https://www.airbnb.com/rooms/29568474", "NO disponible en las fechas"),
               ("Casa Mare – Ipioca, 4 dorm.", "https://www.airbnb.com/rooms/45909918", "NO disponible y solo 9 huéspedes"),
               ("Ipioca Hibiscus 6 qt 18 guests", "https://www.airbnb.com/rooms/1299264514397669248", "Anuncio sin datos (posiblemente dado de baja)")]
NOCHES = 8
def casa_usd(c): return c["usd"]
COMBOS = [("JS",c) for c in ("C1","C2","C3","C4","C5","C6","C7")] + [("LA","C2"),("LA","C5"),("LA","C7")]
