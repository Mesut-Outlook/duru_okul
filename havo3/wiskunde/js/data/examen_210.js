/* =========================================================
   Duru's Wiskunde (HAVO 3) — Proeftoets 210 — §3.5 Rekenen met gelijkvormigheid (10/10, eindniveau)
   Bron: Noordhoff H3 Vlakke figuren (blz. 87–119; opdrachten met andere getallen, teken-opdrachten nakijkbaar gemaakt)
   Gegenereerd met tools/gen_wiskunde_h3_vlakke_figuren.py
   ========================================================= */
DURU.registerExamen({
  "id": "ex-wiskunde-vlakke-35-10",
  "hoofdstuk": 3,
  "paragraaf": "3.5",
  "titel": "Proeftoets 210 — §3.5 Rekenen met gelijkvormigheid (10/10, eindniveau)",
  "vak": "Wiskunde · Hoofdstuk 3 · Vlakke figuren",
  "icoon": "📐",
  "duurMin": 30,
  "vragen": [
    {
      "type": "mc",
      "vraag": "△PQR heeft zijden van 7, 8 en 9 cm. Welke driehoek is gelijkvormig met △PQR? (zijden in cm)",
      "uitleg": "Alleen bij 28 – 32 – 36 zijn alle zijden met dezelfde factor vermenigvuldigd: factor 4.",
      "opties": [
        "28 – 33 – 36",
        "29 – 32 – 36",
        "28 – 34 – 36",
        "28 – 32 – 36"
      ],
      "antwoord": 3
    },
    {
      "type": "invul",
      "vraag": "△XYZ heeft oppervlakte 10 en zijde XY = 6,8. De gelijkvormige △ABC (X ↔ A, Y ↔ B) heeft oppervlakte 40. Bereken AB.",
      "antwoord": "13,6",
      "uitleg": "40 : 10 = 4 = k², dus k = 2. AB = 6,8 × 2 = 13,6."
    },
    {
      "type": "mc",
      "vraag": "△GHI ∼ △DEF. De zijde van 9 cm in △GHI hoort bij de zijde van 22,5 cm in △DEF. Hoe lang is in △DEF de zijde die hoort bij de zijde van 4 cm?",
      "uitleg": "Factor = 22,5 : 9 = 2,5 (vermenigvuldigen, niet optellen!). 4 × 2,5 = 10 cm.",
      "opties": [
        "17,5 cm",
        "11 cm",
        "10 cm",
        "1,6 cm"
      ],
      "antwoord": 2
    },
    {
      "type": "invul",
      "vraag": "De lijnstukken KN en LO snijden elkaar in S, met KL ∥ NO. KS = 7, SN = 3,5 en KL = 5. Bereken NO.",
      "antwoord": "2,5",
      "uitleg": "∠K = ∠N en ∠L = ∠O (Z-hoeken), ∠S₁ = ∠S₂ (overstaande hoeken), dus △KLS ∼ △NOS. Factor = SN : KS = 3,5 : 7 = 0,5. NO = 5 × 0,5 = 2,5.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 293 226\" width=\"293\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\"><rect x=\"0\" y=\"0\" width=\"293\" height=\"226\" rx=\"8\" fill=\"#ffffff\"/><polygon points=\"30.0,130.0 92.2,30.0 185.6,130.0\" fill=\"#fde7ef\" stroke=\"#1f2937\" stroke-width=\"2\" stroke-linejoin=\"round\"/><polygon points=\"185.6,130.0 263.3,130.0 232.2,180.0\" fill=\"#fde7ef\" stroke=\"#1f2937\" stroke-width=\"2\" stroke-linejoin=\"round\"/><polyline points=\"61.7,88.6 61.1,80.0 53.2,83.3\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"2\"/><polyline points=\"247.2,146.4 247.8,155.0 255.7,151.7\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"2\"/><text x=\"107.8\" y=\"148.0\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">7</text><text x=\"224.4\" y=\"122.0\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">3,5</text><text x=\"50.1\" y=\"78.1\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">5</text><text x=\"258.8\" y=\"166.9\" text-anchor=\"middle\" font-size=\"13\" fill=\"#dc2626\">?</text><text x=\"15.1\" y=\"136.5\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">K</text><text x=\"83.5\" y=\"22.8\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">L</text><text x=\"278.2\" y=\"136.7\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">N</text><text x=\"243.9\" y=\"194.4\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">O</text><text x=\"185.6\" y=\"121.0\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">S</text><text x=\"285\" y=\"218\" text-anchor=\"end\" font-size=\"11\" fill=\"#6b7280\">niet op schaal</text></svg>"
    },
    {
      "type": "waaronwaar",
      "vraag": "Als je een vierhoek vergroot met factor 3, wordt de oppervlakte 9 keer zo groot.",
      "antwoord": true,
      "uitleg": "Waar. De oppervlakte wordt k² = 3² = 9 keer zo groot."
    },
    {
      "type": "waaronwaar",
      "vraag": "△GHI heeft zijden van 5, 6 en 7 cm. △STU heeft zijden van 9, 8, 10,5 cm. Bewering: △GHI en △STU zijn gelijkvormig.",
      "antwoord": false,
      "uitleg": "Onwaar. Zet de zijden op volgorde van klein naar groot boven elkaar: 8 : 5 = 1,6; 9 : 6 = 1,5; 10,5 : 7 = 1,5. Niet steeds dezelfde factor, dus niet gelijkvormig."
    },
    {
      "type": "waaronwaar",
      "vraag": "Als je een tekening vergroot met factor 3, wordt de oppervlakte 3 keer zo groot.",
      "antwoord": false,
      "uitleg": "Onwaar. De oppervlakte wordt k² = 3² = 9 keer zo groot, niet 3 keer."
    },
    {
      "type": "invul",
      "vraag": "△DEF heeft oppervlakte 6 en zijde DE = 3,6. De gelijkvormige △GHI (D ↔ G, E ↔ H) heeft oppervlakte 96. Bereken GH.",
      "antwoord": "14,4",
      "uitleg": "96 : 6 = 16 = k², dus k = 4. GH = 3,6 × 4 = 14,4."
    },
    {
      "type": "mc",
      "vraag": "△PQR ∼ △KLM. De zijde van 7 cm in △PQR hoort bij de zijde van 8,75 cm in △KLM. Hoe lang is in △KLM de zijde die hoort bij de zijde van 4 cm?",
      "uitleg": "Factor = 8,75 : 7 = 1,25 (vermenigvuldigen, niet optellen!). 4 × 1,25 = 5 cm.",
      "opties": [
        "5,75 cm",
        "6 cm",
        "3,2 cm",
        "5 cm"
      ],
      "antwoord": 3
    },
    {
      "type": "invul",
      "vraag": "Ruben (1,8 m lang) staat zo dat de schaduw van het hoofd samenvalt met de schaduw van de top van een paal. Ruben staat 13,7 m van de paal; de eigen schaduw is 1,8 m lang. Bereken hoe hoog de paal is in meter.",
      "antwoord": "15,5",
      "uitleg": "De grote driehoek (schaduw 13,7 + 1,8 = 15,5 m) is gelijkvormig met de kleine (schaduw 1,8 m). Factor = 15,5 : 1,8 = 155/18. Hoogte = 1,8 × 155/18 = 15,5 m."
    },
    {
      "type": "invul",
      "vraag": "△DEF is gelijkvormig met △PQR (D ↔ P, E ↔ Q, F ↔ R). DE = 9, DF = 6 en PQ = 18. Bereken PR.",
      "antwoord": "12",
      "uitleg": "Factor = 18 : 9 = 2. PR = 6 × 2 = 12.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 176 122\" width=\"176\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"13\"><rect x=\"1\" y=\"1\" width=\"174\" height=\"120\" rx=\"8\" fill=\"#ffffff\" stroke=\"#9aa3b2\"/><rect x=\"1\" y=\"1\" width=\"106\" height=\"30\" fill=\"#fde7ef\"/><text x=\"54.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">zijden △DEF</text><line x1=\"107\" y1=\"1\" x2=\"107\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"124.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">DE</text><line x1=\"141\" y1=\"1\" x2=\"141\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"158.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">DF</text><rect x=\"1\" y=\"31\" width=\"106\" height=\"30\" fill=\"#fde7ef\"/><text x=\"54.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">zijden △PQR</text><line x1=\"107\" y1=\"31\" x2=\"107\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"124.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">PQ</text><line x1=\"141\" y1=\"31\" x2=\"141\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"158.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">PR</text><line x1=\"1\" y1=\"31\" x2=\"175\" y2=\"31\" stroke=\"#9aa3b2\"/><rect x=\"1\" y=\"61\" width=\"106\" height=\"30\" fill=\"#fde7ef\"/><text x=\"54.0\" y=\"81\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">lengte △DEF</text><line x1=\"107\" y1=\"61\" x2=\"107\" y2=\"91\" stroke=\"#9aa3b2\"/><text x=\"124.0\" y=\"81\" text-anchor=\"middle\" fill=\"#222\">9</text><line x1=\"141\" y1=\"61\" x2=\"141\" y2=\"91\" stroke=\"#9aa3b2\"/><text x=\"158.0\" y=\"81\" text-anchor=\"middle\" fill=\"#222\">6</text><line x1=\"1\" y1=\"61\" x2=\"175\" y2=\"61\" stroke=\"#9aa3b2\"/><rect x=\"1\" y=\"91\" width=\"106\" height=\"30\" fill=\"#fde7ef\"/><text x=\"54.0\" y=\"111\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">lengte △PQR</text><line x1=\"107\" y1=\"91\" x2=\"107\" y2=\"121\" stroke=\"#9aa3b2\"/><text x=\"124.0\" y=\"111\" text-anchor=\"middle\" fill=\"#222\">18</text><line x1=\"141\" y1=\"91\" x2=\"141\" y2=\"121\" stroke=\"#9aa3b2\"/><text x=\"158.0\" y=\"111\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"1\" y1=\"91\" x2=\"175\" y2=\"91\" stroke=\"#9aa3b2\"/></svg>"
    },
    {
      "type": "mc",
      "vraag": "△XYZ heeft zijden van 3, 4 en 6 cm. Welke driehoek is gelijkvormig met △XYZ? (zijden in cm)",
      "uitleg": "Alleen bij 1,2 – 1,6 – 2,4 zijn alle zijden met dezelfde factor vermenigvuldigd: factor 0,4.",
      "opties": [
        "1,6 – 2,4 – 3,2",
        "1,2 – 1,6 – 2,4",
        "1,2 – 1,6 – 1,9",
        "1,6 – 2,2 – 2,4"
      ],
      "antwoord": 1
    },
    {
      "type": "invul",
      "vraag": "De zijden van △XYZ zijn 2 keer zo groot als die van △GHI. De oppervlakte van △GHI is 20 cm². Bereken de oppervlakte van △XYZ in cm².",
      "antwoord": "80",
      "uitleg": "Oppervlakte × k² = 20 × 2² = 20 × 4 = 80 cm²."
    },
    {
      "type": "invul",
      "vraag": "In △PQR is ST ∥ QR, PS = 8, ST = 2 en QR = 4. Bereken SQ.",
      "antwoord": "8",
      "uitleg": "Factor van △PST naar △PQR: 4 : 2 = 2. PQ = 8 × 2 = 16. SQ = 16 − 8 = 8.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 290 190\" width=\"290\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\"><rect x=\"0\" y=\"0\" width=\"290\" height=\"190\" rx=\"8\" fill=\"#ffffff\"/><polygon points=\"30.0,143.7 260.0,143.7 221.9,30.0\" fill=\"#fde7ef\" stroke=\"#1f2937\" stroke-width=\"2\" stroke-linejoin=\"round\"/><line x1=\"145.0\" y1=\"143.7\" x2=\"126.0\" y2=\"86.8\" stroke=\"#1f2937\" stroke-width=\"2\"/><polyline points=\"137.7,106.1 130.7,101.0 128.2,109.3\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"2\"/><polyline points=\"255.5,114.6 248.6,109.6 246.1,117.8\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"2\"/><text x=\"87.5\" y=\"161.7\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">8</text><text x=\"15.5\" y=\"152.6\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">P</text><text x=\"273.8\" y=\"154.5\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">Q</text><text x=\"230.3\" y=\"22.6\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">R</text><text x=\"149.8\" y=\"162.9\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">S</text><text x=\"115.4\" y=\"81.2\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">T</text><text x=\"123.2\" y=\"124.4\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">2</text><text x=\"253.3\" y=\"87.7\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">4</text><text x=\"282\" y=\"182\" text-anchor=\"end\" font-size=\"11\" fill=\"#6b7280\">niet op schaal</text></svg>"
    },
    {
      "type": "invul",
      "vraag": "△DEF heeft oppervlakte 15 en zijde DE = 7,5. De gelijkvormige △KLM (D ↔ K, E ↔ L) heeft oppervlakte 240. Bereken KL.",
      "antwoord": "30",
      "uitleg": "240 : 15 = 16 = k², dus k = 4. KL = 7,5 × 4 = 30."
    },
    {
      "type": "waaronwaar",
      "vraag": "△STU heeft zijden van 5, 7 en 9 cm. △GHI heeft zijden van 17,5, 12,5, 22,5 cm. Bewering: △STU en △GHI zijn gelijkvormig.",
      "antwoord": true,
      "uitleg": "Waar. Zet de zijden op volgorde van klein naar groot boven elkaar: 12,5 : 5 = 2,5; 17,5 : 7 = 2,5; 22,5 : 9 = 2,5. Steeds dezelfde factor, dus gelijkvormig."
    },
    {
      "type": "invul",
      "vraag": "△KLM heeft oppervlakte 10 en zijde KL = 6,4. De gelijkvormige △ABC (K ↔ A, L ↔ B) heeft oppervlakte 40. Bereken AB.",
      "antwoord": "12,8",
      "uitleg": "40 : 10 = 4 = k², dus k = 2. AB = 6,4 × 2 = 12,8."
    },
    {
      "type": "invul",
      "vraag": "△KLM is rechthoekig in M, met KM = 15 en LM = 8. N ligt op KM met KN = 7,5, O ligt op KL en NO ∥ ML. Bereken KO.",
      "antwoord": "8,5",
      "uitleg": "Pythagoras: KL² = 15² + 8² = 289, dus KL = 17. △KNO ∼ △KML (F-hoeken). Factor = 7,5 : 15 = 0,5. KO = 17 × 0,5 = 8,5.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 280 193\" width=\"280\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\"><rect x=\"0\" y=\"0\" width=\"280\" height=\"193\" rx=\"8\" fill=\"#ffffff\"/><polygon points=\"250.0,147.3 30.0,30.0 30.0,147.3\" fill=\"#fde7ef\" stroke=\"#1f2937\" stroke-width=\"2\" stroke-linejoin=\"round\"/><line x1=\"140.0\" y1=\"147.3\" x2=\"140.0\" y2=\"88.7\" stroke=\"#1f2937\" stroke-width=\"2\"/><polyline points=\"41.0,147.3 41.0,136.3 30.0,136.3\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"1.5\"/><polyline points=\"35.0,95.7 30.0,88.7 25.0,95.7\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"2\"/><polyline points=\"145.0,125.0 140.0,118.0 135.0,125.0\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"2\"/><text x=\"85.0\" y=\"165.3\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">15</text><text x=\"17.0\" y=\"93.7\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">8</text><text x=\"195.0\" y=\"165.3\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">7,5</text><text x=\"264.5\" y=\"156.2\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">K</text><text x=\"19.7\" y=\"24.1\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">L</text><text x=\"16.8\" y=\"159.4\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">M</text><text x=\"140.0\" y=\"167.3\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">N</text><text x=\"153.2\" y=\"86.6\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">O</text><text x=\"272\" y=\"185\" text-anchor=\"end\" font-size=\"11\" fill=\"#6b7280\">niet op schaal</text></svg>"
    },
    {
      "type": "mc",
      "vraag": "△STU heeft zijden van 4, 7 en 9 cm. Welke driehoek is gelijkvormig met △STU? (zijden in cm)",
      "uitleg": "Alleen bij 7 – 12,25 – 15,75 zijn alle zijden met dezelfde factor vermenigvuldigd: factor 1,75.",
      "opties": [
        "7 – 12,25 – 16,75",
        "7 – 12,25 – 15,75",
        "7 – 12,75 – 15,75",
        "9 – 12,25 – 15,75"
      ],
      "antwoord": 1
    },
    {
      "type": "mc",
      "vraag": "△GHI ∼ △STU. De zijde van 5 cm in △GHI hoort bij de zijde van 10 cm in △STU. Hoe lang is in △STU de zijde die hoort bij de zijde van 3 cm?",
      "uitleg": "Factor = 10 : 5 = 2 (vermenigvuldigen, niet optellen!). 3 × 2 = 6 cm.",
      "opties": [
        "6 cm",
        "8 cm",
        "7 cm",
        "1,5 cm"
      ],
      "antwoord": 0
    }
  ]
});
