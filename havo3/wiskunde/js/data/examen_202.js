/* =========================================================
   Duru's Wiskunde (HAVO 3) — Proeftoets 202 — §3.5 Rekenen met gelijkvormigheid (2/10, basis)
   Bron: Noordhoff H3 Vlakke figuren (blz. 87–119; opdrachten met andere getallen, teken-opdrachten nakijkbaar gemaakt)
   Gegenereerd met tools/gen_wiskunde_h3_vlakke_figuren.py
   ========================================================= */
DURU.registerExamen({
  "id": "ex-wiskunde-vlakke-35-2",
  "hoofdstuk": 3,
  "paragraaf": "3.5",
  "titel": "Proeftoets 202 — §3.5 Rekenen met gelijkvormigheid (2/10, basis)",
  "vak": "Wiskunde · Hoofdstuk 3 · Vlakke figuren",
  "icoon": "📐",
  "duurMin": 30,
  "vragen": [
    {
      "type": "waaronwaar",
      "vraag": "△ABC heeft zijden van 4, 8 en 9 cm. △STU heeft zijden van 10,8, 9,1, 4,8 cm. Bewering: △ABC en △STU zijn gelijkvormig.",
      "antwoord": false,
      "uitleg": "Onwaar. Zet de zijden op volgorde van klein naar groot boven elkaar: 4,8 : 4 = 1,2; 9,1 : 8 = 1,1375; 10,8 : 9 = 1,2. Niet steeds dezelfde factor, dus niet gelijkvormig."
    },
    {
      "type": "invul",
      "vraag": "De lijnstukken AD en BE snijden elkaar in C, met AB ∥ DE. AC = 9, CD = 13,5 en AB = 5. Bereken DE.",
      "antwoord": "7,5",
      "uitleg": "∠A = ∠D en ∠B = ∠E (Z-hoeken), ∠C₁ = ∠C₂ (overstaande hoeken), dus △ABC ∼ △DEC. Factor = CD : AC = 13,5 : 9 = 1,5. DE = 5 × 1,5 = 7,5.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 300 196\" width=\"300\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\"><rect x=\"0\" y=\"0\" width=\"300\" height=\"196\" rx=\"8\" fill=\"#ffffff\"/><polygon points=\"30.0,78.0 68.4,30.0 126.0,78.0\" fill=\"#fde7ef\" stroke=\"#1f2937\" stroke-width=\"2\" stroke-linejoin=\"round\"/><polygon points=\"126.0,78.0 270.0,78.0 212.4,150.0\" fill=\"#fde7ef\" stroke=\"#1f2937\" stroke-width=\"2\" stroke-linejoin=\"round\"/><polyline points=\"48.7,62.6 49.2,54.0 40.9,56.3\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"2\"/><polyline points=\"241.7,105.4 241.2,114.0 249.5,111.7\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"2\"/><text x=\"78.0\" y=\"96.0\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">9</text><text x=\"198.0\" y=\"70.0\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">13,5</text><text x=\"39.0\" y=\"50.9\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">5</text><text x=\"251.4\" y=\"127.1\" text-anchor=\"middle\" font-size=\"13\" fill=\"#dc2626\">?</text><text x=\"15.0\" y=\"82.2\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">A</text><text x=\"56.1\" y=\"26.4\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">B</text><text x=\"285.0\" y=\"82.3\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">D</text><text x=\"223.1\" y=\"165.5\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">E</text><text x=\"126.0\" y=\"69.0\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">C</text><text x=\"292\" y=\"188\" text-anchor=\"end\" font-size=\"11\" fill=\"#6b7280\">niet op schaal</text></svg>"
    },
    {
      "type": "mc",
      "vraag": "△PQR ∼ △ABC. De zijde van 9 cm in △PQR hoort bij de zijde van 13,5 cm in △ABC. Hoe lang is in △ABC de zijde die hoort bij de zijde van 12 cm?",
      "uitleg": "Factor = 13,5 : 9 = 1,5 (vermenigvuldigen, niet optellen!). 12 × 1,5 = 18 cm.",
      "opties": [
        "16,5 cm",
        "19 cm",
        "18 cm",
        "8 cm"
      ],
      "antwoord": 2
    },
    {
      "type": "invul",
      "vraag": "△STU is gelijkvormig met △GHI (S ↔ G, T ↔ H, U ↔ I). SU = 9, ST = 12 en GI = 6,75. Bereken GH.",
      "antwoord": "9",
      "uitleg": "Factor = 6,75 : 9 = 0,75. GH = 12 × 0,75 = 9.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 192 122\" width=\"192\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"13\"><rect x=\"1\" y=\"1\" width=\"190\" height=\"120\" rx=\"8\" fill=\"#ffffff\" stroke=\"#9aa3b2\"/><rect x=\"1\" y=\"1\" width=\"106\" height=\"30\" fill=\"#fde7ef\"/><text x=\"54.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">zijden △STU</text><line x1=\"107\" y1=\"1\" x2=\"107\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"132.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">SU</text><line x1=\"157\" y1=\"1\" x2=\"157\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"174.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">ST</text><rect x=\"1\" y=\"31\" width=\"106\" height=\"30\" fill=\"#fde7ef\"/><text x=\"54.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">zijden △GHI</text><line x1=\"107\" y1=\"31\" x2=\"107\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"132.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">GI</text><line x1=\"157\" y1=\"31\" x2=\"157\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"174.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">GH</text><line x1=\"1\" y1=\"31\" x2=\"191\" y2=\"31\" stroke=\"#9aa3b2\"/><rect x=\"1\" y=\"61\" width=\"106\" height=\"30\" fill=\"#fde7ef\"/><text x=\"54.0\" y=\"81\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">lengte △STU</text><line x1=\"107\" y1=\"61\" x2=\"107\" y2=\"91\" stroke=\"#9aa3b2\"/><text x=\"132.0\" y=\"81\" text-anchor=\"middle\" fill=\"#222\">9</text><line x1=\"157\" y1=\"61\" x2=\"157\" y2=\"91\" stroke=\"#9aa3b2\"/><text x=\"174.0\" y=\"81\" text-anchor=\"middle\" fill=\"#222\">12</text><line x1=\"1\" y1=\"61\" x2=\"191\" y2=\"61\" stroke=\"#9aa3b2\"/><rect x=\"1\" y=\"91\" width=\"106\" height=\"30\" fill=\"#fde7ef\"/><text x=\"54.0\" y=\"111\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">lengte △GHI</text><line x1=\"107\" y1=\"91\" x2=\"107\" y2=\"121\" stroke=\"#9aa3b2\"/><text x=\"132.0\" y=\"111\" text-anchor=\"middle\" fill=\"#222\">6,75</text><line x1=\"157\" y1=\"91\" x2=\"157\" y2=\"121\" stroke=\"#9aa3b2\"/><text x=\"174.0\" y=\"111\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"1\" y1=\"91\" x2=\"191\" y2=\"91\" stroke=\"#9aa3b2\"/></svg>"
    },
    {
      "type": "mc",
      "vraag": "△PQR heeft zijden van 4, 6 en 8 cm. Welke driehoek is gelijkvormig met △PQR? (zijden in cm)",
      "uitleg": "Alleen bij 1,6 – 2,4 – 3,2 zijn alle zijden met dezelfde factor vermenigvuldigd: factor 0,4.",
      "opties": [
        "1,6 – 2,4 – 2,7",
        "1,1 – 2,4 – 3,2",
        "1,6 – 2,4 – 3,2",
        "1,6 – 3,2 – 3,4"
      ],
      "antwoord": 2
    },
    {
      "type": "mc",
      "vraag": "△GHI heeft zijden van 6, 8 en 9 cm. Welke driehoek is gelijkvormig met △GHI? (zijden in cm)",
      "uitleg": "Alleen bij 9 – 12 – 13,5 zijn alle zijden met dezelfde factor vermenigvuldigd: factor 1,5.",
      "opties": [
        "9 – 12 – 13,5",
        "9 – 11 – 13,5",
        "9 – 12 – 15,5",
        "9 – 12 – 14"
      ],
      "antwoord": 0
    },
    {
      "type": "mc",
      "vraag": "△STU ∼ △XYZ. De zijde van 5 cm in △STU hoort bij de zijde van 6,25 cm in △XYZ. Hoe lang is in △XYZ de zijde die hoort bij de zijde van 10 cm?",
      "uitleg": "Factor = 6,25 : 5 = 1,25 (vermenigvuldigen, niet optellen!). 10 × 1,25 = 12,5 cm.",
      "opties": [
        "12,5 cm",
        "8 cm",
        "13,5 cm",
        "11,25 cm"
      ],
      "antwoord": 0
    },
    {
      "type": "waaronwaar",
      "vraag": "Als je een rechthoek vergroot met factor 3, wordt de oppervlakte 3 keer zo groot.",
      "antwoord": false,
      "uitleg": "Onwaar. De oppervlakte wordt k² = 3² = 9 keer zo groot, niet 3 keer."
    },
    {
      "type": "invul",
      "vraag": "Je vermenigvuldigt de zijden van een figuur met factor 5. Hoeveel keer zo groot wordt de oppervlakte?",
      "antwoord": "25",
      "uitleg": "Alle zijden 5 keer zo groot → oppervlakte 5² = 25 keer zo groot."
    },
    {
      "type": "invul",
      "vraag": "De lijnstukken KN en LO snijden elkaar in S, met KL ∥ NO. KS = 11, SN = 22 en KL = 6. Bereken NO.",
      "antwoord": "12",
      "uitleg": "∠K = ∠N en ∠L = ∠O (Z-hoeken), ∠S₁ = ∠S₂ (overstaande hoeken), dus △KLS ∼ △NOS. Factor = SN : KS = 22 : 11 = 2. NO = 6 × 2 = 12.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 300 194\" width=\"300\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\"><rect x=\"0\" y=\"0\" width=\"300\" height=\"194\" rx=\"8\" fill=\"#ffffff\"/><polygon points=\"30.0,69.3 62.0,30.0 110.0,69.3\" fill=\"#fde7ef\" stroke=\"#1f2937\" stroke-width=\"2\" stroke-linejoin=\"round\"/><polygon points=\"110.0,69.3 270.0,69.3 206.0,147.8\" fill=\"#fde7ef\" stroke=\"#1f2937\" stroke-width=\"2\" stroke-linejoin=\"round\"/><polyline points=\"45.5,58.2 46.0,49.6 37.7,51.9\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"2\"/><polyline points=\"238.5,100.0 238.0,108.5 246.3,106.3\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"2\"/><text x=\"70.0\" y=\"87.3\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">11</text><text x=\"190.0\" y=\"61.3\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">22</text><text x=\"35.9\" y=\"46.4\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">6</text><text x=\"248.1\" y=\"121.8\" text-anchor=\"middle\" font-size=\"13\" fill=\"#dc2626\">?</text><text x=\"15.1\" y=\"73.0\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">K</text><text x=\"49.2\" y=\"27.2\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">L</text><text x=\"285.0\" y=\"73.1\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">N</text><text x=\"216.2\" y=\"163.8\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">O</text><text x=\"110.0\" y=\"60.3\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">S</text><text x=\"292\" y=\"186\" text-anchor=\"end\" font-size=\"11\" fill=\"#6b7280\">niet op schaal</text></svg>"
    },
    {
      "type": "invul",
      "vraag": "△PQR heeft oppervlakte 15 en zijde PQ = 6,4. De gelijkvormige △STU (P ↔ S, Q ↔ T) heeft oppervlakte 60. Bereken ST.",
      "antwoord": "12,8",
      "uitleg": "60 : 15 = 4 = k², dus k = 2. ST = 6,4 × 2 = 12,8."
    },
    {
      "type": "invul",
      "vraag": "De zijden van △ABC zijn 1,5 keer zo groot als die van △STU. De oppervlakte van △STU is 5 cm². Bereken de oppervlakte van △ABC in cm².",
      "antwoord": "11,25",
      "uitleg": "Oppervlakte × k² = 5 × 1,5² = 5 × 2,25 = 11,25 cm²."
    },
    {
      "type": "mc",
      "vraag": "△DEF heeft zijden van 3, 6 en 8 cm. Welke driehoek is gelijkvormig met △DEF? (zijden in cm)",
      "uitleg": "Alleen bij 12 – 24 – 32 zijn alle zijden met dezelfde factor vermenigvuldigd: factor 4.",
      "opties": [
        "12 – 26 – 32",
        "12 – 24 – 32",
        "12 – 24,5 – 32",
        "12,5 – 24 – 32"
      ],
      "antwoord": 1
    },
    {
      "type": "invul",
      "vraag": "△DEF is gelijkvormig met △GHI (D ↔ G, E ↔ H, F ↔ I). DE = 7, EF = 4 en GH = 8,75. Bereken HI.",
      "antwoord": "5",
      "uitleg": "Factor = 8,75 : 7 = 1,25. HI = 4 × 1,25 = 5.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 192 122\" width=\"192\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"13\"><rect x=\"1\" y=\"1\" width=\"190\" height=\"120\" rx=\"8\" fill=\"#ffffff\" stroke=\"#9aa3b2\"/><rect x=\"1\" y=\"1\" width=\"106\" height=\"30\" fill=\"#fde7ef\"/><text x=\"54.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">zijden △DEF</text><line x1=\"107\" y1=\"1\" x2=\"107\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"132.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">DE</text><line x1=\"157\" y1=\"1\" x2=\"157\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"174.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">EF</text><rect x=\"1\" y=\"31\" width=\"106\" height=\"30\" fill=\"#fde7ef\"/><text x=\"54.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">zijden △GHI</text><line x1=\"107\" y1=\"31\" x2=\"107\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"132.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">GH</text><line x1=\"157\" y1=\"31\" x2=\"157\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"174.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">HI</text><line x1=\"1\" y1=\"31\" x2=\"191\" y2=\"31\" stroke=\"#9aa3b2\"/><rect x=\"1\" y=\"61\" width=\"106\" height=\"30\" fill=\"#fde7ef\"/><text x=\"54.0\" y=\"81\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">lengte △DEF</text><line x1=\"107\" y1=\"61\" x2=\"107\" y2=\"91\" stroke=\"#9aa3b2\"/><text x=\"132.0\" y=\"81\" text-anchor=\"middle\" fill=\"#222\">7</text><line x1=\"157\" y1=\"61\" x2=\"157\" y2=\"91\" stroke=\"#9aa3b2\"/><text x=\"174.0\" y=\"81\" text-anchor=\"middle\" fill=\"#222\">4</text><line x1=\"1\" y1=\"61\" x2=\"191\" y2=\"61\" stroke=\"#9aa3b2\"/><rect x=\"1\" y=\"91\" width=\"106\" height=\"30\" fill=\"#fde7ef\"/><text x=\"54.0\" y=\"111\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">lengte △GHI</text><line x1=\"107\" y1=\"91\" x2=\"107\" y2=\"121\" stroke=\"#9aa3b2\"/><text x=\"132.0\" y=\"111\" text-anchor=\"middle\" fill=\"#222\">8,75</text><line x1=\"157\" y1=\"91\" x2=\"157\" y2=\"121\" stroke=\"#9aa3b2\"/><text x=\"174.0\" y=\"111\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"1\" y1=\"91\" x2=\"191\" y2=\"91\" stroke=\"#9aa3b2\"/></svg>"
    },
    {
      "type": "mc",
      "vraag": "△XYZ ∼ △DEF. De zijde van 5 cm in △XYZ hoort bij de zijde van 6,25 cm in △DEF. Hoe lang is in △DEF de zijde die hoort bij de zijde van 8 cm?",
      "uitleg": "Factor = 6,25 : 5 = 1,25 (vermenigvuldigen, niet optellen!). 8 × 1,25 = 10 cm.",
      "opties": [
        "11 cm",
        "9,25 cm",
        "6,4 cm",
        "10 cm"
      ],
      "antwoord": 3
    },
    {
      "type": "invul",
      "vraag": "De lijnstukken AD en BE snijden elkaar in C, met AB ∥ DE. AC = 7, CD = 8,75 en AB = 8. Bereken DE.",
      "antwoord": "10",
      "uitleg": "∠A = ∠D en ∠B = ∠E (Z-hoeken), ∠C₁ = ∠C₂ (overstaande hoeken), dus △ABC ∼ △DEC. Factor = CD : AC = 8,75 : 7 = 1,25. DE = 8 × 1,25 = 10.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 206 226\" width=\"206\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\"><rect x=\"0\" y=\"0\" width=\"206\" height=\"226\" rx=\"8\" fill=\"#ffffff\"/><polygon points=\"30.0,96.7 55.9,30.0 94.8,96.7\" fill=\"#fde7ef\" stroke=\"#1f2937\" stroke-width=\"2\" stroke-linejoin=\"round\"/><polygon points=\"94.8,96.7 175.8,96.7 143.4,180.0\" fill=\"#fde7ef\" stroke=\"#1f2937\" stroke-width=\"2\" stroke-linejoin=\"round\"/><polyline points=\"45.1,71.7 43.0,63.3 35.8,68.0\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"2\"/><polyline points=\"157.5,130.0 159.6,138.3 166.8,133.6\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"2\"/><text x=\"62.4\" y=\"114.7\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">7</text><text x=\"135.3\" y=\"88.7\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">8,75</text><text x=\"30.8\" y=\"63.6\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">8</text><text x=\"171.7\" y=\"148.0\" text-anchor=\"middle\" font-size=\"13\" fill=\"#dc2626\">?</text><text x=\"15.0\" y=\"100.8\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">A</text><text x=\"47.8\" y=\"22.4\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">B</text><text x=\"190.8\" y=\"100.8\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">D</text><text x=\"150.5\" y=\"198.2\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">E</text><text x=\"94.8\" y=\"87.7\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">C</text><text x=\"198\" y=\"218\" text-anchor=\"end\" font-size=\"11\" fill=\"#6b7280\">niet op schaal</text></svg>"
    },
    {
      "type": "waaronwaar",
      "vraag": "Als je een rechthoek vergroot met factor 3, wordt de oppervlakte 9 keer zo groot.",
      "antwoord": true,
      "uitleg": "Waar. De oppervlakte wordt k² = 3² = 9 keer zo groot."
    },
    {
      "type": "invul",
      "vraag": "In △PQR is ST ∥ QR (S op PQ, T op PR). PS = 5,4, SQ = 3,6 en QR = 12. Bereken ST.",
      "antwoord": "7,2",
      "uitleg": "△PST is gelijkvormig met △PQR (F-hoeken, ∠P gemeenschappelijk). PQ = 5,4 + 3,6 = 9. Factor van △PQR naar △PST: 5,4 : 9 = 0,6. ST = 12 × 0,6 = 7,2.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 290 199\" width=\"290\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\"><rect x=\"0\" y=\"0\" width=\"290\" height=\"199\" rx=\"8\" fill=\"#ffffff\"/><polygon points=\"30.0,153.2 260.0,153.2 212.1,30.0\" fill=\"#fde7ef\" stroke=\"#1f2937\" stroke-width=\"2\" stroke-linejoin=\"round\"/><line x1=\"168.0\" y1=\"153.2\" x2=\"139.2\" y2=\"79.3\" stroke=\"#1f2937\" stroke-width=\"2\"/><polyline points=\"153.6,102.5 146.4,97.8 144.3,106.1\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"2\"/><polyline points=\"252.8,121.0 245.6,116.3 243.5,124.6\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"2\"/><text x=\"99.0\" y=\"171.2\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">5,4</text><text x=\"214.0\" y=\"171.2\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">3,6</text><text x=\"15.6\" y=\"162.5\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">P</text><text x=\"273.7\" y=\"164.3\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">Q</text><text x=\"219.2\" y=\"21.8\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">R</text><text x=\"173.4\" y=\"172.2\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">S</text><text x=\"128.6\" y=\"73.7\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">T</text><text x=\"248.2\" y=\"91.9\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">12</text><text x=\"141.5\" y=\"126.0\" text-anchor=\"middle\" font-size=\"13\" fill=\"#dc2626\">?</text><text x=\"282\" y=\"191\" text-anchor=\"end\" font-size=\"11\" fill=\"#6b7280\">niet op schaal</text></svg>"
    },
    {
      "type": "waaronwaar",
      "vraag": "△GHI heeft zijden van 5, 8 en 9 cm. △XYZ heeft zijden van 4,5, 2,5, 4 cm. Bewering: △GHI en △XYZ zijn gelijkvormig.",
      "antwoord": true,
      "uitleg": "Waar. Zet de zijden op volgorde van klein naar groot boven elkaar: 2,5 : 5 = 0,5; 4 : 8 = 0,5; 4,5 : 9 = 0,5. Steeds dezelfde factor, dus gelijkvormig."
    },
    {
      "type": "invul",
      "vraag": "△KLM is rechthoekig in M, met KM = 4 en LM = 3. N ligt op KM met KN = 2, O ligt op KL en NO ∥ ML. Bereken KO.",
      "antwoord": "2,5",
      "uitleg": "Pythagoras: KL² = 4² + 3² = 25, dus KL = 5. △KNO ∼ △KML (F-hoeken). Factor = 2 : 4 = 0,5. KO = 5 × 0,5 = 2,5.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 247 216\" width=\"247\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\"><rect x=\"0\" y=\"0\" width=\"247\" height=\"216\" rx=\"8\" fill=\"#ffffff\"/><polygon points=\"216.7,170.0 30.0,30.0 30.0,170.0\" fill=\"#fde7ef\" stroke=\"#1f2937\" stroke-width=\"2\" stroke-linejoin=\"round\"/><line x1=\"123.3\" y1=\"170.0\" x2=\"123.3\" y2=\"100.0\" stroke=\"#1f2937\" stroke-width=\"2\"/><polyline points=\"41.0,170.0 41.0,159.0 30.0,159.0\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"1.5\"/><polyline points=\"35.0,107.0 30.0,100.0 25.0,107.0\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"2\"/><polyline points=\"128.3,142.0 123.3,135.0 118.3,142.0\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"2\"/><text x=\"76.7\" y=\"188.0\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">4</text><text x=\"17.0\" y=\"105.0\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">3</text><text x=\"170.0\" y=\"188.0\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">2</text><text x=\"230.7\" y=\"180.3\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">K</text><text x=\"21.7\" y=\"22.5\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">L</text><text x=\"18.0\" y=\"184.0\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">M</text><text x=\"123.3\" y=\"190.0\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">N</text><text x=\"135.3\" y=\"96.0\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">O</text><text x=\"239\" y=\"208\" text-anchor=\"end\" font-size=\"11\" fill=\"#6b7280\">niet op schaal</text></svg>"
    }
  ]
});
