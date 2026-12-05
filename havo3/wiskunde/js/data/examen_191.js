/* =========================================================
   Duru's Wiskunde (HAVO 3) — Proeftoets 191 — §3.4 Gelijkvormige driehoeken (1/10, basis)
   Bron: Noordhoff H3 Vlakke figuren (blz. 87–119; opdrachten met andere getallen, teken-opdrachten nakijkbaar gemaakt)
   Gegenereerd met tools/gen_wiskunde_h3_vlakke_figuren.py
   ========================================================= */
DURU.registerExamen({
  "id": "ex-wiskunde-vlakke-34-1",
  "hoofdstuk": 3,
  "paragraaf": "3.4",
  "titel": "Proeftoets 191 — §3.4 Gelijkvormige driehoeken (1/10, basis)",
  "vak": "Wiskunde · Hoofdstuk 3 · Vlakke figuren",
  "icoon": "📐",
  "duurMin": 30,
  "vragen": [
    {
      "type": "invul",
      "vraag": "Van △ABC is ∠A = 69°, ∠B = 53° en ∠C = 58°. Van △KLM is ∠K = 58°, ∠M = 53°, ∠L = 69°. Welke zijde van △KLM is de overeenkomstige zijde van CB? (twee letters)",
      "antwoord": "KM|MK",
      "uitleg": "Overeenkomstige hoeken: ∠A = ∠L, ∠B = ∠M, ∠C = ∠K. C hoort bij K en B bij M, dus CB ↔ KM."
    },
    {
      "type": "mc",
      "vraag": "△KLM heeft zijden van 3, 5 en 7 cm. Welke driehoek is gelijkvormig met △KLM? (zijden in cm)",
      "uitleg": "Alleen bij 3,6 – 6 – 8,4 zijn alle zijden met dezelfde factor vermenigvuldigd: factor 1,2.",
      "opties": [
        "3,6 – 6 – 9,4",
        "3,6 – 6 – 8,4",
        "4,1 – 6 – 8,4",
        "3,6 – 8 – 8,4"
      ],
      "antwoord": 1
    },
    {
      "type": "waaronwaar",
      "vraag": "△GHI heeft zijden van 5, 7 en 8 cm. △PQR heeft zijden van 28, 32, 20 cm. Bewering: △GHI en △PQR zijn gelijkvormig.",
      "antwoord": true,
      "uitleg": "Waar. Zet de zijden op volgorde van klein naar groot boven elkaar: 20 : 5 = 4; 28 : 7 = 4; 32 : 8 = 4. Steeds dezelfde factor, dus gelijkvormig."
    },
    {
      "type": "mc",
      "vraag": "Wat is genoeg om aan te tonen dat twee driehoeken gelijkvormig zijn?",
      "uitleg": "Voldoende is één van twee voorwaarden: de overeenkomstige hoeken zijn gelijk, óf de overeenkomstige zijden zijn met dezelfde factor vermenigvuldigd.",
      "opties": [
        "de overeenkomstige hoeken gelijk zijn",
        "de omtrekken even groot zijn",
        "één paar zijden even lang is",
        "beide driehoeken gelijkbenig zijn"
      ],
      "antwoord": 0
    },
    {
      "type": "waaronwaar",
      "vraag": "△XYZ heeft zijden van 4, 7 en 9 cm. △KLM heeft zijden van 23, 10, 17,5 cm. Bewering: △XYZ en △KLM zijn gelijkvormig.",
      "antwoord": false,
      "uitleg": "Onwaar. Zet de zijden op volgorde van klein naar groot boven elkaar: 10 : 4 = 2,5; 17,5 : 7 = 2,5; 23 : 9 = 23/9. Niet steeds dezelfde factor, dus niet gelijkvormig."
    },
    {
      "type": "invul",
      "vraag": "In △PQR is ∠P = 72° en ∠Q = 93°. Hoeveel graden is ∠R?",
      "antwoord": "15",
      "uitleg": "De hoeken van een driehoek zijn samen 180°: 180° − 72° − 93° = 15°."
    },
    {
      "type": "mc",
      "vraag": "Hoe toon je aan dat twee driehoeken gelijkvormig zijn? Het is voldoende als …",
      "uitleg": "Voldoende is één van twee voorwaarden: de overeenkomstige hoeken zijn gelijk, óf de overeenkomstige zijden zijn met dezelfde factor vermenigvuldigd.",
      "opties": [
        "één paar zijden even lang is",
        "beide driehoeken gelijkbenig zijn",
        "de omtrekken even groot zijn",
        "de overeenkomstige hoeken gelijk zijn"
      ],
      "antwoord": 3
    },
    {
      "type": "invul",
      "vraag": "△KLM (zie figuur: KL = 8, LM = 7, KM = 4) is vergroot met factor 2,5 tot △PQR (K → P, L → Q, M → R). Hoe lang is QR?",
      "antwoord": "17,5",
      "uitleg": "QR hoort bij LM = 7. 7 × 2,5 = 17,5.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 260 163\" width=\"260\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\"><rect x=\"0\" y=\"0\" width=\"260\" height=\"163\" rx=\"8\" fill=\"#ffffff\"/><polygon points=\"30.0,117.5 230.0,117.5 78.4,30.0\" fill=\"#fde7ef\" stroke=\"#1f2937\" stroke-width=\"2\" stroke-linejoin=\"round\"/><text x=\"130.0\" y=\"135.5\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">8</text><text x=\"160.7\" y=\"67.5\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">7</text><text x=\"42.8\" y=\"72.4\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">4</text><text x=\"15.9\" y=\"127.5\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">K</text><text x=\"244.6\" y=\"126.1\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">L</text><text x=\"70.8\" y=\"22.1\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">M</text><text x=\"252\" y=\"155\" text-anchor=\"end\" font-size=\"11\" fill=\"#6b7280\">niet op schaal</text></svg>"
    },
    {
      "type": "invul",
      "vraag": "In △STU is ∠S = 75° en ∠T = 70°. Hoeveel graden is ∠U?",
      "antwoord": "35",
      "uitleg": "De hoeken van een driehoek zijn samen 180°: 180° − 75° − 70° = 35°."
    },
    {
      "type": "waaronwaar",
      "vraag": "Twee driehoeken zijn gelijkvormig als één zijde even lang is.",
      "antwoord": false,
      "uitleg": "Onwaar. Je moet hoeken of de factor van álle zijden controleren."
    },
    {
      "type": "waaronwaar",
      "vraag": "Twee driehoeken zijn gelijkvormig als de overeenkomstige hoeken gelijk zijn.",
      "antwoord": true,
      "uitleg": "Waar. Eén van de twee voorwaarden uit §3.4."
    },
    {
      "type": "invul",
      "vraag": "△DEF met zijden 5, 6 en 9 is gelijkvormig met △STU met zijden 3,75, 6,75, 4,5. Bereken de factor van de vergroting van △DEF naar △STU.",
      "antwoord": "0,75",
      "uitleg": "Kortste bij kortste: 3,75 : 5 = 0,75. Controle met de langste: 6,75 : 9 = 0,75."
    },
    {
      "type": "invul",
      "vraag": "△GHI heeft zijden van 3, 5 en 6 cm. △XYZ is gelijkvormig met △GHI; de langste zijde van △XYZ is 15 cm. Hoe lang is de kortste zijde van △XYZ?",
      "antwoord": "7,5",
      "uitleg": "Langste bij langste: factor = 15 : 6 = 2,5. Kortste: 3 × 2,5 = 7,5 cm."
    },
    {
      "type": "invul",
      "vraag": "△DEF met zijden 2, 7 en 8 is gelijkvormig met △XYZ met zijden 1, 4, 3,5. Bereken de factor van de vergroting van △DEF naar △XYZ.",
      "antwoord": "0,5",
      "uitleg": "Kortste bij kortste: 1 : 2 = 0,5. Controle met de langste: 4 : 8 = 0,5."
    },
    {
      "type": "mc",
      "vraag": "△KLM heeft zijden van 5, 8 en 9 cm. Welke driehoek is gelijkvormig met △KLM? (zijden in cm)",
      "uitleg": "Alleen bij 2,5 – 4 – 4,5 zijn alle zijden met dezelfde factor vermenigvuldigd: factor 0,5.",
      "opties": [
        "2,5 – 3,5 – 4",
        "2,5 – 4,5 – 6",
        "2,5 – 3,5 – 4,5",
        "2,5 – 4 – 4,5"
      ],
      "antwoord": 3
    },
    {
      "type": "invul",
      "vraag": "△PQR met zijden 2, 8 en 9 is gelijkvormig met △DEF met zijden 3, 12, 13,5. Bereken de factor van de vergroting van △PQR naar △DEF.",
      "antwoord": "1,5",
      "uitleg": "Kortste bij kortste: 3 : 2 = 1,5. Controle met de langste: 13,5 : 9 = 1,5."
    },
    {
      "type": "invul",
      "vraag": "△PQR (zie figuur: PQ = 8, QR = 5, PR = 4) is vergroot met factor 4 tot △KLM (P → K, Q → L, R → M). Hoe lang is LM?",
      "antwoord": "20",
      "uitleg": "LM hoort bij QR = 5. 5 × 4 = 20.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 260 127\" width=\"260\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\"><rect x=\"0\" y=\"0\" width=\"260\" height=\"127\" rx=\"8\" fill=\"#ffffff\"/><polygon points=\"30.0,81.1 230.0,81.1 115.9,30.0\" fill=\"#fde7ef\" stroke=\"#1f2937\" stroke-width=\"2\" stroke-linejoin=\"round\"/><text x=\"130.0\" y=\"99.1\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">8</text><text x=\"178.3\" y=\"48.7\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">5</text><text x=\"66.3\" y=\"49.4\" text-anchor=\"middle\" font-size=\"13\" fill=\"#c2185b\">4</text><text x=\"15.2\" y=\"88.8\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">P</text><text x=\"244.8\" y=\"88.5\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">Q</text><text x=\"112.0\" y=\"20.5\" text-anchor=\"middle\" font-size=\"14\" fill=\"#1f2937\" font-weight=\"bold\">R</text><text x=\"252\" y=\"119\" text-anchor=\"end\" font-size=\"11\" fill=\"#6b7280\">niet op schaal</text></svg>"
    },
    {
      "type": "invul",
      "vraag": "In △PQR is ∠P = 79° en ∠Q = 74°. Hoeveel graden is ∠R?",
      "antwoord": "27",
      "uitleg": "De hoeken van een driehoek zijn samen 180°: 180° − 79° − 74° = 27°."
    },
    {
      "type": "mc",
      "vraag": "△ABC heeft zijden van 6, 7 en 9 cm. Welke driehoek is gelijkvormig met △ABC? (zijden in cm)",
      "uitleg": "Alleen bij 7,2 – 8,4 – 10,8 zijn alle zijden met dezelfde factor vermenigvuldigd: factor 1,2.",
      "opties": [
        "7,2 – 8,4 – 12,8",
        "7,2 – 7,4 – 10,8",
        "7,2 – 8,4 – 10,8",
        "6,2 – 8,4 – 10,8"
      ],
      "antwoord": 2
    },
    {
      "type": "mc",
      "vraag": "△XYZ heeft zijden van 6, 8 en 9 cm. Welke driehoek is gelijkvormig met △XYZ? (zijden in cm)",
      "uitleg": "Alleen bij 4,5 – 6 – 6,75 zijn alle zijden met dezelfde factor vermenigvuldigd: factor 0,75.",
      "opties": [
        "4,5 – 6 – 7,25",
        "4,5 – 6 – 7,75",
        "4,5 – 6 – 6,75",
        "4,5 – 6,75 – 8"
      ],
      "antwoord": 2
    }
  ]
});
