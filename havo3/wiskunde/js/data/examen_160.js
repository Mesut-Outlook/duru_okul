/* Duru's Wiskunde (HAVO 3) — Herkansing H3 · Zwakke punten 10 — haakjes, top, groei
   Gegenereerd met tools/gen_wiskunde_herkansing_h3_zwakte.py */
DURU.registerExamen({
  "id": "ex-wiskunde-herkansing-h3-29",
  "hoofdstuk": 91,
  "paragraaf": "mix",
  "titel": "Herkansing H3 · Zwakke punten 10 — haakjes, top, groei",
  "vak": "Wiskunde · Herkansing H3",
  "icoon": "🎯",
  "duurMin": 35,
  "vragen": [
    {
      "type": "invul",
      "vraag": "Schrijf y = (x + 5)(x + 1) zonder haakjes: y = x² + …x + …. Welk getal staat er vóór x? (Tip: tel de twee getallen in de haakjes op.)",
      "antwoord": "6",
      "uitleg": "Elke term uit het eerste haakje keer elke term uit het tweede: x · x = x², x · 1 = 1x, 5 · x = 5x, 5 · 1 = 5. Samen: y = x² + 6x + 5. Vóór x staat 5 + 1 = 6."
    },
    {
      "type": "invul",
      "vraag": "Schrijf y = (x + 4)(x − 1) zonder haakjes: y = x² + …x + …. Welk getal staat er los? (Tip: vermenigvuldig de twee getallen in de haakjes.)",
      "antwoord": "-4",
      "uitleg": "Elke term uit het eerste haakje keer elke term uit het tweede: x · x = x², x · (−1) = −1x, 4 · x = 4x, 4 · (−1) = −4. Samen: y = x² + 3x − 4. Los getal = 4 · (−1) = −4; plus keer min is min."
    },
    {
      "type": "invul",
      "vraag": "Schrijf y = −½(x + 7)(x − 1) in de vorm y = ax² + bx + c. Hoe groot is b?",
      "antwoord": "-3",
      "uitleg": "(x + 7)(x − 1) = x² + 6x − 7; keer −0,5 geeft y = −½x² − 3x + 3,5, dus b = −3."
    },
    {
      "type": "invul",
      "vraag": "Een parabool snijdt de x-as in x = −6 en x = 6. De top ligt precies in het midden tussen die twee punten. Bereken de x-coördinaat van de top. Een breuk of decimaal getal mag.",
      "antwoord": "0",
      "uitleg": "Midden = (eerste + tweede) : 2 = (−6 + 6) : 2 = 0 : 2 = 0. Zo vind je ook de top van een tunnelboog of van y = a(x − p)(x − q): eerst de nulpunten, dan het midden."
    },
    {
      "type": "invul",
      "vraag": "Bereken de x-coördinaat van de top van de parabool bij y = −(x − 1)(x − 3).",
      "antwoord": "2",
      "uitleg": "−(x − 1)(x − 3) = 0 → x = 1 of x = 3: de snijpunten met de x-as zijn (1, 0) en (3, 0). De top ligt midden tussen x = 1 en x = 3: x = (1 + 3) / 2 = 2. y = −(2 − 1)(2 − 3) = 1. Top (2, 1)."
    },
    {
      "type": "invul",
      "vraag": "Een tunnelboog hoort bij h = 3a − 0,6a² (h en a in meters, a vanaf de linkermuur). Stap 1: haal a buiten haakjes: h = a(3 − 0,6a). Stap 2: h = 0 als a = 0 of als 3 − 0,6a = 0. Bereken die tweede a: hoe breed is de tunnel in meters?",
      "antwoord": "5",
      "uitleg": "3 − 0,6a = 0 → 0,6a = 3 → a = 3 : 0,6 = 5. De tunnel loopt van a = 0 tot a = 5, dus 5 m breed. Het hoogste punt ligt in het midden, bij a = 2,5."
    },
    {
      "type": "invul",
      "vraag": "Het wegdek van een brug gaat van punt O naar punt P. Met h = −0,01(a − 60)² + 40 bereken je de hoogte h in meters van de boog boven het wegdek, op a meter van O. Hoeveel meter is de boog op zijn hoogste punt?",
      "antwoord": "40",
      "uitleg": "Het hoogste punt is de top: bij a = 60 is (a − 60)² = 0, dus h = 40 m."
    },
    {
      "type": "mc",
      "vraag": "Het aantal leden van een sportclub is nu 2500 en neemt elk jaar met 6% toe. Welke formule hoort bij het aantal A na t jaar?",
      "uitleg": "Elk jaar een vast percentage: exponentieel met groeifactor 1,06 (106%). A = begin · 1,06ᵗ.",
      "opties": [
        "A = 2500 + 6t",
        "A = 2500 · 0,94ᵗ",
        "A = 2500 · 1,06ᵗ",
        "A = 2500 · 0,06ᵗ"
      ],
      "antwoord": 2
    },
    {
      "type": "invul",
      "vraag": "Gegeven is de formule y = (x − 1)² − 12x². Schrijf de formule zonder haakjes. Welk getal staat dan voor x²?",
      "antwoord": "-11",
      "uitleg": "(x − 1)² = (x − 1)(x − 1) = x² − 2x + 1. Samen met −12x²: y = −11x² − 2x + 1. Het getal voor x² is −11, dus de grafiek is een bergparabool."
    },
    {
      "type": "mc",
      "vraag": "In de figuur zie je een parabool met top (−3, 3). Welke formule hoort bij deze parabool?",
      "uitleg": "1 Uit x = 0 volgt y = 12. 2 x² + 6x + 12 = 12 → x² + 6x = 0 → x(x + 6) = 0 → x = 0 of x = −6. 3 De x-coördinaat van de top ligt midden tussen 0 en −6: x = −3. 4 y = (−3)² + 6 · (−3) + 12 = 3. 5 De top is (−3, 3). Bij de andere formules ligt de top ergens anders of is het een bergparabool.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 378 252\" width=\"378\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"12\"><rect x=\"0\" y=\"0\" width=\"378\" height=\"252\" rx=\"12\" fill=\"#ffffff\"/><defs><clipPath id=\"w1c1232\"><rect x=\"40.0\" y=\"30.0\" width=\"288.0\" height=\"192.0\"/></clipPath></defs><line x1=\"40.0\" y1=\"222.0\" x2=\"40.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"64.0\" y1=\"222.0\" x2=\"64.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"88.0\" y1=\"222.0\" x2=\"88.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"112.0\" y1=\"222.0\" x2=\"112.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"136.0\" y1=\"222.0\" x2=\"136.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"160.0\" y1=\"222.0\" x2=\"160.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"184.0\" y1=\"222.0\" x2=\"184.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"208.0\" y1=\"222.0\" x2=\"208.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"232.0\" y1=\"222.0\" x2=\"232.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"256.0\" y1=\"222.0\" x2=\"256.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"280.0\" y1=\"222.0\" x2=\"280.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"304.0\" y1=\"222.0\" x2=\"304.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"328.0\" y1=\"222.0\" x2=\"328.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"222.0\" x2=\"328.0\" y2=\"222.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"198.0\" x2=\"328.0\" y2=\"198.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"174.0\" x2=\"328.0\" y2=\"174.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"150.0\" x2=\"328.0\" y2=\"150.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"126.0\" x2=\"328.0\" y2=\"126.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"102.0\" x2=\"328.0\" y2=\"102.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"78.0\" x2=\"328.0\" y2=\"78.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"54.0\" x2=\"328.0\" y2=\"54.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"30.0\" x2=\"328.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"126.0\" x2=\"328.0\" y2=\"126.0\" stroke=\"#222\" stroke-width=\"1.6\"/><line x1=\"184.0\" y1=\"222.0\" x2=\"184.0\" y2=\"30.0\" stroke=\"#222\" stroke-width=\"1.6\"/><text x=\"40.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−6</text><text x=\"64.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−5</text><text x=\"88.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−4</text><text x=\"112.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−3</text><text x=\"136.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−2</text><text x=\"160.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−1</text><text x=\"208.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">1</text><text x=\"232.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">2</text><text x=\"256.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">3</text><text x=\"280.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">4</text><text x=\"304.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">5</text><text x=\"328.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">6</text><text x=\"179.0\" y=\"226.0\" fill=\"#333\" text-anchor=\"end\">−8</text><text x=\"179.0\" y=\"202.0\" fill=\"#333\" text-anchor=\"end\">−6</text><text x=\"179.0\" y=\"178.0\" fill=\"#333\" text-anchor=\"end\">−4</text><text x=\"179.0\" y=\"154.0\" fill=\"#333\" text-anchor=\"end\">−2</text><text x=\"179.0\" y=\"106.0\" fill=\"#333\" text-anchor=\"end\">2</text><text x=\"179.0\" y=\"82.0\" fill=\"#333\" text-anchor=\"end\">4</text><text x=\"179.0\" y=\"58.0\" fill=\"#333\" text-anchor=\"end\">6</text><text x=\"179.0\" y=\"34.0\" fill=\"#333\" text-anchor=\"end\">8</text><text x=\"179.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"end\" font-style=\"italic\">O</text><text x=\"334.0\" y=\"130.0\" fill=\"#222\" font-style=\"italic\">x</text><text x=\"180.0\" y=\"20.0\" fill=\"#222\" font-style=\"italic\">y</text><polyline clip-path=\"url(#w1c1232)\" points=\"40.0,-18.0 43.6,-7.5 47.2,2.5 50.8,12.0 54.4,20.9 58.0,29.2 61.6,37.1 65.2,44.4 68.8,51.1 72.4,57.3 76.0,63.0 79.6,68.1 83.2,72.7 86.8,76.8 90.4,80.3 94.0,83.2 97.6,85.7 101.2,87.6 104.8,88.9 108.4,89.7 112.0,90.0 115.6,89.7 119.2,88.9 122.8,87.6 126.4,85.7 130.0,83.2 133.6,80.3 137.2,76.8 140.8,72.7 144.4,68.1 148.0,63.0 151.6,57.3 155.2,51.1 158.8,44.4 162.4,37.1 166.0,29.2 169.6,20.9 173.2,12.0 176.8,2.5 180.4,-7.5 184.0,-18.0 187.6,-29.1 191.2,-40.7 194.8,-52.8 198.4,-65.5 202.0,-78.8 205.6,-92.5 209.2,-106.8 212.8,-121.7 216.4,-137.1 220.0,-153.0 223.6,-169.5 227.2,-186.5 230.8,-204.0 234.4,-222.1 238.0,-240.8 241.6,-259.9 245.2,-279.6 248.8,-299.9 252.4,-320.7 256.0,-342.0 259.6,-363.9 263.2,-386.3 266.8,-409.2 270.4,-432.7 274.0,-456.8 277.6,-481.3 281.2,-506.4 284.8,-532.1 288.4,-558.3 292.0,-585.0 295.6,-612.3 299.2,-640.1 302.8,-668.4 306.4,-697.3 310.0,-726.8 313.6,-756.7 317.2,-787.2 320.8,-818.3 324.4,-849.9 328.0,-882.0\" fill=\"none\" stroke=\"#c2185b\" stroke-width=\"2.6\"/><circle cx=\"112.0\" cy=\"90.0\" r=\"3.5\" fill=\"#222\"/><text x=\"118.0\" y=\"84.0\" fill=\"#222\" font-size=\"11\">(−3, 3)</text></svg>",
      "opties": [
        "y = x² + 6x + 12",
        "y = x² − 6x + 12",
        "y = x² + 6x + 14",
        "y = −x² − 6x − 12"
      ],
      "antwoord": 0
    },
    {
      "type": "invul",
      "vraag": "Het wegdek van een brug gaat van punt O naar punt P. Met h = −0,01(a − 50)² + 45 bereken je de hoogte h in meters van de boog boven het wegdek, op a meter van O. Hoeveel meter hoog is de boog op 30 meter van O?",
      "antwoord": "41",
      "uitleg": "a = 30: h = −0,01 · (30 − 50)² + 45 = −0,01 · (−20)² + 45 = −0,01 · 400 + 45 = −4 + 45 = 41. Let op: (−20)² is positief."
    },
    {
      "type": "invul",
      "vraag": "Het aantal vliegjes in een kas verandert exponentieel met groeifactor 0,75 per uur. Om 06.00 uur zijn er 4800 vliegjes. Hoeveel waren er om 04.00 uur? Rond af op een geheel getal.",
      "antwoord": "8533",
      "uitleg": "Twee uur terug: twee keer delen door 0,75, dus 4800 : 0,75² ≈ 8533,3 → 8533.",
      "tolerantie": 1
    },
    {
      "type": "invul",
      "vraag": "Bereken de y-coördinaat van de top van de parabool bij y = 2(x − 8)(x + 1). Een breuk of decimaal getal mag.",
      "antwoord": "-40,5",
      "uitleg": "2(x − 8)(x + 1) = 0 → x = 8 of x = −1: de snijpunten met de x-as zijn (8, 0) en (−1, 0). De top ligt midden tussen x = 8 en x = −1: x = (8 + (−1)) / 2 = 3,5. y = 2 · (3,5 − 8)(3,5 − (−1)) = −40,5. Top (3,5, −40,5)."
    },
    {
      "type": "invul",
      "vraag": "Substitueer z = 8h + 16 in d = 5z + 23. Je krijgt d = …h + 103. Welk getal staat er vóór h?",
      "antwoord": "40",
      "uitleg": "d = 5(8h + 16) + 23. Vóór h: 5 · 8 = 40."
    },
    {
      "type": "mc",
      "vraag": "Wat voor grafiek hoort bij de formule y = x(3 + 2x) + 4x²?",
      "uitleg": "x(3 + 2x) = 2x² + 3x. Samen met 4x²: y = 6x² + 3x.",
      "opties": [
        "een dalparabool, want na haakjes wegwerken staat er 6x²",
        "een rechte lijn, want er staan haakjes in de formule",
        "een bergparabool, want de formule begint met een minteken",
        "een bergparabool, want na haakjes wegwerken staat er −6x²"
      ],
      "antwoord": 0
    },
    {
      "type": "invul",
      "vraag": "Substitueer M: q = 2r − 4 in P: W = 3q − 2 en vereenvoudig tot W = …r + …. Welk getal staat er los (zonder r)?",
      "antwoord": "-14",
      "uitleg": "Vervang q door (2r − 4), met haakjes: W = 3(2r − 4) − 2 = 6r − 12 − 2 = 6r − 14. Het getal vóór de haakjes keer álle termen, ook het losse getal."
    },
    {
      "type": "invul",
      "vraag": "Bereken de x-coördinaat van de top van de parabool bij de formule y = −x² − 4x + 3.",
      "antwoord": "-2",
      "uitleg": "1 Uit x = 0 volgt y = 3. 2 −x² − 4x + 3 = 3 → −x² − 4x = 0 → x(−x − 4) = 0 → x = 0 of x = −4. 3 De x-coördinaat van de top ligt midden tussen 0 en −4: x = −2. 4 y = −(−2)² − 4 · (−2) + 3 = 7. 5 De top is (−2, 7)."
    },
    {
      "type": "mc",
      "vraag": "Lijn p gaat door (0, −3) en lijn q door (0, 11). De lijnen snijden elkaar buiten de figuur. Stel bij beide lijnen een formule op en bereken de coördinaten van het snijpunt.",
      "uitleg": "Lijn p: y = 1,5x − 3. Lijn q: y = 0,5x + 11. Gelijkstellen: 1,5x − 3 = 0,5x + 11 geeft x = 14 en y = 18.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 304 268\" width=\"304\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"12\"><rect x=\"0\" y=\"0\" width=\"304\" height=\"268\" rx=\"12\" fill=\"#ffffff\"/><defs><clipPath id=\"w1c1233\"><rect x=\"40.0\" y=\"30.0\" width=\"234.0\" height=\"208.0\"/></clipPath></defs><line x1=\"40.0\" y1=\"238.0\" x2=\"40.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"66.0\" y1=\"238.0\" x2=\"66.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"92.0\" y1=\"238.0\" x2=\"92.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"118.0\" y1=\"238.0\" x2=\"118.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"144.0\" y1=\"238.0\" x2=\"144.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"170.0\" y1=\"238.0\" x2=\"170.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"196.0\" y1=\"238.0\" x2=\"196.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"222.0\" y1=\"238.0\" x2=\"222.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"248.0\" y1=\"238.0\" x2=\"248.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"274.0\" y1=\"238.0\" x2=\"274.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"238.0\" x2=\"274.0\" y2=\"238.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"212.0\" x2=\"274.0\" y2=\"212.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"186.0\" x2=\"274.0\" y2=\"186.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"160.0\" x2=\"274.0\" y2=\"160.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"134.0\" x2=\"274.0\" y2=\"134.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"108.0\" x2=\"274.0\" y2=\"108.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"82.0\" x2=\"274.0\" y2=\"82.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"56.0\" x2=\"274.0\" y2=\"56.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"30.0\" x2=\"274.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"212.0\" x2=\"274.0\" y2=\"212.0\" stroke=\"#222\" stroke-width=\"1.6\"/><line x1=\"66.0\" y1=\"238.0\" x2=\"66.0\" y2=\"30.0\" stroke=\"#222\" stroke-width=\"1.6\"/><text x=\"40.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">−1</text><text x=\"92.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">1</text><text x=\"118.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">2</text><text x=\"144.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">3</text><text x=\"170.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">4</text><text x=\"196.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">5</text><text x=\"222.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">6</text><text x=\"248.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">7</text><text x=\"274.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">8</text><text x=\"61.0\" y=\"242.0\" fill=\"#333\" text-anchor=\"end\">−2</text><text x=\"61.0\" y=\"190.0\" fill=\"#333\" text-anchor=\"end\">2</text><text x=\"61.0\" y=\"164.0\" fill=\"#333\" text-anchor=\"end\">4</text><text x=\"61.0\" y=\"138.0\" fill=\"#333\" text-anchor=\"end\">6</text><text x=\"61.0\" y=\"112.0\" fill=\"#333\" text-anchor=\"end\">8</text><text x=\"61.0\" y=\"86.0\" fill=\"#333\" text-anchor=\"end\">10</text><text x=\"61.0\" y=\"60.0\" fill=\"#333\" text-anchor=\"end\">12</text><text x=\"61.0\" y=\"34.0\" fill=\"#333\" text-anchor=\"end\">14</text><text x=\"61.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"end\" font-style=\"italic\">O</text><text x=\"280.0\" y=\"216.0\" fill=\"#222\" font-style=\"italic\">x</text><text x=\"62.0\" y=\"20.0\" fill=\"#222\" font-style=\"italic\">y</text><line clip-path=\"url(#w1c1233)\" x1=\"14.0\" y1=\"290.0\" x2=\"300.0\" y2=\"75.5\" stroke=\"#c2185b\" stroke-width=\"2.6\"/><text x=\"264.4\" y=\"98.7\" fill=\"#c2185b\" font-weight=\"bold\" font-style=\"italic\" font-size=\"14\">p</text><line clip-path=\"url(#w1c1233)\" x1=\"14.0\" y1=\"82.0\" x2=\"300.0\" y2=\"10.5\" stroke=\"#0d9488\" stroke-width=\"2.6\"/><text x=\"186.4\" y=\"32.4\" fill=\"#0d9488\" font-weight=\"bold\" font-style=\"italic\" font-size=\"14\">q</text><circle cx=\"66.0\" cy=\"251.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"274.0\" cy=\"95.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"66.0\" cy=\"69.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"222.0\" cy=\"30.0\" r=\"3.5\" fill=\"#222\"/></svg>",
      "opties": [
        "(16, 21)",
        "(14, 18)",
        "(14, 7)",
        "(18, 14)"
      ],
      "antwoord": 1
    },
    {
      "type": "invul",
      "vraag": "Bij een hangbrug hoort de formule h = 0,04a² − 0,8a + 27. Hierin is h de hoogte boven de grond in meters en a de afstand in meters vanaf punt P (a = 0). Hoeveel meter hangt de brug minimaal boven de grond?",
      "antwoord": "23",
      "uitleg": "P ligt op hoogte 27. Zelfde hoogte: 0,04a² − 0,8a = 0 → a = 0 of a = 0,8 / 0,04 = 20. Laagste punt in het midden: a = 10, h = 23 m."
    },
    {
      "type": "mc",
      "vraag": "Het aantal inwoners van een dorp neemt elk jaar met 9% toe. Wat is de groeifactor per jaar?",
      "uitleg": "+9% → groeifactor 1 + 0,09 = 1,09.",
      "opties": [
        "1,9",
        "1,09",
        "0,91",
        "0,09"
      ],
      "antwoord": 1
    }
  ]
});
