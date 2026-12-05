/* =========================================================
   Duru's Wiskunde (HAVO 3) — Proeftoets 203 — §3.5 Rekenen met gelijkvormigheid (3/10, oefenen)
   Bron: Noordhoff H3 Vlakke figuren (blz. 87–119; opdrachten met andere getallen, teken-opdrachten nakijkbaar gemaakt)
   Gegenereerd met tools/gen_wiskunde_h3_vlakke_figuren.py
   ========================================================= */
DURU.registerExamen({
  "id": "ex-wiskunde-vlakke-35-3",
  "hoofdstuk": 3,
  "paragraaf": "3.5",
  "titel": "Proeftoets 203 — §3.5 Rekenen met gelijkvormigheid (3/10, oefenen)",
  "vak": "Wiskunde · Hoofdstuk 3 · Vlakke figuren",
  "icoon": "📐",
  "duurMin": 30,
  "vragen": [
    {
      "type": "mc",
      "vraag": "△GHI heeft zijden van 3, 5 en 7 cm. Welke driehoek is gelijkvormig met △GHI? (zijden in cm)",
      "uitleg": "Alleen bij 7,5 – 12,5 – 17,5 zijn alle zijden met dezelfde factor vermenigvuldigd: factor 2,5.",
      "opties": [
        "7,5 – 12,5 – 19,5",
        "8 – 12,5 – 17,5",
        "7,5 – 12,5 – 17,5",
        "7,5 – 12 – 17,5"
      ],
      "antwoord": 2
    },
    {
      "type": "waaronwaar",
      "vraag": "△PQR heeft zijden van 2, 3 en 4 cm. △STU heeft zijden van 0,8, 1,6, 1,2 cm. Bewering: △PQR en △STU zijn gelijkvormig.",
      "antwoord": true,
      "uitleg": "Waar. Zet de zijden op volgorde van klein naar groot boven elkaar: 0,8 : 2 = 0,4; 1,2 : 3 = 0,4; 1,6 : 4 = 0,4. Steeds dezelfde factor, dus gelijkvormig."
    },
    {
      "type": "mc",
      "vraag": "△XYZ heeft zijden van 4, 6 en 8 cm. Welke driehoek is gelijkvormig met △XYZ? (zijden in cm)",
      "uitleg": "Alleen bij 5 – 7,5 – 10 zijn alle zijden met dezelfde factor vermenigvuldigd: factor 1,25.",
      "opties": [
        "5 – 7,5 – 10",
        "5 – 6,5 – 10",
        "6 – 7,5 – 10",
        "5 – 7,5 – 9"
      ],
      "antwoord": 0
    },
    {
      "type": "invul",
      "vraag": "De lijnstukken AD en BE snijden elkaar in C, met AB ∥ DE. AC = 8, CD = 12 en AB = 8. Bereken DE.",
      "antwoord": "12",
      "uitleg": "∠A = ∠D en ∠B = ∠E (Z-hoeken), ∠C₁ = ∠C₂ (overstaande hoeken), dus △ABC ∼ △DEC. Factor = CD : AC = 12 : 8 = 1,5. DE = 8 × 1,5 = 12.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 227 226\" width=\"227\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\"><rect x=\"0\" y=\"0\" width=\"227\" height=\"226\" rx=\"8\" fill=\"#ffffff\"/><polygon points=\"30.0,90.0 56.7,30.0 96.7,90.0\" fill=\"#fde7ef\" stroke=\"#1f2937\" stroke-width=\"2\" stroke-linejoin=\"round\"/><polygon points=\"96.7,90.0 196.7,90.0 156.7,180.0\" fill=\"#fde7ef\" stroke=\"#1f2937\" stroke-width=\"2\" stroke-linejoin=\"round\"/><polyline points=\"45.1,68.4 43.3,60.0 35.9,64.4\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"2\"/><polyline points=\"174.9,126.6 176.7,135.0 184.1,130.6\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"2\"/><text x=\"63.3\" y=\"108.0\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">8</text><text x=\"146.7\" y=\"82.0\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">12</text><text x=\"31.5\" y=\"59.7\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">8</text><text x=\"188.5\" y=\"145.3\" text-anchor=\"middle\" font-size=\"13\" fill=\"#dc2626\">?</text><text x=\"15.1\" y=\"93.6\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">A</text><text x=\"47.4\" y=\"23.2\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">B</text><text x=\"211.6\" y=\"93.7\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">D</text><text x=\"164.1\" y=\"198.1\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">E</text><text x=\"96.7\" y=\"81.0\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">C</text><text x=\"219\" y=\"218\" text-anchor=\"end\" font-size=\"11\" fill=\"#6b7280\">niet op schaal</text></svg>"
    },
    {
      "type": "invul",
      "vraag": "△ABC is gelijkvormig met △STU (A ↔ S, B ↔ T, C ↔ U). BC = 5, AB = 11 en TU = 2. Bereken ST.",
      "antwoord": "4,4",
      "uitleg": "Factor = 2 : 5 = 0,4. ST = 11 × 0,4 = 4,4.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 176 122\" width=\"176\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"13\"><rect x=\"1\" y=\"1\" width=\"174\" height=\"120\" rx=\"8\" fill=\"#ffffff\" stroke=\"#9aa3b2\"/><rect x=\"1\" y=\"1\" width=\"106\" height=\"30\" fill=\"#fde7ef\"/><text x=\"54.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">zijden △ABC</text><line x1=\"107\" y1=\"1\" x2=\"107\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"124.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">BC</text><line x1=\"141\" y1=\"1\" x2=\"141\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"158.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">AB</text><rect x=\"1\" y=\"31\" width=\"106\" height=\"30\" fill=\"#fde7ef\"/><text x=\"54.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">zijden △STU</text><line x1=\"107\" y1=\"31\" x2=\"107\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"124.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">TU</text><line x1=\"141\" y1=\"31\" x2=\"141\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"158.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">ST</text><line x1=\"1\" y1=\"31\" x2=\"175\" y2=\"31\" stroke=\"#9aa3b2\"/><rect x=\"1\" y=\"61\" width=\"106\" height=\"30\" fill=\"#fde7ef\"/><text x=\"54.0\" y=\"81\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">lengte △ABC</text><line x1=\"107\" y1=\"61\" x2=\"107\" y2=\"91\" stroke=\"#9aa3b2\"/><text x=\"124.0\" y=\"81\" text-anchor=\"middle\" fill=\"#222\">5</text><line x1=\"141\" y1=\"61\" x2=\"141\" y2=\"91\" stroke=\"#9aa3b2\"/><text x=\"158.0\" y=\"81\" text-anchor=\"middle\" fill=\"#222\">11</text><line x1=\"1\" y1=\"61\" x2=\"175\" y2=\"61\" stroke=\"#9aa3b2\"/><rect x=\"1\" y=\"91\" width=\"106\" height=\"30\" fill=\"#fde7ef\"/><text x=\"54.0\" y=\"111\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">lengte △STU</text><line x1=\"107\" y1=\"91\" x2=\"107\" y2=\"121\" stroke=\"#9aa3b2\"/><text x=\"124.0\" y=\"111\" text-anchor=\"middle\" fill=\"#222\">2</text><line x1=\"141\" y1=\"91\" x2=\"141\" y2=\"121\" stroke=\"#9aa3b2\"/><text x=\"158.0\" y=\"111\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"1\" y1=\"91\" x2=\"175\" y2=\"91\" stroke=\"#9aa3b2\"/></svg>"
    },
    {
      "type": "invul",
      "vraag": "Kim (1,9 m lang) staat zo dat de schaduw van het hoofd samenvalt met de schaduw van de top van een zendmast. Kim staat 6 m van de zendmast; de eigen schaduw is 1,5 m lang. Bereken hoe hoog de zendmast is in meter.",
      "antwoord": "9,5",
      "uitleg": "De grote driehoek (schaduw 6 + 1,5 = 7,5 m) is gelijkvormig met de kleine (schaduw 1,5 m). Factor = 7,5 : 1,5 = 5. Hoogte = 1,9 × 5 = 9,5 m."
    },
    {
      "type": "mc",
      "vraag": "△STU heeft zijden van 5, 8 en 9 cm. Welke driehoek is gelijkvormig met △STU? (zijden in cm)",
      "uitleg": "Alleen bij 2,5 – 4 – 4,5 zijn alle zijden met dezelfde factor vermenigvuldigd: factor 0,5.",
      "opties": [
        "2,5 – 4 – 5,5",
        "1,5 – 4 – 4,5",
        "2,5 – 4 – 4,5",
        "3,5 – 4 – 4,5"
      ],
      "antwoord": 2
    },
    {
      "type": "mc",
      "vraag": "△PQR ∼ △ABC. De zijde van 10 cm in △PQR hoort bij de zijde van 20 cm in △ABC. Hoe lang is in △ABC de zijde die hoort bij de zijde van 6 cm?",
      "uitleg": "Factor = 20 : 10 = 2 (vermenigvuldigen, niet optellen!). 6 × 2 = 12 cm.",
      "opties": [
        "3 cm",
        "12 cm",
        "16 cm",
        "13 cm"
      ],
      "antwoord": 1
    },
    {
      "type": "invul",
      "vraag": "Fatima (1,5 m lang) staat zo dat de schaduw van het hoofd samenvalt met de schaduw van de top van een toren. Fatima staat 7,6 m van de toren; de eigen schaduw is 3 m lang. Bereken hoe hoog de toren is in meter.",
      "antwoord": "5,3",
      "uitleg": "De grote driehoek (schaduw 7,6 + 3 = 10,6 m) is gelijkvormig met de kleine (schaduw 3 m). Factor = 10,6 : 3 = 53/15. Hoogte = 1,5 × 53/15 = 5,3 m."
    },
    {
      "type": "waaronwaar",
      "vraag": "Als je een driehoek vergroot met factor 2, wordt de oppervlakte 4 keer zo groot.",
      "antwoord": true,
      "uitleg": "Waar. De oppervlakte wordt k² = 2² = 4 keer zo groot."
    },
    {
      "type": "mc",
      "vraag": "△ABC ∼ △STU. De zijde van 5 cm in △ABC hoort bij de zijde van 7,5 cm in △STU. Hoe lang is in △STU de zijde die hoort bij de zijde van 6 cm?",
      "uitleg": "Factor = 7,5 : 5 = 1,5 (vermenigvuldigen, niet optellen!). 6 × 1,5 = 9 cm.",
      "opties": [
        "4 cm",
        "8,5 cm",
        "10 cm",
        "9 cm"
      ],
      "antwoord": 3
    },
    {
      "type": "invul",
      "vraag": "Lieke legt een spiegel op de grond en ziet daarin de top van een vlaggenmast. De ooghoogte van Lieke is 1,4 m, de afstand van Lieke tot de spiegel is 1,2 m en van de spiegel tot de vlaggenmast 6,6 m. Bereken hoe hoog de vlaggenmast is in meter.",
      "antwoord": "7,7",
      "uitleg": "Hoek van inval = hoek van terugkaatsing en beide staan loodrecht op de grond, dus de twee driehoeken zijn gelijkvormig. Factor = 6,6 : 1,2 = 5,5. Hoogte = 1,4 × 5,5 = 7,7 m."
    },
    {
      "type": "invul",
      "vraag": "△XYZ is gelijkvormig met △KLM (X ↔ K, Y ↔ L, Z ↔ M). XZ = 9, XY = 11 en KM = 18. Bereken KL.",
      "antwoord": "22",
      "uitleg": "Factor = 18 : 9 = 2. KL = 11 × 2 = 22.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 176 122\" width=\"176\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"13\"><rect x=\"1\" y=\"1\" width=\"174\" height=\"120\" rx=\"8\" fill=\"#ffffff\" stroke=\"#9aa3b2\"/><rect x=\"1\" y=\"1\" width=\"106\" height=\"30\" fill=\"#fde7ef\"/><text x=\"54.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">zijden △XYZ</text><line x1=\"107\" y1=\"1\" x2=\"107\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"124.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">XZ</text><line x1=\"141\" y1=\"1\" x2=\"141\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"158.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">XY</text><rect x=\"1\" y=\"31\" width=\"106\" height=\"30\" fill=\"#fde7ef\"/><text x=\"54.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">zijden △KLM</text><line x1=\"107\" y1=\"31\" x2=\"107\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"124.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">KM</text><line x1=\"141\" y1=\"31\" x2=\"141\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"158.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">KL</text><line x1=\"1\" y1=\"31\" x2=\"175\" y2=\"31\" stroke=\"#9aa3b2\"/><rect x=\"1\" y=\"61\" width=\"106\" height=\"30\" fill=\"#fde7ef\"/><text x=\"54.0\" y=\"81\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">lengte △XYZ</text><line x1=\"107\" y1=\"61\" x2=\"107\" y2=\"91\" stroke=\"#9aa3b2\"/><text x=\"124.0\" y=\"81\" text-anchor=\"middle\" fill=\"#222\">9</text><line x1=\"141\" y1=\"61\" x2=\"141\" y2=\"91\" stroke=\"#9aa3b2\"/><text x=\"158.0\" y=\"81\" text-anchor=\"middle\" fill=\"#222\">11</text><line x1=\"1\" y1=\"61\" x2=\"175\" y2=\"61\" stroke=\"#9aa3b2\"/><rect x=\"1\" y=\"91\" width=\"106\" height=\"30\" fill=\"#fde7ef\"/><text x=\"54.0\" y=\"111\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">lengte △KLM</text><line x1=\"107\" y1=\"91\" x2=\"107\" y2=\"121\" stroke=\"#9aa3b2\"/><text x=\"124.0\" y=\"111\" text-anchor=\"middle\" fill=\"#222\">18</text><line x1=\"141\" y1=\"91\" x2=\"141\" y2=\"121\" stroke=\"#9aa3b2\"/><text x=\"158.0\" y=\"111\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"1\" y1=\"91\" x2=\"175\" y2=\"91\" stroke=\"#9aa3b2\"/></svg>"
    },
    {
      "type": "invul",
      "vraag": "Je vermenigvuldigt de zijden van een figuur met factor 1,5. Hoeveel keer zo groot wordt de oppervlakte?",
      "antwoord": "2,25",
      "uitleg": "Alle zijden 1,5 keer zo groot → oppervlakte 1,5² = 2,25 keer zo groot."
    },
    {
      "type": "waaronwaar",
      "vraag": "Als je een vierhoek vergroot met factor 2, wordt de oppervlakte 2 keer zo groot.",
      "antwoord": false,
      "uitleg": "Onwaar. De oppervlakte wordt k² = 2² = 4 keer zo groot, niet 2 keer."
    },
    {
      "type": "waaronwaar",
      "vraag": "△KLM heeft zijden van 4, 6 en 8 cm. △GHI heeft zijden van 2,7, 1,6, 2,4 cm. Bewering: △KLM en △GHI zijn gelijkvormig.",
      "antwoord": false,
      "uitleg": "Onwaar. Zet de zijden op volgorde van klein naar groot boven elkaar: 1,6 : 4 = 0,4; 2,4 : 6 = 0,4; 2,7 : 8 = 0,3375. Niet steeds dezelfde factor, dus niet gelijkvormig."
    },
    {
      "type": "invul",
      "vraag": "△PQR heeft oppervlakte 6 en zijde PQ = 5,7. De gelijkvormige △ABC (P ↔ A, Q ↔ B) heeft oppervlakte 150. Bereken AB.",
      "antwoord": "28,5",
      "uitleg": "150 : 6 = 25 = k², dus k = 5. AB = 5,7 × 5 = 28,5."
    },
    {
      "type": "invul",
      "vraag": "△PQR is gelijkvormig met △XYZ (P ↔ X, Q ↔ Y, R ↔ Z). PR = 9, PQ = 11 en XZ = 6,75. Bereken XY.",
      "antwoord": "8,25",
      "uitleg": "Factor = 6,75 : 9 = 0,75. XY = 11 × 0,75 = 8,25.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 192 122\" width=\"192\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"13\"><rect x=\"1\" y=\"1\" width=\"190\" height=\"120\" rx=\"8\" fill=\"#ffffff\" stroke=\"#9aa3b2\"/><rect x=\"1\" y=\"1\" width=\"106\" height=\"30\" fill=\"#fde7ef\"/><text x=\"54.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">zijden △PQR</text><line x1=\"107\" y1=\"1\" x2=\"107\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"132.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">PR</text><line x1=\"157\" y1=\"1\" x2=\"157\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"174.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">PQ</text><rect x=\"1\" y=\"31\" width=\"106\" height=\"30\" fill=\"#fde7ef\"/><text x=\"54.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">zijden △XYZ</text><line x1=\"107\" y1=\"31\" x2=\"107\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"132.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">XZ</text><line x1=\"157\" y1=\"31\" x2=\"157\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"174.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">XY</text><line x1=\"1\" y1=\"31\" x2=\"191\" y2=\"31\" stroke=\"#9aa3b2\"/><rect x=\"1\" y=\"61\" width=\"106\" height=\"30\" fill=\"#fde7ef\"/><text x=\"54.0\" y=\"81\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">lengte △PQR</text><line x1=\"107\" y1=\"61\" x2=\"107\" y2=\"91\" stroke=\"#9aa3b2\"/><text x=\"132.0\" y=\"81\" text-anchor=\"middle\" fill=\"#222\">9</text><line x1=\"157\" y1=\"61\" x2=\"157\" y2=\"91\" stroke=\"#9aa3b2\"/><text x=\"174.0\" y=\"81\" text-anchor=\"middle\" fill=\"#222\">11</text><line x1=\"1\" y1=\"61\" x2=\"191\" y2=\"61\" stroke=\"#9aa3b2\"/><rect x=\"1\" y=\"91\" width=\"106\" height=\"30\" fill=\"#fde7ef\"/><text x=\"54.0\" y=\"111\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">lengte △XYZ</text><line x1=\"107\" y1=\"91\" x2=\"107\" y2=\"121\" stroke=\"#9aa3b2\"/><text x=\"132.0\" y=\"111\" text-anchor=\"middle\" fill=\"#222\">6,75</text><line x1=\"157\" y1=\"91\" x2=\"157\" y2=\"121\" stroke=\"#9aa3b2\"/><text x=\"174.0\" y=\"111\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"1\" y1=\"91\" x2=\"191\" y2=\"91\" stroke=\"#9aa3b2\"/></svg>"
    },
    {
      "type": "invul",
      "vraag": "Wim legt een spiegel op de grond en ziet daarin de top van een vlaggenmast. De ooghoogte van Wim is 1,9 m, de afstand van Wim tot de spiegel is 1,9 m en van de spiegel tot de vlaggenmast 7 m. Bereken hoe hoog de vlaggenmast is in meter.",
      "antwoord": "7",
      "uitleg": "Hoek van inval = hoek van terugkaatsing en beide staan loodrecht op de grond, dus de twee driehoeken zijn gelijkvormig. Factor = 7 : 1,9 = 70/19. Hoogte = 1,9 × 70/19 = 7 m."
    },
    {
      "type": "mc",
      "vraag": "△GHI ∼ △KLM. De zijde van 4 cm in △GHI hoort bij de zijde van 5 cm in △KLM. Hoe lang is in △KLM de zijde die hoort bij de zijde van 6 cm?",
      "uitleg": "Factor = 5 : 4 = 1,25 (vermenigvuldigen, niet optellen!). 6 × 1,25 = 7,5 cm.",
      "opties": [
        "7 cm",
        "7,5 cm",
        "4,8 cm",
        "8,5 cm"
      ],
      "antwoord": 1
    }
  ]
});
