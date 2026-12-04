/* Duru's Wiskunde (HAVO 3) — Herkansing H3 · Zwakke punten 1 — haakjes, top, groei
   Gegenereerd met tools/gen_wiskunde_herkansing_h3_zwakte.py */
DURU.registerExamen({
  "id": "ex-wiskunde-herkansing-h3-20",
  "hoofdstuk": 91,
  "paragraaf": "mix",
  "titel": "Herkansing H3 · Zwakke punten 1 — haakjes, top, groei",
  "vak": "Wiskunde · Herkansing H3",
  "icoon": "🎯",
  "duurMin": 35,
  "vragen": [
    {
      "type": "invul",
      "vraag": "Schrijf y = (x − 3)(x − 7) zonder haakjes: y = x² + …x + …. Welk getal staat er vóór x? (Tip: tel de twee getallen in de haakjes op.)",
      "antwoord": "-10",
      "uitleg": "Elke term uit het eerste haakje keer elke term uit het tweede: x · x = x², x · (−7) = −7x, −3 · x = −3x, −3 · (−7) = 21. Samen: y = x² − 10x + 21. Vóór x staat −3 + (−7) = −10."
    },
    {
      "type": "invul",
      "vraag": "Schrijf y = (x − 4)(x − 1) zonder haakjes: y = x² + …x + …. Welk getal staat er los? (Tip: vermenigvuldig de twee getallen in de haakjes.)",
      "antwoord": "4",
      "uitleg": "Elke term uit het eerste haakje keer elke term uit het tweede: x · x = x², x · (−1) = −1x, −4 · x = −4x, −4 · (−1) = 4. Samen: y = x² − 5x + 4. Los getal = −4 · (−1) = 4; min keer min is plus."
    },
    {
      "type": "invul",
      "vraag": "Schrijf y = 3x(x − 4) in de vorm y = ax² + bx + c. Hoe groot is b?",
      "antwoord": "-12",
      "uitleg": "(x − 4)x = x² − 4x; keer 3 geeft y = 3x² − 12x, dus b = −12."
    },
    {
      "type": "invul",
      "vraag": "Een parabool snijdt de x-as in x = 7 en x = 9. De top ligt precies in het midden tussen die twee punten. Bereken de x-coördinaat van de top. Een breuk of decimaal getal mag.",
      "antwoord": "8",
      "uitleg": "Midden = (eerste + tweede) : 2 = (7 + 9) : 2 = 16 : 2 = 8. Zo vind je ook de top van een tunnelboog of van y = a(x − p)(x − q): eerst de nulpunten, dan het midden."
    },
    {
      "type": "invul",
      "vraag": "Bereken de x-coördinaat van de top van de parabool bij y = 2(x − 7)(x − 2). Een breuk of decimaal getal mag.",
      "antwoord": "4,5",
      "uitleg": "2(x − 7)(x − 2) = 0 → x = 7 of x = 2: de snijpunten met de x-as zijn (7, 0) en (2, 0). De top ligt midden tussen x = 7 en x = 2: x = (7 + 2) / 2 = 4,5. y = 2 · (4,5 − 7)(4,5 − 2) = −12,5. Top (4,5, −12,5)."
    },
    {
      "type": "invul",
      "vraag": "De formule h = 1a − 0,25a² hoort bij de hoogte van een tunnelboog. Hierin is h de hoogte in meters en a de horizontale afstand in meters vanaf de linkermuur. Hoeveel meter is de tunnel breed op de grond?",
      "antwoord": "4",
      "uitleg": "1a − 0,25a² = 0 → a(1 − 0,25a) = 0 → a = 0 of a = 1 / 0,25 = 4. De tunnel is 4 m breed. Midden: a = 2, h = 1 · 2 − 0,25 · 2² = 1 m."
    },
    {
      "type": "invul",
      "vraag": "Substitueer M: x = 3u − 4 in P: y = 3x + 2 en vereenvoudig tot y = …u + …. Welk getal staat er vóór u?",
      "antwoord": "9",
      "uitleg": "Vervang x door (3u − 4), met haakjes: y = 3(3u − 4) + 2 = 9u − 12 + 2 = 9u − 10. Het getal vóór de haakjes keer álle termen, ook het losse getal."
    },
    {
      "type": "invul",
      "vraag": "Geef de y-coördinaat van het snijpunt van de parabool bij y = x² + 3x + 1 met de y-as.",
      "antwoord": "1",
      "uitleg": "Bij x = 0 blijft alleen c over: het snijpunt met de y-as is (0, 1)."
    },
    {
      "type": "invul",
      "vraag": "Bij een hangbrug hoort de formule h = 0,02a² − 0,4a + 16. Hierin is h de hoogte boven de grond in meters en a de afstand in meters vanaf punt P (a = 0). Hoeveel meter hangt de brug minimaal boven de grond?",
      "antwoord": "14",
      "uitleg": "P ligt op hoogte 16. Zelfde hoogte: 0,02a² − 0,4a = 0 → a = 0 of a = 0,4 / 0,02 = 20. Laagste punt in het midden: a = 10, h = 14 m."
    },
    {
      "type": "mc",
      "vraag": "Lijn p gaat door (0, −2) en lijn q door (0, 7). De lijnen snijden elkaar buiten de figuur. Stel bij beide lijnen een formule op en bereken de coördinaten van het snijpunt.",
      "uitleg": "Lijn p: y = 2x − 2. Lijn q: y = x + 7. Gelijkstellen: 2x − 2 = x + 7 geeft x = 9 en y = 16.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 304 268\" width=\"304\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"12\"><rect x=\"0\" y=\"0\" width=\"304\" height=\"268\" rx=\"12\" fill=\"#ffffff\"/><defs><clipPath id=\"w1c2\"><rect x=\"40.0\" y=\"30.0\" width=\"234.0\" height=\"208.0\"/></clipPath></defs><line x1=\"40.0\" y1=\"238.0\" x2=\"40.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"66.0\" y1=\"238.0\" x2=\"66.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"92.0\" y1=\"238.0\" x2=\"92.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"118.0\" y1=\"238.0\" x2=\"118.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"144.0\" y1=\"238.0\" x2=\"144.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"170.0\" y1=\"238.0\" x2=\"170.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"196.0\" y1=\"238.0\" x2=\"196.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"222.0\" y1=\"238.0\" x2=\"222.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"248.0\" y1=\"238.0\" x2=\"248.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"274.0\" y1=\"238.0\" x2=\"274.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"238.0\" x2=\"274.0\" y2=\"238.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"212.0\" x2=\"274.0\" y2=\"212.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"186.0\" x2=\"274.0\" y2=\"186.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"160.0\" x2=\"274.0\" y2=\"160.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"134.0\" x2=\"274.0\" y2=\"134.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"108.0\" x2=\"274.0\" y2=\"108.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"82.0\" x2=\"274.0\" y2=\"82.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"56.0\" x2=\"274.0\" y2=\"56.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"30.0\" x2=\"274.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"212.0\" x2=\"274.0\" y2=\"212.0\" stroke=\"#222\" stroke-width=\"1.6\"/><line x1=\"66.0\" y1=\"238.0\" x2=\"66.0\" y2=\"30.0\" stroke=\"#222\" stroke-width=\"1.6\"/><text x=\"40.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">−1</text><text x=\"92.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">1</text><text x=\"118.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">2</text><text x=\"144.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">3</text><text x=\"170.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">4</text><text x=\"196.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">5</text><text x=\"222.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">6</text><text x=\"248.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">7</text><text x=\"274.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">8</text><text x=\"61.0\" y=\"242.0\" fill=\"#333\" text-anchor=\"end\">−2</text><text x=\"61.0\" y=\"190.0\" fill=\"#333\" text-anchor=\"end\">2</text><text x=\"61.0\" y=\"164.0\" fill=\"#333\" text-anchor=\"end\">4</text><text x=\"61.0\" y=\"138.0\" fill=\"#333\" text-anchor=\"end\">6</text><text x=\"61.0\" y=\"112.0\" fill=\"#333\" text-anchor=\"end\">8</text><text x=\"61.0\" y=\"86.0\" fill=\"#333\" text-anchor=\"end\">10</text><text x=\"61.0\" y=\"60.0\" fill=\"#333\" text-anchor=\"end\">12</text><text x=\"61.0\" y=\"34.0\" fill=\"#333\" text-anchor=\"end\">14</text><text x=\"61.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"end\" font-style=\"italic\">O</text><text x=\"280.0\" y=\"216.0\" fill=\"#222\" font-style=\"italic\">x</text><text x=\"62.0\" y=\"20.0\" fill=\"#222\" font-style=\"italic\">y</text><line clip-path=\"url(#w1c2)\" x1=\"14.0\" y1=\"290.0\" x2=\"300.0\" y2=\"4.0\" stroke=\"#c2185b\" stroke-width=\"2.6\"/><text x=\"264.4\" y=\"37.6\" fill=\"#c2185b\" font-weight=\"bold\" font-style=\"italic\" font-size=\"14\">p</text><line clip-path=\"url(#w1c2)\" x1=\"14.0\" y1=\"147.0\" x2=\"300.0\" y2=\"4.0\" stroke=\"#0d9488\" stroke-width=\"2.6\"/><text x=\"238.4\" y=\"29.8\" fill=\"#0d9488\" font-weight=\"bold\" font-style=\"italic\" font-size=\"14\">q</text><circle cx=\"66.0\" cy=\"238.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"274.0\" cy=\"30.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"66.0\" cy=\"121.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"248.0\" cy=\"30.0\" r=\"3.5\" fill=\"#222\"/></svg>",
      "opties": [
        "(9, 16)",
        "(9, 9)",
        "(16, 9)",
        "(11, 20)"
      ],
      "antwoord": 0
    },
    {
      "type": "invul",
      "vraag": "Bereken de x-coördinaat van de top van de parabool bij de formule y = 2x² + 4x + 7.",
      "antwoord": "-1",
      "uitleg": "1 Uit x = 0 volgt y = 7. 2 2x² + 4x + 7 = 7 → 2x² + 4x = 0 → x(2x + 4) = 0 → x = 0 of x = −2. 3 De x-coördinaat van de top ligt midden tussen 0 en −2: x = −1. 4 y = 2·(−1)² + 4 · (−1) + 7 = 5. 5 De top is (−1, 5)."
    },
    {
      "type": "invul",
      "vraag": "De formule h = 6a − 0,6a² hoort bij de hoogte van een tunnelboog (h in meters, a in meters vanaf de linkermuur). Hoeveel meter hoog is de tunnel in het midden?",
      "antwoord": "15",
      "uitleg": "6a − 0,6a² = 0 → a(6 − 0,6a) = 0 → a = 0 of a = 6 / 0,6 = 10. De tunnel is 10 m breed. Midden: a = 5, h = 6 · 5 − 0,6 · 5² = 15 m."
    },
    {
      "type": "mc",
      "vraag": "Wat zijn de snijpunten van de parabool bij y = −(x + 3)(x + 6) met de x-as?",
      "uitleg": "Los −(x + 3)(x + 6) = 0 op: (x + 3) = 0 of (x + 6) = 0, dus x = −3 of x = −6. Let op het teken: bij (x + 3) hoort x = −3.",
      "opties": [
        "(0, −6) en (0, −3)",
        "(−6, 0) en (3, 0)",
        "(−6, 0) en (−3, 0)",
        "(6, 0) en (3, 0)"
      ],
      "antwoord": 2
    },
    {
      "type": "mc",
      "vraag": "Het aantal abonnees van een krant is nu 640 en neemt elk jaar met 40 toe. Welke formule hoort bij het aantal A na t jaar?",
      "uitleg": "Er gaat elk jaar hetzelfde aantal (40) bij: lineair, A = begin + 40t.",
      "opties": [
        "A = 40 + 640t",
        "A = 640 · 40ᵗ",
        "A = 640 + 40t",
        "A = 640 · 1,4ᵗ"
      ],
      "antwoord": 2
    },
    {
      "type": "invul",
      "vraag": "Het wegdek van een brug gaat van punt O naar punt P. Met h = −0,01(a − 50)² + 33 bereken je de hoogte h in meters van de boog boven het wegdek, op a meter van O. Hoeveel meter is de boog op zijn hoogste punt?",
      "antwoord": "33",
      "uitleg": "Het hoogste punt is de top: bij a = 50 is (a − 50)² = 0, dus h = 33 m."
    },
    {
      "type": "mc",
      "vraag": "Gegeven zijn de formules y = x² + 6x, y = ⅓x² − 3x − 3, y = −4x² − 7x − 2 en y = 3x² + 3x + 8. Bij welke formule is de parabool het smalst?",
      "uitleg": "Vergelijk de getallen voor x²: 1, ⅓, −4, 3. Het verst van 0 ligt −4, dus die parabool is het smalst.",
      "opties": [
        "y = x² + 6x",
        "y = −4x² − 7x − 2",
        "y = ⅓x² − 3x − 3",
        "y = 3x² + 3x + 8"
      ],
      "antwoord": 1
    },
    {
      "type": "mc",
      "vraag": "In de figuur zie je een parabool met top (3, 3). Welke formule hoort bij deze parabool?",
      "uitleg": "1 Uit x = 0 volgt y = 12. 2 x² − 6x + 12 = 12 → x² − 6x = 0 → x(x − 6) = 0 → x = 0 of x = 6. 3 De x-coördinaat van de top ligt midden tussen 0 en 6: x = 3. 4 y = 3² − 6 · 3 + 12 = 3. 5 De top is (3, 3). Bij de andere formules ligt de top ergens anders of is het een bergparabool.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 378 252\" width=\"378\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"12\"><rect x=\"0\" y=\"0\" width=\"378\" height=\"252\" rx=\"12\" fill=\"#ffffff\"/><defs><clipPath id=\"w1c1\"><rect x=\"40.0\" y=\"30.0\" width=\"288.0\" height=\"192.0\"/></clipPath></defs><line x1=\"40.0\" y1=\"222.0\" x2=\"40.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"64.0\" y1=\"222.0\" x2=\"64.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"88.0\" y1=\"222.0\" x2=\"88.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"112.0\" y1=\"222.0\" x2=\"112.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"136.0\" y1=\"222.0\" x2=\"136.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"160.0\" y1=\"222.0\" x2=\"160.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"184.0\" y1=\"222.0\" x2=\"184.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"208.0\" y1=\"222.0\" x2=\"208.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"232.0\" y1=\"222.0\" x2=\"232.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"256.0\" y1=\"222.0\" x2=\"256.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"280.0\" y1=\"222.0\" x2=\"280.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"304.0\" y1=\"222.0\" x2=\"304.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"328.0\" y1=\"222.0\" x2=\"328.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"222.0\" x2=\"328.0\" y2=\"222.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"198.0\" x2=\"328.0\" y2=\"198.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"174.0\" x2=\"328.0\" y2=\"174.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"150.0\" x2=\"328.0\" y2=\"150.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"126.0\" x2=\"328.0\" y2=\"126.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"102.0\" x2=\"328.0\" y2=\"102.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"78.0\" x2=\"328.0\" y2=\"78.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"54.0\" x2=\"328.0\" y2=\"54.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"30.0\" x2=\"328.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"126.0\" x2=\"328.0\" y2=\"126.0\" stroke=\"#222\" stroke-width=\"1.6\"/><line x1=\"184.0\" y1=\"222.0\" x2=\"184.0\" y2=\"30.0\" stroke=\"#222\" stroke-width=\"1.6\"/><text x=\"40.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−6</text><text x=\"64.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−5</text><text x=\"88.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−4</text><text x=\"112.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−3</text><text x=\"136.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−2</text><text x=\"160.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−1</text><text x=\"208.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">1</text><text x=\"232.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">2</text><text x=\"256.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">3</text><text x=\"280.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">4</text><text x=\"304.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">5</text><text x=\"328.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">6</text><text x=\"179.0\" y=\"226.0\" fill=\"#333\" text-anchor=\"end\">−8</text><text x=\"179.0\" y=\"202.0\" fill=\"#333\" text-anchor=\"end\">−6</text><text x=\"179.0\" y=\"178.0\" fill=\"#333\" text-anchor=\"end\">−4</text><text x=\"179.0\" y=\"154.0\" fill=\"#333\" text-anchor=\"end\">−2</text><text x=\"179.0\" y=\"106.0\" fill=\"#333\" text-anchor=\"end\">2</text><text x=\"179.0\" y=\"82.0\" fill=\"#333\" text-anchor=\"end\">4</text><text x=\"179.0\" y=\"58.0\" fill=\"#333\" text-anchor=\"end\">6</text><text x=\"179.0\" y=\"34.0\" fill=\"#333\" text-anchor=\"end\">8</text><text x=\"179.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"end\" font-style=\"italic\">O</text><text x=\"334.0\" y=\"130.0\" fill=\"#222\" font-style=\"italic\">x</text><text x=\"180.0\" y=\"20.0\" fill=\"#222\" font-style=\"italic\">y</text><polyline clip-path=\"url(#w1c1)\" points=\"40.0,-882.0 43.6,-849.9 47.2,-818.3 50.8,-787.2 54.4,-756.7 58.0,-726.8 61.6,-697.3 65.2,-668.4 68.8,-640.1 72.4,-612.3 76.0,-585.0 79.6,-558.3 83.2,-532.1 86.8,-506.4 90.4,-481.3 94.0,-456.8 97.6,-432.7 101.2,-409.2 104.8,-386.3 108.4,-363.9 112.0,-342.0 115.6,-320.7 119.2,-299.9 122.8,-279.6 126.4,-259.9 130.0,-240.8 133.6,-222.1 137.2,-204.0 140.8,-186.5 144.4,-169.5 148.0,-153.0 151.6,-137.1 155.2,-121.7 158.8,-106.8 162.4,-92.5 166.0,-78.8 169.6,-65.5 173.2,-52.8 176.8,-40.7 180.4,-29.1 184.0,-18.0 187.6,-7.5 191.2,2.5 194.8,12.0 198.4,20.9 202.0,29.2 205.6,37.1 209.2,44.4 212.8,51.1 216.4,57.3 220.0,63.0 223.6,68.1 227.2,72.7 230.8,76.8 234.4,80.3 238.0,83.2 241.6,85.7 245.2,87.6 248.8,88.9 252.4,89.7 256.0,90.0 259.6,89.7 263.2,88.9 266.8,87.6 270.4,85.7 274.0,83.2 277.6,80.3 281.2,76.8 284.8,72.7 288.4,68.1 292.0,63.0 295.6,57.3 299.2,51.1 302.8,44.4 306.4,37.1 310.0,29.2 313.6,20.9 317.2,12.0 320.8,2.5 324.4,-7.5 328.0,-18.0\" fill=\"none\" stroke=\"#c2185b\" stroke-width=\"2.6\"/><circle cx=\"256.0\" cy=\"90.0\" r=\"3.5\" fill=\"#222\"/><text x=\"262.0\" y=\"84.0\" fill=\"#222\" font-size=\"11\">(3, 3)</text></svg>",
      "opties": [
        "y = x² − 6x + 14",
        "y = −x² + 6x − 12",
        "y = x² + 6x + 12",
        "y = x² − 6x + 12"
      ],
      "antwoord": 3
    },
    {
      "type": "invul",
      "vraag": "Het aantal muggen verandert exponentieel met groeifactor 0,85 per uur. Om 08.00 uur zijn er 1200 muggen. Hoeveel muggen waren er om 07.00 uur? Rond af op een geheel getal.",
      "antwoord": "1412",
      "uitleg": "Terug in de tijd: delen door de groeifactor. 1200 : 0,85 ≈ 1411,8 → 1412 muggen.",
      "tolerantie": 1
    },
    {
      "type": "waaronwaar",
      "vraag": "In 2017 had dorp A 3060 inwoners; het aantal groeit exponentieel met groeifactor 1,03. In 2020 had dorp B 4220 inwoners; dat aantal groeit exponentieel met 7% per jaar. Bewering: in 2013 had dorp A meer inwoners dan dorp B.",
      "antwoord": true,
      "uitleg": "Waar. Terugrekenen (delen): A 4 jaar terug: 3060 : 1,03^4 ≈ 2719; B 7 jaar terug: 4220 : 1,07^7 ≈ 2628. Dorp A had er meer."
    },
    {
      "type": "invul",
      "vraag": "Geef de formule van de symmetrieas van de parabool bij y = −x² − 4x − 13. Vul in: x = …",
      "antwoord": "-2",
      "uitleg": "1 Uit x = 0 volgt y = −13. 2 −x² − 4x − 13 = −13 → −x² − 4x = 0 → x(−x − 4) = 0 → x = 0 of x = −4. 3 De x-coördinaat van de top ligt midden tussen 0 en −4: x = −2. 4 y = −(−2)² − 4 · (−2) − 13 = −9. 5 De top is (−2, −9). De symmetrieas is de lijn x = −2."
    }
  ]
});
