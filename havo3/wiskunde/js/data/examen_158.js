/* Duru's Wiskunde (HAVO 3) — Herkansing H3 · Zwakke punten 8 — haakjes, top, groei
   Gegenereerd met tools/gen_wiskunde_herkansing_h3_zwakte.py */
DURU.registerExamen({
  "id": "ex-wiskunde-herkansing-h3-27",
  "hoofdstuk": 91,
  "paragraaf": "mix",
  "titel": "Herkansing H3 · Zwakke punten 8 — haakjes, top, groei",
  "vak": "Wiskunde · Herkansing H3",
  "icoon": "🎯",
  "duurMin": 35,
  "vragen": [
    {
      "type": "invul",
      "vraag": "Schrijf y = (x − 2)(x − 1) zonder haakjes: y = x² + …x + …. Welk getal staat er vóór x? (Tip: tel de twee getallen in de haakjes op.)",
      "antwoord": "-3",
      "uitleg": "Elke term uit het eerste haakje keer elke term uit het tweede: x · x = x², x · (−1) = −1x, −2 · x = −2x, −2 · (−1) = 2. Samen: y = x² − 3x + 2. Vóór x staat −2 + (−1) = −3."
    },
    {
      "type": "invul",
      "vraag": "Schrijf y = (x − 2)(x − 1) zonder haakjes: y = x² + …x + …. Welk getal staat er los? (Tip: vermenigvuldig de twee getallen in de haakjes.)",
      "antwoord": "2",
      "uitleg": "Elke term uit het eerste haakje keer elke term uit het tweede: x · x = x², x · (−1) = −1x, −2 · x = −2x, −2 · (−1) = 2. Samen: y = x² − 3x + 2. Los getal = −2 · (−1) = 2; min keer min is plus."
    },
    {
      "type": "invul",
      "vraag": "Schrijf y = 3(x + 1)(x − 6) in de vorm y = ax² + bx + c. Hoe groot is b?",
      "antwoord": "-15",
      "uitleg": "(x + 1)(x − 6) = x² − 5x − 6; keer 3 geeft y = 3x² − 15x − 18, dus b = −15."
    },
    {
      "type": "invul",
      "vraag": "Een parabool snijdt de x-as in x = −1 en x = 5. De top ligt precies in het midden tussen die twee punten. Bereken de x-coördinaat van de top. Een breuk of decimaal getal mag.",
      "antwoord": "2",
      "uitleg": "Midden = (eerste + tweede) : 2 = (−1 + 5) : 2 = 4 : 2 = 2. Zo vind je ook de top van een tunnelboog of van y = a(x − p)(x − q): eerst de nulpunten, dan het midden."
    },
    {
      "type": "invul",
      "vraag": "Bereken de x-coördinaat van de top van de parabool bij y = −(x − 9)(x − 4). Een breuk of decimaal getal mag.",
      "antwoord": "6,5",
      "uitleg": "−(x − 9)(x − 4) = 0 → x = 9 of x = 4: de snijpunten met de x-as zijn (9, 0) en (4, 0). De top ligt midden tussen x = 9 en x = 4: x = (9 + 4) / 2 = 6,5. y = −(6,5 − 9)(6,5 − 4) = 6,25. Top (6,5, 6,25)."
    },
    {
      "type": "invul",
      "vraag": "Een tunnelboog hoort bij h = 10a − 2a² (h en a in meters, a vanaf de linkermuur). Stap 1: haal a buiten haakjes: h = a(10 − 2a). Stap 2: h = 0 als a = 0 of als 10 − 2a = 0. Bereken die tweede a: hoe breed is de tunnel in meters?",
      "antwoord": "5",
      "uitleg": "10 − 2a = 0 → 2a = 10 → a = 10 : 2 = 5. De tunnel loopt van a = 0 tot a = 5, dus 5 m breed. Het hoogste punt ligt in het midden, bij a = 2,5."
    },
    {
      "type": "mc",
      "vraag": "Het aantal leden van een sportclub is nu 5000 en neemt elk jaar met 6% af. Welke formule hoort bij het aantal A na t jaar?",
      "uitleg": "Elk jaar een vast percentage: exponentieel met groeifactor 0,94 (94%). A = begin · 0,94ᵗ.",
      "opties": [
        "A = 5000 · 0,06ᵗ",
        "A = 5000 · 1,06ᵗ",
        "A = 5000 − 6t",
        "A = 5000 · 0,94ᵗ"
      ],
      "antwoord": 3
    },
    {
      "type": "invul",
      "vraag": "Bij een hangbrug hoort de formule h = 0,025a² − a + 24. Hierin is h de hoogte boven de grond in meters en a de afstand in meters vanaf punt P (a = 0). Hoeveel meter hangt de brug minimaal boven de grond?",
      "antwoord": "14",
      "uitleg": "P ligt op hoogte 24. Zelfde hoogte: 0,025a² − a = 0 → a = 0 of a = 1 / 0,025 = 40. Laagste punt in het midden: a = 20, h = 14 m."
    },
    {
      "type": "mc",
      "vraag": "Wat voor grafiek hoort bij de formule y = (9 − x)(9 + x) − 2x²?",
      "uitleg": "(9 − x)(9 + x) = −x² + 81. Samen met −2x²: y = −3x² + 81.",
      "opties": [
        "een bergparabool, want na haakjes wegwerken staat er −3x²",
        "een dalparabool, want na haakjes wegwerken staat er 3x²",
        "een dalparabool, want de formule begint met een plusteken",
        "een rechte lijn, want er staan haakjes in de formule"
      ],
      "antwoord": 0
    },
    {
      "type": "mc",
      "vraag": "In de figuur zie je een parabool met top (1, 5). Welke formule hoort bij deze parabool?",
      "uitleg": "1 Uit x = 0 volgt y = 6. 2 x² − 2x + 6 = 6 → x² − 2x = 0 → x(x − 2) = 0 → x = 0 of x = 2. 3 De x-coördinaat van de top ligt midden tussen 0 en 2: x = 1. 4 y = 1² − 2 · 1 + 6 = 5. 5 De top is (1, 5). Bij de andere formules ligt de top ergens anders of is het een bergparabool.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 378 252\" width=\"378\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"12\"><rect x=\"0\" y=\"0\" width=\"378\" height=\"252\" rx=\"12\" fill=\"#ffffff\"/><defs><clipPath id=\"w1c819\"><rect x=\"40.0\" y=\"30.0\" width=\"288.0\" height=\"192.0\"/></clipPath></defs><line x1=\"40.0\" y1=\"222.0\" x2=\"40.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"64.0\" y1=\"222.0\" x2=\"64.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"88.0\" y1=\"222.0\" x2=\"88.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"112.0\" y1=\"222.0\" x2=\"112.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"136.0\" y1=\"222.0\" x2=\"136.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"160.0\" y1=\"222.0\" x2=\"160.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"184.0\" y1=\"222.0\" x2=\"184.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"208.0\" y1=\"222.0\" x2=\"208.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"232.0\" y1=\"222.0\" x2=\"232.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"256.0\" y1=\"222.0\" x2=\"256.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"280.0\" y1=\"222.0\" x2=\"280.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"304.0\" y1=\"222.0\" x2=\"304.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"328.0\" y1=\"222.0\" x2=\"328.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"222.0\" x2=\"328.0\" y2=\"222.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"198.0\" x2=\"328.0\" y2=\"198.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"174.0\" x2=\"328.0\" y2=\"174.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"150.0\" x2=\"328.0\" y2=\"150.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"126.0\" x2=\"328.0\" y2=\"126.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"102.0\" x2=\"328.0\" y2=\"102.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"78.0\" x2=\"328.0\" y2=\"78.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"54.0\" x2=\"328.0\" y2=\"54.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"30.0\" x2=\"328.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"126.0\" x2=\"328.0\" y2=\"126.0\" stroke=\"#222\" stroke-width=\"1.6\"/><line x1=\"184.0\" y1=\"222.0\" x2=\"184.0\" y2=\"30.0\" stroke=\"#222\" stroke-width=\"1.6\"/><text x=\"40.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−6</text><text x=\"64.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−5</text><text x=\"88.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−4</text><text x=\"112.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−3</text><text x=\"136.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−2</text><text x=\"160.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−1</text><text x=\"208.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">1</text><text x=\"232.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">2</text><text x=\"256.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">3</text><text x=\"280.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">4</text><text x=\"304.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">5</text><text x=\"328.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">6</text><text x=\"179.0\" y=\"226.0\" fill=\"#333\" text-anchor=\"end\">−8</text><text x=\"179.0\" y=\"202.0\" fill=\"#333\" text-anchor=\"end\">−6</text><text x=\"179.0\" y=\"178.0\" fill=\"#333\" text-anchor=\"end\">−4</text><text x=\"179.0\" y=\"154.0\" fill=\"#333\" text-anchor=\"end\">−2</text><text x=\"179.0\" y=\"106.0\" fill=\"#333\" text-anchor=\"end\">2</text><text x=\"179.0\" y=\"82.0\" fill=\"#333\" text-anchor=\"end\">4</text><text x=\"179.0\" y=\"58.0\" fill=\"#333\" text-anchor=\"end\">6</text><text x=\"179.0\" y=\"34.0\" fill=\"#333\" text-anchor=\"end\">8</text><text x=\"179.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"end\" font-style=\"italic\">O</text><text x=\"334.0\" y=\"130.0\" fill=\"#222\" font-style=\"italic\">x</text><text x=\"180.0\" y=\"20.0\" fill=\"#222\" font-style=\"italic\">y</text><polyline clip-path=\"url(#w1c819)\" points=\"40.0,-522.0 43.6,-497.1 47.2,-472.7 50.8,-448.8 54.4,-425.5 58.0,-402.8 61.6,-380.5 65.2,-358.8 68.8,-337.7 72.4,-317.1 76.0,-297.0 79.6,-277.5 83.2,-258.5 86.8,-240.0 90.4,-222.1 94.0,-204.8 97.6,-187.9 101.2,-171.6 104.8,-155.9 108.4,-140.7 112.0,-126.0 115.6,-111.9 119.2,-98.3 122.8,-85.2 126.4,-72.7 130.0,-60.8 133.6,-49.3 137.2,-38.4 140.8,-28.1 144.4,-18.3 148.0,-9.0 151.6,-0.3 155.2,7.9 158.8,15.6 162.4,22.7 166.0,29.2 169.6,35.3 173.2,40.8 176.8,45.7 180.4,50.1 184.0,54.0 187.6,57.3 191.2,60.1 194.8,62.4 198.4,64.1 202.0,65.2 205.6,65.9 209.2,66.0 212.8,65.5 216.4,64.5 220.0,63.0 223.6,60.9 227.2,58.3 230.8,55.2 234.4,51.5 238.0,47.2 241.6,42.5 245.2,37.2 248.8,31.3 252.4,24.9 256.0,18.0 259.6,10.5 263.2,2.5 266.8,-6.0 270.4,-15.1 274.0,-24.8 277.6,-34.9 281.2,-45.6 284.8,-56.9 288.4,-68.7 292.0,-81.0 295.6,-93.9 299.2,-107.3 302.8,-121.2 306.4,-135.7 310.0,-150.8 313.6,-166.3 317.2,-182.4 320.8,-199.1 324.4,-216.3 328.0,-234.0\" fill=\"none\" stroke=\"#c2185b\" stroke-width=\"2.6\"/><circle cx=\"208.0\" cy=\"66.0\" r=\"3.5\" fill=\"#222\"/><text x=\"214.0\" y=\"60.0\" fill=\"#222\" font-size=\"11\">(1, 5)</text></svg>",
      "opties": [
        "y = −x² + 2x − 6",
        "y = x² + 2x + 6",
        "y = x² − 2x + 8",
        "y = x² − 2x + 6"
      ],
      "antwoord": 3
    },
    {
      "type": "invul",
      "vraag": "Geef de formule van de symmetrieas van de parabool bij y = −x² + 10x − 19. Vul in: x = …",
      "antwoord": "5",
      "uitleg": "1 Uit x = 0 volgt y = −19. 2 −x² + 10x − 19 = −19 → −x² + 10x = 0 → x(−x + 10) = 0 → x = 0 of x = 10. 3 De x-coördinaat van de top ligt midden tussen 0 en 10: x = 5. 4 y = −5² + 10 · 5 − 19 = 6. 5 De top is (5, 6). De symmetrieas is de lijn x = 5."
    },
    {
      "type": "mc",
      "vraag": "Lijn p gaat door (0, 1) en lijn q door (0, 8). De lijnen snijden elkaar buiten de figuur. Stel bij beide lijnen een formule op en bereken de coördinaten van het snijpunt.",
      "uitleg": "Lijn p: y = 0,5x + 1. Lijn q: y = 0,25x + 8. Gelijkstellen: 0,5x + 1 = 0,25x + 8 geeft x = 28 en y = 15.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 304 268\" width=\"304\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"12\"><rect x=\"0\" y=\"0\" width=\"304\" height=\"268\" rx=\"12\" fill=\"#ffffff\"/><defs><clipPath id=\"w1c822\"><rect x=\"40.0\" y=\"30.0\" width=\"234.0\" height=\"208.0\"/></clipPath></defs><line x1=\"40.0\" y1=\"238.0\" x2=\"40.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"66.0\" y1=\"238.0\" x2=\"66.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"92.0\" y1=\"238.0\" x2=\"92.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"118.0\" y1=\"238.0\" x2=\"118.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"144.0\" y1=\"238.0\" x2=\"144.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"170.0\" y1=\"238.0\" x2=\"170.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"196.0\" y1=\"238.0\" x2=\"196.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"222.0\" y1=\"238.0\" x2=\"222.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"248.0\" y1=\"238.0\" x2=\"248.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"274.0\" y1=\"238.0\" x2=\"274.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"238.0\" x2=\"274.0\" y2=\"238.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"212.0\" x2=\"274.0\" y2=\"212.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"186.0\" x2=\"274.0\" y2=\"186.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"160.0\" x2=\"274.0\" y2=\"160.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"134.0\" x2=\"274.0\" y2=\"134.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"108.0\" x2=\"274.0\" y2=\"108.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"82.0\" x2=\"274.0\" y2=\"82.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"56.0\" x2=\"274.0\" y2=\"56.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"30.0\" x2=\"274.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"212.0\" x2=\"274.0\" y2=\"212.0\" stroke=\"#222\" stroke-width=\"1.6\"/><line x1=\"66.0\" y1=\"238.0\" x2=\"66.0\" y2=\"30.0\" stroke=\"#222\" stroke-width=\"1.6\"/><text x=\"40.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">−1</text><text x=\"92.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">1</text><text x=\"118.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">2</text><text x=\"144.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">3</text><text x=\"170.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">4</text><text x=\"196.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">5</text><text x=\"222.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">6</text><text x=\"248.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">7</text><text x=\"274.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">8</text><text x=\"61.0\" y=\"242.0\" fill=\"#333\" text-anchor=\"end\">−2</text><text x=\"61.0\" y=\"190.0\" fill=\"#333\" text-anchor=\"end\">2</text><text x=\"61.0\" y=\"164.0\" fill=\"#333\" text-anchor=\"end\">4</text><text x=\"61.0\" y=\"138.0\" fill=\"#333\" text-anchor=\"end\">6</text><text x=\"61.0\" y=\"112.0\" fill=\"#333\" text-anchor=\"end\">8</text><text x=\"61.0\" y=\"86.0\" fill=\"#333\" text-anchor=\"end\">10</text><text x=\"61.0\" y=\"60.0\" fill=\"#333\" text-anchor=\"end\">12</text><text x=\"61.0\" y=\"34.0\" fill=\"#333\" text-anchor=\"end\">14</text><text x=\"61.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"end\" font-style=\"italic\">O</text><text x=\"280.0\" y=\"216.0\" fill=\"#222\" font-style=\"italic\">x</text><text x=\"62.0\" y=\"20.0\" fill=\"#222\" font-style=\"italic\">y</text><line clip-path=\"url(#w1c822)\" x1=\"14.0\" y1=\"212.0\" x2=\"300.0\" y2=\"140.5\" stroke=\"#c2185b\" stroke-width=\"2.6\"/><text x=\"264.4\" y=\"142.9\" fill=\"#c2185b\" font-weight=\"bold\" font-style=\"italic\" font-size=\"14\">p</text><line clip-path=\"url(#w1c822)\" x1=\"14.0\" y1=\"114.5\" x2=\"300.0\" y2=\"78.8\" stroke=\"#0d9488\" stroke-width=\"2.6\"/><text x=\"264.4\" y=\"76.0\" fill=\"#0d9488\" font-weight=\"bold\" font-style=\"italic\" font-size=\"14\">q</text><circle cx=\"66.0\" cy=\"199.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"274.0\" cy=\"147.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"66.0\" cy=\"108.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"274.0\" cy=\"82.0\" r=\"3.5\" fill=\"#222\"/></svg>",
      "opties": [
        "(30, 16)",
        "(28, 15)",
        "(15, 28)",
        "(28, 7)"
      ],
      "antwoord": 1
    },
    {
      "type": "mc",
      "vraag": "Gegeven zijn de formules y = ⅓x² + 2x − 6, y = ½x² − x − 3, y = 2x² − 4x + 8 en y = −¼x² + 3x + 8. Bij welke formule is de parabool het smalst?",
      "uitleg": "Vergelijk de getallen voor x²: ⅓, ½, 2, −¼. Het verst van 0 ligt 2, dus die parabool is het smalst.",
      "opties": [
        "y = 2x² − 4x + 8",
        "y = ⅓x² + 2x − 6",
        "y = −¼x² + 3x + 8",
        "y = ½x² − x − 3"
      ],
      "antwoord": 0
    },
    {
      "type": "invul",
      "vraag": "Bereken de x-coördinaat van de top van de parabool bij de formule y = 3x² − 6x + 10.",
      "antwoord": "1",
      "uitleg": "1 Uit x = 0 volgt y = 10. 2 3x² − 6x + 10 = 10 → 3x² − 6x = 0 → x(3x − 6) = 0 → x = 0 of x = 2. 3 De x-coördinaat van de top ligt midden tussen 0 en 2: x = 1. 4 y = 3·1² − 6 · 1 + 10 = 7. 5 De top is (1, 7)."
    },
    {
      "type": "mc",
      "vraag": "Wat zijn de snijpunten van de parabool bij y = 2(x − 3)(x − 7) met de x-as?",
      "uitleg": "Los 2(x − 3)(x − 7) = 0 op: (x − 3) = 0 of (x − 7) = 0, dus x = 3 of x = 7. Let op het teken: bij (x − 3) hoort x = 3.",
      "opties": [
        "(3, 0) en (−7, 0)",
        "(0, 3) en (0, 7)",
        "(3, 0) en (7, 0)",
        "(−3, 0) en (−7, 0)"
      ],
      "antwoord": 2
    },
    {
      "type": "mc",
      "vraag": "Het aantal inwoners van een dorp neemt elk jaar met 7% toe. Wat is de groeifactor per jaar?",
      "uitleg": "+7% → groeifactor 1 + 0,07 = 1,07.",
      "opties": [
        "0,93",
        "1,07",
        "0,07",
        "1,7"
      ],
      "antwoord": 1
    },
    {
      "type": "invul",
      "vraag": "De parabool bij y = −2x² − 4x + 4 heeft als top (−1, 6). Bij x = −2 hoort y = 4. Bij welke andere x-waarde hoort ook y = 4?",
      "antwoord": "0",
      "uitleg": "De parabool is symmetrisch in de lijn x = −1. x = −2 ligt 1 links van de symmetrieas, dus ook 1 rechts: x = 0."
    },
    {
      "type": "invul",
      "vraag": "In 2019 had dorp A 3280 inwoners; het aantal groeit exponentieel met groeifactor 1,06. In 2021 had dorp B 3900 inwoners; dat aantal groeit exponentieel met 9% per jaar. Hoeveel inwoners had dorp A in 2015? Rond af op een geheel getal.",
      "antwoord": "2598",
      "uitleg": "2015 ligt 4 jaar vóór 2019: terug in de tijd = delen. 3280 : 1,06^4 ≈ 2598.",
      "tolerantie": 1.5
    },
    {
      "type": "invul",
      "vraag": "Het wegdek van een brug gaat van punt O naar punt P. Met h = −0,01(a − 50)² + 35 bereken je de hoogte h in meters van de boog boven het wegdek, op a meter van O. Hoeveel meter hoog is de boog op 10 meter van O?",
      "antwoord": "19",
      "uitleg": "a = 10: h = −0,01 · (10 − 50)² + 35 = −0,01 · (−40)² + 35 = −0,01 · 1600 + 35 = −16 + 35 = 19. Let op: (−40)² is positief."
    },
    {
      "type": "invul",
      "vraag": "Substitueer M: q = 3r + 6 in P: W = 5q + 3 en vereenvoudig tot W = …r + …. Welk getal staat er vóór r?",
      "antwoord": "15",
      "uitleg": "Vervang q door (3r + 6), met haakjes: W = 5(3r + 6) + 3 = 15r + 30 + 3 = 15r + 33. Het getal vóór de haakjes keer álle termen, ook het losse getal."
    }
  ]
});
