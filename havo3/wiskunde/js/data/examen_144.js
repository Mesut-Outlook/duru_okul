/* Duru's Wiskunde (HAVO 3) — Herkansing H3 · Gemengd 4 — alle toetsvragen
   Gegenereerd met tools/gen_wiskunde_herkansing_h3_gemengd.py */
DURU.registerExamen({
  "id": "ex-wiskunde-herkansing-h3-13",
  "hoofdstuk": 91,
  "paragraaf": "mix",
  "titel": "Herkansing H3 · Gemengd 4 — alle toetsvragen",
  "vak": "Wiskunde · Herkansing H3",
  "icoon": "🔁",
  "duurMin": 35,
  "vragen": [
    {
      "type": "invul",
      "vraag": "Het wegdek van een brug gaat van punt O naar punt P. Met h = −0,002(a − 80)² + 32 bereken je de hoogte h in meters van de boog boven het wegdek, op a meter van O. Hoeveel meter hoog is de boog op 40 meter van O?",
      "antwoord": "28,8",
      "uitleg": "a = 40: h = −0,002 · (40 − 80)² + 32 = −0,002 · (−40)² + 32 = −0,002 · 1600 + 32 = −3,2 + 32 = 28,8. Let op: (−40)² is positief."
    },
    {
      "type": "invul",
      "vraag": "Een bal wordt weggeschoten volgens h = −0,4a² + 0,8a + 1,2. Hierin is h de hoogte in meters en a de horizontale afstand in meters. Stap 1: vul a = 0 in. Op welke hoogte in meters begint de bal?",
      "antwoord": "1,2",
      "uitleg": "a = 0 invullen: h = −0,4 · 0² + 0,8 · 0 + 1,2 = 1,2. Het getal c is dus de beginhoogte: 1,2 m."
    },
    {
      "type": "invul",
      "vraag": "Het wegdek van een brug gaat van punt O naar punt P. Met h = −0,005(a − 75)² + 38 bereken je de hoogte h in meters van de boog boven het wegdek, op a meter van O. Schrijf de formule zonder haakjes: h = …a² + …a + …. Welk getal staat er los (zonder a)?",
      "antwoord": "9,875",
      "uitleg": "(a − 75)² = a² − 150a + 5625. Keer −0,005: −0,005a² + 0,75a − 28,125. Dan + 38: h = −0,005a² + 0,75a + 9,875."
    },
    {
      "type": "invul",
      "vraag": "De formule h = 3,2a − 0,4a² hoort bij de hoogte van een tunnelboog (h in meters, a in meters vanaf de linkermuur). Hoeveel meter hoog is de tunnel in het midden?",
      "antwoord": "6,4",
      "uitleg": "3,2a − 0,4a² = 0 → a(3,2 − 0,4a) = 0 → a = 0 of a = 3,2 / 0,4 = 8. De tunnel is 8 m breed. Midden: a = 4, h = 3,2 · 4 − 0,4 · 4² = 6,4 m."
    },
    {
      "type": "invul",
      "vraag": "De formule h = 3,2a − 0,4a² hoort bij de hoogte van een tunnelboog. Hierin is h de hoogte in meters en a de horizontale afstand in meters vanaf de linkermuur. Hoeveel meter is de tunnel breed op de grond?",
      "antwoord": "8",
      "uitleg": "3,2a − 0,4a² = 0 → a(3,2 − 0,4a) = 0 → a = 0 of a = 3,2 / 0,4 = 8. De tunnel is 8 m breed. Midden: a = 4, h = 3,2 · 4 − 0,4 · 4² = 6,4 m."
    },
    {
      "type": "mc",
      "vraag": "Schrijf de formule y = −2x(x + 4) zonder haakjes.",
      "uitleg": "Eerst (x + 4)x = x² + 4x. Dan elke term keer −2: y = −2x² − 8x.",
      "opties": [
        "y = −2x² + 4x",
        "y = x² − 8x",
        "y = −2x² + 8x",
        "y = −2x² − 8x"
      ],
      "antwoord": 3
    },
    {
      "type": "waaronwaar",
      "vraag": "De grafiek bij de formule y = (−x + 4)(6 + x) + 4x² is een bergparabool.",
      "antwoord": false,
      "uitleg": "Onwaar. (−x + 4)(6 + x) = −x² − 2x + 24. Samen met 4x²: y = 3x² − 2x + 24. Het getal voor x² is 3: een dalparabool."
    },
    {
      "type": "waaronwaar",
      "vraag": "In 2016 had dorp A 1520 inwoners; het aantal groeit exponentieel met groeifactor 1,03. In 2019 had dorp B 2680 inwoners; dat aantal groeit exponentieel met 9% per jaar. Bewering: in 2012 had dorp A meer inwoners dan dorp B.",
      "antwoord": false,
      "uitleg": "Onwaar. Terugrekenen (delen): A 4 jaar terug: 1520 : 1,03^4 ≈ 1351; B 7 jaar terug: 2680 : 1,09^7 ≈ 1466. Dorp B had er meer."
    },
    {
      "type": "invul",
      "vraag": "Het aantal muggen verandert exponentieel met groeifactor 0,9 per uur. Om 08.00 uur zijn er 3000 muggen. Hoeveel muggen waren er om 07.00 uur? Rond af op een geheel getal.",
      "antwoord": "3333",
      "uitleg": "Terug in de tijd: delen door de groeifactor. 3000 : 0,9 ≈ 3333,3 → 3333 muggen.",
      "tolerantie": 1
    },
    {
      "type": "mc",
      "vraag": "Het aantal abonnees van een krant is nu 800 en neemt elk jaar met 12% af. Welke formule hoort bij het aantal A na t jaar?",
      "uitleg": "Elk jaar een vast percentage: exponentieel met groeifactor 0,88 (88%). A = begin · 0,88ᵗ.",
      "opties": [
        "A = 800 · 1,12ᵗ",
        "A = 800 − 12t",
        "A = 800 · 0,88ᵗ",
        "A = 800 · 0,12ᵗ"
      ],
      "antwoord": 2
    },
    {
      "type": "mc",
      "vraag": "Lijn p gaat door (0, 2) en lijn q door (0, 12). De lijnen snijden elkaar buiten de figuur. Stel bij beide lijnen een formule op en bereken de coördinaten van het snijpunt.",
      "uitleg": "Lijn p: y = 1,5x + 2. Lijn q: y = 0,5x + 12. Gelijkstellen: 1,5x + 2 = 0,5x + 12 geeft x = 10 en y = 17.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 304 268\" width=\"304\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"12\"><rect x=\"0\" y=\"0\" width=\"304\" height=\"268\" rx=\"12\" fill=\"#ffffff\"/><defs><clipPath id=\"w1c43\"><rect x=\"40.0\" y=\"30.0\" width=\"234.0\" height=\"208.0\"/></clipPath></defs><line x1=\"40.0\" y1=\"238.0\" x2=\"40.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"66.0\" y1=\"238.0\" x2=\"66.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"92.0\" y1=\"238.0\" x2=\"92.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"118.0\" y1=\"238.0\" x2=\"118.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"144.0\" y1=\"238.0\" x2=\"144.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"170.0\" y1=\"238.0\" x2=\"170.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"196.0\" y1=\"238.0\" x2=\"196.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"222.0\" y1=\"238.0\" x2=\"222.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"248.0\" y1=\"238.0\" x2=\"248.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"274.0\" y1=\"238.0\" x2=\"274.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"238.0\" x2=\"274.0\" y2=\"238.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"212.0\" x2=\"274.0\" y2=\"212.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"186.0\" x2=\"274.0\" y2=\"186.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"160.0\" x2=\"274.0\" y2=\"160.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"134.0\" x2=\"274.0\" y2=\"134.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"108.0\" x2=\"274.0\" y2=\"108.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"82.0\" x2=\"274.0\" y2=\"82.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"56.0\" x2=\"274.0\" y2=\"56.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"30.0\" x2=\"274.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"212.0\" x2=\"274.0\" y2=\"212.0\" stroke=\"#222\" stroke-width=\"1.6\"/><line x1=\"66.0\" y1=\"238.0\" x2=\"66.0\" y2=\"30.0\" stroke=\"#222\" stroke-width=\"1.6\"/><text x=\"40.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">−1</text><text x=\"92.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">1</text><text x=\"118.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">2</text><text x=\"144.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">3</text><text x=\"170.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">4</text><text x=\"196.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">5</text><text x=\"222.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">6</text><text x=\"248.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">7</text><text x=\"274.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">8</text><text x=\"61.0\" y=\"242.0\" fill=\"#333\" text-anchor=\"end\">−2</text><text x=\"61.0\" y=\"190.0\" fill=\"#333\" text-anchor=\"end\">2</text><text x=\"61.0\" y=\"164.0\" fill=\"#333\" text-anchor=\"end\">4</text><text x=\"61.0\" y=\"138.0\" fill=\"#333\" text-anchor=\"end\">6</text><text x=\"61.0\" y=\"112.0\" fill=\"#333\" text-anchor=\"end\">8</text><text x=\"61.0\" y=\"86.0\" fill=\"#333\" text-anchor=\"end\">10</text><text x=\"61.0\" y=\"60.0\" fill=\"#333\" text-anchor=\"end\">12</text><text x=\"61.0\" y=\"34.0\" fill=\"#333\" text-anchor=\"end\">14</text><text x=\"61.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"end\" font-style=\"italic\">O</text><text x=\"280.0\" y=\"216.0\" fill=\"#222\" font-style=\"italic\">x</text><text x=\"62.0\" y=\"20.0\" fill=\"#222\" font-style=\"italic\">y</text><line clip-path=\"url(#w1c43)\" x1=\"14.0\" y1=\"225.0\" x2=\"300.0\" y2=\"10.5\" stroke=\"#c2185b\" stroke-width=\"2.6\"/><text x=\"264.4\" y=\"33.7\" fill=\"#c2185b\" font-weight=\"bold\" font-style=\"italic\" font-size=\"14\">p</text><line clip-path=\"url(#w1c43)\" x1=\"14.0\" y1=\"69.0\" x2=\"300.0\" y2=\"-2.5\" stroke=\"#0d9488\" stroke-width=\"2.6\"/><text x=\"134.4\" y=\"32.4\" fill=\"#0d9488\" font-weight=\"bold\" font-style=\"italic\" font-size=\"14\">q</text><circle cx=\"66.0\" cy=\"186.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"274.0\" cy=\"30.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"66.0\" cy=\"56.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"170.0\" cy=\"30.0\" r=\"3.5\" fill=\"#222\"/></svg>",
      "opties": [
        "(12, 20)",
        "(10, 5)",
        "(17, 10)",
        "(10, 17)"
      ],
      "antwoord": 3
    },
    {
      "type": "mc",
      "vraag": "Lijn l in de figuur gaat onder andere door het punt (7, 5). Welke formule hoort bij lijn l?",
      "uitleg": "Lijn l snijdt de y-as in (0, −2), dus het startgetal is −2. Tussen de stippen (−1, −3) en (7, 5): rc = 8 / 8 = 1. Dus y = x − 2.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 284 340\" width=\"284\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"12\"><rect x=\"0\" y=\"0\" width=\"284\" height=\"340\" rx=\"12\" fill=\"#ffffff\"/><defs><clipPath id=\"w1c44\"><rect x=\"30.0\" y=\"30.0\" width=\"224.0\" height=\"280.0\"/></clipPath></defs><line x1=\"30.0\" y1=\"310.0\" x2=\"30.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"58.0\" y1=\"310.0\" x2=\"58.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"86.0\" y1=\"310.0\" x2=\"86.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"114.0\" y1=\"310.0\" x2=\"114.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"142.0\" y1=\"310.0\" x2=\"142.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"170.0\" y1=\"310.0\" x2=\"170.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"198.0\" y1=\"310.0\" x2=\"198.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"226.0\" y1=\"310.0\" x2=\"226.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"254.0\" y1=\"310.0\" x2=\"254.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"310.0\" x2=\"254.0\" y2=\"310.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"282.0\" x2=\"254.0\" y2=\"282.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"254.0\" x2=\"254.0\" y2=\"254.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"226.0\" x2=\"254.0\" y2=\"226.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"198.0\" x2=\"254.0\" y2=\"198.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"170.0\" x2=\"254.0\" y2=\"170.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"142.0\" x2=\"254.0\" y2=\"142.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"114.0\" x2=\"254.0\" y2=\"114.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"86.0\" x2=\"254.0\" y2=\"86.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"58.0\" x2=\"254.0\" y2=\"58.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"30.0\" x2=\"254.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"198.0\" x2=\"254.0\" y2=\"198.0\" stroke=\"#222\" stroke-width=\"1.6\"/><line x1=\"58.0\" y1=\"310.0\" x2=\"58.0\" y2=\"30.0\" stroke=\"#222\" stroke-width=\"1.6\"/><text x=\"30.0\" y=\"213.0\" fill=\"#333\" text-anchor=\"middle\">−1</text><text x=\"86.0\" y=\"213.0\" fill=\"#333\" text-anchor=\"middle\">1</text><text x=\"114.0\" y=\"213.0\" fill=\"#333\" text-anchor=\"middle\">2</text><text x=\"142.0\" y=\"213.0\" fill=\"#333\" text-anchor=\"middle\">3</text><text x=\"170.0\" y=\"213.0\" fill=\"#333\" text-anchor=\"middle\">4</text><text x=\"198.0\" y=\"213.0\" fill=\"#333\" text-anchor=\"middle\">5</text><text x=\"226.0\" y=\"213.0\" fill=\"#333\" text-anchor=\"middle\">6</text><text x=\"254.0\" y=\"213.0\" fill=\"#333\" text-anchor=\"middle\">7</text><text x=\"53.0\" y=\"314.0\" fill=\"#333\" text-anchor=\"end\">−4</text><text x=\"53.0\" y=\"286.0\" fill=\"#333\" text-anchor=\"end\">−3</text><text x=\"53.0\" y=\"258.0\" fill=\"#333\" text-anchor=\"end\">−2</text><text x=\"53.0\" y=\"230.0\" fill=\"#333\" text-anchor=\"end\">−1</text><text x=\"53.0\" y=\"174.0\" fill=\"#333\" text-anchor=\"end\">1</text><text x=\"53.0\" y=\"146.0\" fill=\"#333\" text-anchor=\"end\">2</text><text x=\"53.0\" y=\"118.0\" fill=\"#333\" text-anchor=\"end\">3</text><text x=\"53.0\" y=\"90.0\" fill=\"#333\" text-anchor=\"end\">4</text><text x=\"53.0\" y=\"62.0\" fill=\"#333\" text-anchor=\"end\">5</text><text x=\"53.0\" y=\"34.0\" fill=\"#333\" text-anchor=\"end\">6</text><text x=\"53.0\" y=\"213.0\" fill=\"#333\" text-anchor=\"end\" font-style=\"italic\">O</text><text x=\"260.0\" y=\"202.0\" fill=\"#222\" font-style=\"italic\">x</text><text x=\"54.0\" y=\"20.0\" fill=\"#222\" font-style=\"italic\">y</text><line clip-path=\"url(#w1c44)\" x1=\"2.0\" y1=\"310.0\" x2=\"282.0\" y2=\"30.0\" stroke=\"#c2185b\" stroke-width=\"2.6\"/><text x=\"243.2\" y=\"66.8\" fill=\"#c2185b\" font-weight=\"bold\" font-style=\"italic\" font-size=\"14\">l</text><circle cx=\"30.0\" cy=\"282.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"254.0\" cy=\"58.0\" r=\"3.5\" fill=\"#222\"/></svg>",
      "opties": [
        "y = −x − 2",
        "y = x − 2",
        "y = x − 1",
        "y = x + 2"
      ],
      "antwoord": 1
    },
    {
      "type": "invul",
      "vraag": "Bereken de y-coördinaat van de top van de parabool bij de formule y = 2x² + 20x + 44.",
      "antwoord": "-6",
      "uitleg": "1 Uit x = 0 volgt y = 44. 2 2x² + 20x + 44 = 44 → 2x² + 20x = 0 → x(2x + 20) = 0 → x = 0 of x = −10. 3 De x-coördinaat van de top ligt midden tussen 0 en −10: x = −5. 4 y = 2·(−5)² + 20 · (−5) + 44 = −6. 5 De top is (−5, −6)."
    },
    {
      "type": "invul",
      "vraag": "Bereken de x-coördinaat van de top van de parabool bij de formule y = 3x² + 30x + 80.",
      "antwoord": "-5",
      "uitleg": "1 Uit x = 0 volgt y = 80. 2 3x² + 30x + 80 = 80 → 3x² + 30x = 0 → x(3x + 30) = 0 → x = 0 of x = −10. 3 De x-coördinaat van de top ligt midden tussen 0 en −10: x = −5. 4 y = 3·(−5)² + 30 · (−5) + 80 = 5. 5 De top is (−5, 5)."
    },
    {
      "type": "mc",
      "vraag": "Gegeven zijn de formules y = 3x² + x + 7, y = −½x² + 2x + 2, y = 5x² + 7x − 7 en y = −4x² + 7x + 2. Bij welke formule is de parabool het breedst?",
      "uitleg": "Vergelijk de getallen voor x²: 3, −½, 5, −4. Het dichtst bij 0 ligt −½, dus die parabool is het breedst.",
      "opties": [
        "y = −½x² + 2x + 2",
        "y = 3x² + x + 7",
        "y = 5x² + 7x − 7",
        "y = −4x² + 7x + 2"
      ],
      "antwoord": 0
    },
    {
      "type": "waaronwaar",
      "vraag": "De parabool bij y = −3x² + x + 7 gaat door de oorsprong.",
      "antwoord": false,
      "uitleg": "Onwaar. Door de oorsprong ⇔ c = 0: bij x = 0 moet y = 0 zijn. Hier is c = 7."
    },
    {
      "type": "invul",
      "vraag": "Substitueer M: t = −2a − 4 in P: b = 2t − 5 en vereenvoudig tot b = …a + …. Welk getal staat er vóór a?",
      "antwoord": "-4",
      "uitleg": "Vervang t door (−2a − 4), met haakjes: b = 2(−2a − 4) − 5 = −4a − 8 − 5 = −4a − 13. Het getal vóór de haakjes keer álle termen, ook het losse getal."
    },
    {
      "type": "mc",
      "vraag": "Gegeven zijn de formules A: N = −5a − 10 en B: a = 20 − 5q. Substitueer formule B in formule A en vereenvoudig het resultaat.",
      "uitleg": "N = −5(−5q + 20) − 10 = 25q − 100 − 10, dus N = 25q − 110. Let op de haakjes: alles binnen de haakjes wordt met −5 vermenigvuldigd.",
      "opties": [
        "N = 25q − 110",
        "N = −10q + 10",
        "N = 25q + 10",
        "N = 25q − 90"
      ],
      "antwoord": 0
    },
    {
      "type": "waaronwaar",
      "vraag": "Bij de formule y = −2x² + 16x − 34 hoort het punt (3, −4).",
      "antwoord": true,
      "uitleg": "Waar. x = 3 invullen: y = −2·3² + 16 · 3 − 34 = −4."
    },
    {
      "type": "waaronwaar",
      "vraag": "Bij de formule y = −2x² + 4x − 1 hoort het punt (2, −3).",
      "antwoord": false,
      "uitleg": "Onwaar. x = 2 invullen: y = −2·2² + 4 · 2 − 1 = −1."
    }
  ]
});
