/* Duru's Wiskunde (HAVO 3) — Herkansing H3 · Gemengd 7 — alle toetsvragen
   Gegenereerd met tools/gen_wiskunde_herkansing_h3_gemengd.py */
DURU.registerExamen({
  "id": "ex-wiskunde-herkansing-h3-16",
  "hoofdstuk": 91,
  "paragraaf": "mix",
  "titel": "Herkansing H3 · Gemengd 7 — alle toetsvragen",
  "vak": "Wiskunde · Herkansing H3",
  "icoon": "🔁",
  "duurMin": 35,
  "vragen": [
    {
      "type": "invul",
      "vraag": "Het wegdek van een brug gaat van punt O naar punt P. Met h = −0,005(a − 75)² + 30 bereken je de hoogte h in meters van de boog boven het wegdek, op a meter van O. De boog is boven P even hoog als boven O. Bereken OP in meters.",
      "antwoord": "150",
      "uitleg": "De top ligt bij a = 75 (dan is het kwadraat 0). O ligt 75 m links van de top, P even hoog dus 75 m rechts: OP = 2 · 75 = 150 m."
    },
    {
      "type": "invul",
      "vraag": "Het wegdek van een brug gaat van punt O naar punt P. Met h = −0,002(a − 30)² + 31 bereken je de hoogte h in meters van de boog boven het wegdek, op a meter van O. Hoeveel meter hoog is de boog op 20 meter van O?",
      "antwoord": "30,8",
      "uitleg": "a = 20: h = −0,002 · (20 − 30)² + 31 = −0,002 · (−10)² + 31 = −0,002 · 100 + 31 = −0,2 + 31 = 30,8. Let op: (−10)² is positief."
    },
    {
      "type": "waaronwaar",
      "vraag": "De bovenkant van een korf hangt 3 meter hoog. De baan van de bal is h = −¾a² + 3,25a + 2, met h de hoogte in meters en a de afstand in meters vanaf de speler. De speler staat 4 meter van de korf. Bewering: op 4 meter afstand is de bal precies 3 meter hoog.",
      "antwoord": true,
      "uitleg": "Waar. a = 4: h = −0,75 · 16 + 3,25 · 4 + 2 = −12 + 13 + 2 = 3. Dat is precies de hoogte van de korf."
    },
    {
      "type": "invul",
      "vraag": "De formule h = 2a − 0,25a² hoort bij de hoogte van een tunnelboog. Hierin is h de hoogte in meters en a de horizontale afstand in meters vanaf de linkermuur. Hoeveel meter is de tunnel breed op de grond?",
      "antwoord": "8",
      "uitleg": "2a − 0,25a² = 0 → a(2 − 0,25a) = 0 → a = 0 of a = 2 / 0,25 = 8. De tunnel is 8 m breed. Midden: a = 4, h = 2 · 4 − 0,25 · 4² = 4 m."
    },
    {
      "type": "invul",
      "vraag": "Bereken de x-coördinaat van de top van de parabool bij y = ½(x − 6)(x + 2).",
      "antwoord": "2",
      "uitleg": "½(x − 6)(x + 2) = 0 → x = 6 of x = −2: de snijpunten met de x-as zijn (6, 0) en (−2, 0). De top ligt midden tussen x = 6 en x = −2: x = (6 + (−2)) / 2 = 2. y = ½ · (2 − 6)(2 − (−2)) = −8. Top (2, −8)."
    },
    {
      "type": "mc",
      "vraag": "Wat voor grafiek hoort bij de formule y = x(8 − 5x) − 3x²?",
      "uitleg": "x(8 − 5x) = −5x² + 8x. Samen met −3x²: y = −8x² + 8x.",
      "opties": [
        "een bergparabool, want na haakjes wegwerken staat er −8x²",
        "een dalparabool, want de formule begint met een plusteken",
        "een rechte lijn, want er staan haakjes in de formule",
        "een dalparabool, want na haakjes wegwerken staat er 8x²"
      ],
      "antwoord": 0
    },
    {
      "type": "mc",
      "vraag": "Wat voor grafiek hoort bij de formule y = x(3 − 3x) + 6x²?",
      "uitleg": "x(3 − 3x) = −3x² + 3x. Samen met 6x²: y = 3x² + 3x.",
      "opties": [
        "een bergparabool, want de formule begint met een minteken",
        "een rechte lijn, want er staan haakjes in de formule",
        "een dalparabool, want na haakjes wegwerken staat er 3x²",
        "een bergparabool, want na haakjes wegwerken staat er −3x²"
      ],
      "antwoord": 2
    },
    {
      "type": "invul",
      "vraag": "Het aantal verkeersongelukken in een stad neemt al jaren met 5% per jaar af. In 2022 waren het er 460. Hoeveel waren het er in 2021? Rond af op een geheel getal.",
      "antwoord": "484",
      "uitleg": "Groeifactor 0,95. Een jaar terug: delen, 460 : 0,95 ≈ 484,2 → 484. (Niet 460 · 1,05!)",
      "tolerantie": 1
    },
    {
      "type": "invul",
      "vraag": "In 2019 had dorp A 3620 inwoners; het aantal groeit exponentieel met groeifactor 1,02. In 2021 had dorp B 4240 inwoners; dat aantal groeit exponentieel met 8% per jaar. Hoeveel inwoners had dorp A in 2016? Rond af op een geheel getal.",
      "antwoord": "3411",
      "uitleg": "2016 ligt 3 jaar vóór 2019: terug in de tijd = delen. 3620 : 1,02^3 ≈ 3411.",
      "tolerantie": 1.5
    },
    {
      "type": "invul",
      "vraag": "Het aantal muggen verandert exponentieel met groeifactor 0,85 per uur. Om 10.00 uur zijn er 2400 muggen. Hoeveel muggen waren er om 09.00 uur? Rond af op een geheel getal.",
      "antwoord": "2824",
      "uitleg": "Terug in de tijd: delen door de groeifactor. 2400 : 0,85 ≈ 2823,5 → 2824 muggen.",
      "tolerantie": 1
    },
    {
      "type": "mc",
      "vraag": "Lijn p gaat door (0, −1) en lijn q door (0, 11). De lijnen snijden elkaar buiten de figuur. Stel bij beide lijnen een formule op en bereken de coördinaten van het snijpunt.",
      "uitleg": "Lijn p: y = 2x − 1. Lijn q: y = x + 11. Gelijkstellen: 2x − 1 = x + 11 geeft x = 12 en y = 23.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 304 268\" width=\"304\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"12\"><rect x=\"0\" y=\"0\" width=\"304\" height=\"268\" rx=\"12\" fill=\"#ffffff\"/><defs><clipPath id=\"w1c847\"><rect x=\"40.0\" y=\"30.0\" width=\"234.0\" height=\"208.0\"/></clipPath></defs><line x1=\"40.0\" y1=\"238.0\" x2=\"40.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"66.0\" y1=\"238.0\" x2=\"66.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"92.0\" y1=\"238.0\" x2=\"92.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"118.0\" y1=\"238.0\" x2=\"118.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"144.0\" y1=\"238.0\" x2=\"144.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"170.0\" y1=\"238.0\" x2=\"170.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"196.0\" y1=\"238.0\" x2=\"196.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"222.0\" y1=\"238.0\" x2=\"222.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"248.0\" y1=\"238.0\" x2=\"248.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"274.0\" y1=\"238.0\" x2=\"274.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"238.0\" x2=\"274.0\" y2=\"238.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"212.0\" x2=\"274.0\" y2=\"212.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"186.0\" x2=\"274.0\" y2=\"186.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"160.0\" x2=\"274.0\" y2=\"160.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"134.0\" x2=\"274.0\" y2=\"134.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"108.0\" x2=\"274.0\" y2=\"108.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"82.0\" x2=\"274.0\" y2=\"82.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"56.0\" x2=\"274.0\" y2=\"56.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"30.0\" x2=\"274.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"212.0\" x2=\"274.0\" y2=\"212.0\" stroke=\"#222\" stroke-width=\"1.6\"/><line x1=\"66.0\" y1=\"238.0\" x2=\"66.0\" y2=\"30.0\" stroke=\"#222\" stroke-width=\"1.6\"/><text x=\"40.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">−1</text><text x=\"92.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">1</text><text x=\"118.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">2</text><text x=\"144.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">3</text><text x=\"170.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">4</text><text x=\"196.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">5</text><text x=\"222.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">6</text><text x=\"248.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">7</text><text x=\"274.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">8</text><text x=\"61.0\" y=\"242.0\" fill=\"#333\" text-anchor=\"end\">−2</text><text x=\"61.0\" y=\"190.0\" fill=\"#333\" text-anchor=\"end\">2</text><text x=\"61.0\" y=\"164.0\" fill=\"#333\" text-anchor=\"end\">4</text><text x=\"61.0\" y=\"138.0\" fill=\"#333\" text-anchor=\"end\">6</text><text x=\"61.0\" y=\"112.0\" fill=\"#333\" text-anchor=\"end\">8</text><text x=\"61.0\" y=\"86.0\" fill=\"#333\" text-anchor=\"end\">10</text><text x=\"61.0\" y=\"60.0\" fill=\"#333\" text-anchor=\"end\">12</text><text x=\"61.0\" y=\"34.0\" fill=\"#333\" text-anchor=\"end\">14</text><text x=\"61.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"end\" font-style=\"italic\">O</text><text x=\"280.0\" y=\"216.0\" fill=\"#222\" font-style=\"italic\">x</text><text x=\"62.0\" y=\"20.0\" fill=\"#222\" font-style=\"italic\">y</text><line clip-path=\"url(#w1c847)\" x1=\"14.0\" y1=\"277.0\" x2=\"300.0\" y2=\"-9.0\" stroke=\"#c2185b\" stroke-width=\"2.6\"/><text x=\"251.4\" y=\"37.6\" fill=\"#c2185b\" font-weight=\"bold\" font-style=\"italic\" font-size=\"14\">p</text><line clip-path=\"url(#w1c847)\" x1=\"14.0\" y1=\"95.0\" x2=\"300.0\" y2=\"-48.0\" stroke=\"#0d9488\" stroke-width=\"2.6\"/><text x=\"134.4\" y=\"29.8\" fill=\"#0d9488\" font-weight=\"bold\" font-style=\"italic\" font-size=\"14\">q</text><circle cx=\"66.0\" cy=\"225.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"248.0\" cy=\"43.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"66.0\" cy=\"69.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"144.0\" cy=\"30.0\" r=\"3.5\" fill=\"#222\"/></svg>",
      "opties": [
        "(12, 23)",
        "(12, 12)",
        "(23, 12)",
        "(14, 27)"
      ],
      "antwoord": 0
    },
    {
      "type": "invul",
      "vraag": "Bereken de y-coördinaat van het snijpunt van de lijnen y = x + 11 en y = 2x + 3.",
      "antwoord": "19",
      "uitleg": "x + 11 = 2x + 3 geeft x = 8. Invullen: y = 1 · 8 + 11 = 19. Controle in de andere formule: 19."
    },
    {
      "type": "invul",
      "vraag": "Bereken de x-coördinaat van de top van de parabool bij de formule y = −3x² + 6x − 6.",
      "antwoord": "1",
      "uitleg": "1 Uit x = 0 volgt y = −6. 2 −3x² + 6x − 6 = −6 → −3x² + 6x = 0 → x(−3x + 6) = 0 → x = 0 of x = 2. 3 De x-coördinaat van de top ligt midden tussen 0 en 2: x = 1. 4 y = −3·1² + 6 · 1 − 6 = −3. 5 De top is (1, −3)."
    },
    {
      "type": "invul",
      "vraag": "Bereken de x-coördinaat van de top van de parabool bij de formule y = 3x² − 18x + 29.",
      "antwoord": "3",
      "uitleg": "1 Uit x = 0 volgt y = 29. 2 3x² − 18x + 29 = 29 → 3x² − 18x = 0 → x(3x − 18) = 0 → x = 0 of x = 6. 3 De x-coördinaat van de top ligt midden tussen 0 en 6: x = 3. 4 y = 3·3² − 18 · 3 + 29 = 2. 5 De top is (3, 2)."
    },
    {
      "type": "invul",
      "vraag": "Geef de y-coördinaat van het snijpunt van de parabool bij y = ½(x + 5)(x − 9) met de y-as.",
      "antwoord": "-22,5",
      "uitleg": "Vul x = 0 in: y = ½ · (0 − (−5))(0 − 9) = −22,5. Het snijpunt is (0, −22,5)."
    },
    {
      "type": "mc",
      "vraag": "Gegeven zijn de formules y = −x² − x + 6, y = −3x² − x − 7, y = ½x² − 4x + 5 en y = ⅓x² + x − 8. Bij welke formule is de parabool het breedst?",
      "uitleg": "Vergelijk de getallen voor x²: −1, −3, ½, ⅓. Het dichtst bij 0 ligt ⅓, dus die parabool is het breedst.",
      "opties": [
        "y = ½x² − 4x + 5",
        "y = ⅓x² + x − 8",
        "y = −x² − x + 6",
        "y = −3x² − x − 7"
      ],
      "antwoord": 1
    },
    {
      "type": "mc",
      "vraag": "Gegeven zijn de formules A: w = 40 − 3s en B: s = 4r + 23. Substitueer formule B in formule A en vereenvoudig het resultaat.",
      "uitleg": "w = −3(4r + 23) + 40 = −12r − 69 + 40, dus w = −12r − 29. Let op de haakjes: alles binnen de haakjes wordt met −3 vermenigvuldigd.",
      "opties": [
        "w = r + 63",
        "w = −12r − 109",
        "w = −12r + 63",
        "w = −12r − 29"
      ],
      "antwoord": 3
    },
    {
      "type": "mc",
      "vraag": "Substitueer de formule −5a + 5q = 10 in de formule p = −2q − 3 en vereenvoudig. (Herleid eerst de eerste formule naar q = …)",
      "uitleg": "5q = 10 + 5a, dus q = a + 2. Invullen: p = −2(a + 2) − 3 = −2a − 7.",
      "opties": [
        "p = −2a − 1",
        "p = −2a − 7",
        "p = a − 7",
        "p = 2a − 7"
      ],
      "antwoord": 1
    },
    {
      "type": "waaronwaar",
      "vraag": "Bij de formule y = x² + 10x + 17 hoort het punt (−7, −2).",
      "antwoord": false,
      "uitleg": "Onwaar. x = −7 invullen: y = (−7)² + 10 · (−7) + 17 = −4."
    },
    {
      "type": "invul",
      "vraag": "Voor de parabool bij y = 3x² − 24x + 54 is de tabel gemaakt rondom de top (4, 6). Welk getal hoort in de tabel bij x = 5?",
      "antwoord": "9",
      "uitleg": "y = 3·5² − 24 · 5 + 54 = 9.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 210 62\" width=\"210\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"13\"><rect x=\"1\" y=\"1\" width=\"208\" height=\"60\" rx=\"8\" fill=\"#ffffff\" stroke=\"#9aa3b2\"/><rect x=\"1\" y=\"1\" width=\"26\" height=\"30\" fill=\"#fde7ef\"/><text x=\"14.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">x</text><line x1=\"27\" y1=\"1\" x2=\"27\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"40.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">1</text><line x1=\"53\" y1=\"1\" x2=\"53\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"66.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">2</text><line x1=\"79\" y1=\"1\" x2=\"79\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"92.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">3</text><line x1=\"105\" y1=\"1\" x2=\"105\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"118.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">4</text><line x1=\"131\" y1=\"1\" x2=\"131\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"144.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">5</text><line x1=\"157\" y1=\"1\" x2=\"157\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"170.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">6</text><line x1=\"183\" y1=\"1\" x2=\"183\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"196.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">7</text><rect x=\"1\" y=\"31\" width=\"26\" height=\"30\" fill=\"#fde7ef\"/><text x=\"14.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">y</text><line x1=\"27\" y1=\"31\" x2=\"27\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"40.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"53\" y1=\"31\" x2=\"53\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"66.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"79\" y1=\"31\" x2=\"79\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"92.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"105\" y1=\"31\" x2=\"105\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"118.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">6</text><line x1=\"131\" y1=\"31\" x2=\"131\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"144.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"157\" y1=\"31\" x2=\"157\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"170.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"183\" y1=\"31\" x2=\"183\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"196.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"1\" y1=\"31\" x2=\"209\" y2=\"31\" stroke=\"#9aa3b2\"/></svg>"
    }
  ]
});
