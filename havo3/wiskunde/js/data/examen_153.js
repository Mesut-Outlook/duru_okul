/* Duru's Wiskunde (HAVO 3) — Herkansing H3 · Zwakke punten 3 — haakjes, top, groei
   Gegenereerd met tools/gen_wiskunde_herkansing_h3_zwakte.py */
DURU.registerExamen({
  "id": "ex-wiskunde-herkansing-h3-22",
  "hoofdstuk": 91,
  "paragraaf": "mix",
  "titel": "Herkansing H3 · Zwakke punten 3 — haakjes, top, groei",
  "vak": "Wiskunde · Herkansing H3",
  "icoon": "🎯",
  "duurMin": 35,
  "vragen": [
    {
      "type": "invul",
      "vraag": "Schrijf y = (x + 4)(x + 8) zonder haakjes: y = x² + …x + …. Welk getal staat er vóór x? (Tip: tel de twee getallen in de haakjes op.)",
      "antwoord": "12",
      "uitleg": "Elke term uit het eerste haakje keer elke term uit het tweede: x · x = x², x · 8 = 8x, 4 · x = 4x, 4 · 8 = 32. Samen: y = x² + 12x + 32. Vóór x staat 4 + 8 = 12."
    },
    {
      "type": "invul",
      "vraag": "Schrijf y = (x + 8)(x − 4) zonder haakjes: y = x² + …x + …. Welk getal staat er los? (Tip: vermenigvuldig de twee getallen in de haakjes.)",
      "antwoord": "-32",
      "uitleg": "Elke term uit het eerste haakje keer elke term uit het tweede: x · x = x², x · (−4) = −4x, 8 · x = 8x, 8 · (−4) = −32. Samen: y = x² + 4x − 32. Los getal = 8 · (−4) = −32; plus keer min is min."
    },
    {
      "type": "invul",
      "vraag": "Schrijf y = −½(x − 5)(x − 9) in de vorm y = ax² + bx + c. Hoe groot is b?",
      "antwoord": "7",
      "uitleg": "(x − 5)(x − 9) = x² − 14x + 45; keer −0,5 geeft y = −½x² + 7x − 22,5, dus b = 7."
    },
    {
      "type": "invul",
      "vraag": "Een parabool snijdt de x-as in x = −7 en x = −3. De top ligt precies in het midden tussen die twee punten. Bereken de x-coördinaat van de top. Een breuk of decimaal getal mag.",
      "antwoord": "-5",
      "uitleg": "Midden = (eerste + tweede) : 2 = (−7 + −3) : 2 = −10 : 2 = −5. Zo vind je ook de top van een tunnelboog of van y = a(x − p)(x − q): eerst de nulpunten, dan het midden."
    },
    {
      "type": "invul",
      "vraag": "Bereken de x-coördinaat van de top van de parabool bij y = ½(x − 1)(x − 3).",
      "antwoord": "2",
      "uitleg": "½(x − 1)(x − 3) = 0 → x = 1 of x = 3: de snijpunten met de x-as zijn (1, 0) en (3, 0). De top ligt midden tussen x = 1 en x = 3: x = (1 + 3) / 2 = 2. y = ½ · (2 − 1)(2 − 3) = −0,5. Top (2, −0,5)."
    },
    {
      "type": "invul",
      "vraag": "De formule h = 2,5a − 0,25a² hoort bij de hoogte van een tunnelboog (h in meters, a in meters vanaf de linkermuur). Hoeveel meter hoog is de tunnel in het midden?",
      "antwoord": "6,25",
      "uitleg": "2,5a − 0,25a² = 0 → a(2,5 − 0,25a) = 0 → a = 0 of a = 2,5 / 0,25 = 10. De tunnel is 10 m breed. Midden: a = 5, h = 2,5 · 5 − 0,25 · 5² = 6,25 m."
    },
    {
      "type": "invul",
      "vraag": "Bij een hangbrug hoort de formule h = 0,02a² − 0,8a + 16. Hierin is h de hoogte boven de grond in meters en a de afstand in meters vanaf punt P (a = 0). Hoeveel meter hangt de brug minimaal boven de grond?",
      "antwoord": "8",
      "uitleg": "P ligt op hoogte 16. Zelfde hoogte: 0,02a² − 0,8a = 0 → a = 0 of a = 0,8 / 0,02 = 40. Laagste punt in het midden: a = 20, h = 8 m."
    },
    {
      "type": "invul",
      "vraag": "Het aantal verkochte cd's in een stad neemt al jaren met 8% per jaar af. In 2021 waren het er 736. Hoeveel waren het er in 2020? Rond af op een geheel getal.",
      "antwoord": "800",
      "uitleg": "Groeifactor 0,92. Een jaar terug: delen, 736 : 0,92 ≈ 800,0 → 800. (Niet 736 · 1,08!)",
      "tolerantie": 1
    },
    {
      "type": "invul",
      "vraag": "Bereken de x-coördinaat van de top van de parabool bij de formule y = −2x² + 20x − 48.",
      "antwoord": "5",
      "uitleg": "1 Uit x = 0 volgt y = −48. 2 −2x² + 20x − 48 = −48 → −2x² + 20x = 0 → x(−2x + 20) = 0 → x = 0 of x = 10. 3 De x-coördinaat van de top ligt midden tussen 0 en 10: x = 5. 4 y = −2·5² + 20 · 5 − 48 = 2. 5 De top is (5, 2)."
    },
    {
      "type": "mc",
      "vraag": "Wat voor grafiek hoort bij de formule y = x(9 − 3x) − 6x²?",
      "uitleg": "x(9 − 3x) = −3x² + 9x. Samen met −6x²: y = −9x² + 9x.",
      "opties": [
        "een dalparabool, want de formule begint met een plusteken",
        "een rechte lijn, want er staan haakjes in de formule",
        "een bergparabool, want na haakjes wegwerken staat er −9x²",
        "een dalparabool, want na haakjes wegwerken staat er 9x²"
      ],
      "antwoord": 2
    },
    {
      "type": "invul",
      "vraag": "Geef de y-coördinaat van het snijpunt van de parabool bij y = 4x² + 2x + 2 met de y-as.",
      "antwoord": "2",
      "uitleg": "Bij x = 0 blijft alleen c over: het snijpunt met de y-as is (0, 2)."
    },
    {
      "type": "mc",
      "vraag": "Wat zijn de snijpunten van de parabool bij y = −2(x + 6)(x + 4) met de x-as?",
      "uitleg": "Los −2(x + 6)(x + 4) = 0 op: (x + 6) = 0 of (x + 4) = 0, dus x = −6 of x = −4. Let op het teken: bij (x + 6) hoort x = −6.",
      "opties": [
        "(6, 0) en (4, 0)",
        "(−6, 0) en (4, 0)",
        "(0, −6) en (0, −4)",
        "(−6, 0) en (−4, 0)"
      ],
      "antwoord": 3
    },
    {
      "type": "invul",
      "vraag": "In 2015 had dorp A 3560 inwoners; het aantal groeit exponentieel met groeifactor 1,03. In 2016 had dorp B 4720 inwoners; dat aantal groeit exponentieel met 9% per jaar. Hoeveel inwoners heeft dorp B in 2022 meer dan dorp A? Rond af op een geheel getal.",
      "antwoord": "3538",
      "uitleg": "Tel de jaren per dorp vanaf zijn eigen beginjaar: A 7 jaar, B 6 jaar. Groeifactor B = 1 + 0,09 = 1,09. A: 3560 · 1,03^7 ≈ 4378,4; B: 4720 · 1,09^6 ≈ 7915,9. Verschil ≈ 3538.",
      "tolerantie": 3
    },
    {
      "type": "mc",
      "vraag": "In de figuur zie je een parabool met top (−3, −5). Welke formule hoort bij deze parabool?",
      "uitleg": "1 Uit x = 0 volgt y = 4. 2 x² + 6x + 4 = 4 → x² + 6x = 0 → x(x + 6) = 0 → x = 0 of x = −6. 3 De x-coördinaat van de top ligt midden tussen 0 en −6: x = −3. 4 y = (−3)² + 6 · (−3) + 4 = −5. 5 De top is (−3, −5). Bij de andere formules ligt de top ergens anders of is het een bergparabool.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 378 252\" width=\"378\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"12\"><rect x=\"0\" y=\"0\" width=\"378\" height=\"252\" rx=\"12\" fill=\"#ffffff\"/><defs><clipPath id=\"w1c406\"><rect x=\"40.0\" y=\"30.0\" width=\"288.0\" height=\"192.0\"/></clipPath></defs><line x1=\"40.0\" y1=\"222.0\" x2=\"40.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"64.0\" y1=\"222.0\" x2=\"64.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"88.0\" y1=\"222.0\" x2=\"88.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"112.0\" y1=\"222.0\" x2=\"112.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"136.0\" y1=\"222.0\" x2=\"136.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"160.0\" y1=\"222.0\" x2=\"160.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"184.0\" y1=\"222.0\" x2=\"184.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"208.0\" y1=\"222.0\" x2=\"208.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"232.0\" y1=\"222.0\" x2=\"232.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"256.0\" y1=\"222.0\" x2=\"256.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"280.0\" y1=\"222.0\" x2=\"280.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"304.0\" y1=\"222.0\" x2=\"304.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"328.0\" y1=\"222.0\" x2=\"328.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"222.0\" x2=\"328.0\" y2=\"222.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"198.0\" x2=\"328.0\" y2=\"198.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"174.0\" x2=\"328.0\" y2=\"174.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"150.0\" x2=\"328.0\" y2=\"150.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"126.0\" x2=\"328.0\" y2=\"126.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"102.0\" x2=\"328.0\" y2=\"102.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"78.0\" x2=\"328.0\" y2=\"78.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"54.0\" x2=\"328.0\" y2=\"54.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"30.0\" x2=\"328.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"126.0\" x2=\"328.0\" y2=\"126.0\" stroke=\"#222\" stroke-width=\"1.6\"/><line x1=\"184.0\" y1=\"222.0\" x2=\"184.0\" y2=\"30.0\" stroke=\"#222\" stroke-width=\"1.6\"/><text x=\"40.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−6</text><text x=\"64.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−5</text><text x=\"88.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−4</text><text x=\"112.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−3</text><text x=\"136.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−2</text><text x=\"160.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−1</text><text x=\"208.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">1</text><text x=\"232.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">2</text><text x=\"256.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">3</text><text x=\"280.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">4</text><text x=\"304.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">5</text><text x=\"328.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">6</text><text x=\"179.0\" y=\"226.0\" fill=\"#333\" text-anchor=\"end\">−8</text><text x=\"179.0\" y=\"202.0\" fill=\"#333\" text-anchor=\"end\">−6</text><text x=\"179.0\" y=\"178.0\" fill=\"#333\" text-anchor=\"end\">−4</text><text x=\"179.0\" y=\"154.0\" fill=\"#333\" text-anchor=\"end\">−2</text><text x=\"179.0\" y=\"106.0\" fill=\"#333\" text-anchor=\"end\">2</text><text x=\"179.0\" y=\"82.0\" fill=\"#333\" text-anchor=\"end\">4</text><text x=\"179.0\" y=\"58.0\" fill=\"#333\" text-anchor=\"end\">6</text><text x=\"179.0\" y=\"34.0\" fill=\"#333\" text-anchor=\"end\">8</text><text x=\"179.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"end\" font-style=\"italic\">O</text><text x=\"334.0\" y=\"130.0\" fill=\"#222\" font-style=\"italic\">x</text><text x=\"180.0\" y=\"20.0\" fill=\"#222\" font-style=\"italic\">y</text><polyline clip-path=\"url(#w1c406)\" points=\"40.0,78.0 43.6,88.5 47.2,98.5 50.8,108.0 54.4,116.9 58.0,125.2 61.6,133.1 65.2,140.4 68.8,147.1 72.4,153.3 76.0,159.0 79.6,164.1 83.2,168.7 86.8,172.8 90.4,176.3 94.0,179.2 97.6,181.7 101.2,183.6 104.8,184.9 108.4,185.7 112.0,186.0 115.6,185.7 119.2,184.9 122.8,183.6 126.4,181.7 130.0,179.2 133.6,176.3 137.2,172.8 140.8,168.7 144.4,164.1 148.0,159.0 151.6,153.3 155.2,147.1 158.8,140.4 162.4,133.1 166.0,125.2 169.6,116.9 173.2,108.0 176.8,98.5 180.4,88.5 184.0,78.0 187.6,66.9 191.2,55.3 194.8,43.2 198.4,30.5 202.0,17.2 205.6,3.5 209.2,-10.8 212.8,-25.7 216.4,-41.1 220.0,-57.0 223.6,-73.5 227.2,-90.5 230.8,-108.0 234.4,-126.1 238.0,-144.8 241.6,-163.9 245.2,-183.6 248.8,-203.9 252.4,-224.7 256.0,-246.0 259.6,-267.9 263.2,-290.3 266.8,-313.2 270.4,-336.7 274.0,-360.8 277.6,-385.3 281.2,-410.4 284.8,-436.1 288.4,-462.3 292.0,-489.0 295.6,-516.3 299.2,-544.1 302.8,-572.4 306.4,-601.3 310.0,-630.8 313.6,-660.7 317.2,-691.2 320.8,-722.3 324.4,-753.9 328.0,-786.0\" fill=\"none\" stroke=\"#c2185b\" stroke-width=\"2.6\"/><circle cx=\"112.0\" cy=\"186.0\" r=\"3.5\" fill=\"#222\"/><text x=\"118.0\" y=\"180.0\" fill=\"#222\" font-size=\"11\">(−3, −5)</text></svg>",
      "opties": [
        "y = −x² − 6x − 4",
        "y = x² + 6x + 4",
        "y = x² − 6x + 4",
        "y = x² + 6x + 6"
      ],
      "antwoord": 1
    },
    {
      "type": "mc",
      "vraag": "Lijn p gaat door (0, 3) en lijn q door (0, 9). De lijnen snijden elkaar buiten de figuur. Stel bij beide lijnen een formule op en bereken de coördinaten van het snijpunt.",
      "uitleg": "Lijn p: y = 1,5x + 3. Lijn q: y = x + 9. Gelijkstellen: 1,5x + 3 = x + 9 geeft x = 12 en y = 21.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 304 268\" width=\"304\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"12\"><rect x=\"0\" y=\"0\" width=\"304\" height=\"268\" rx=\"12\" fill=\"#ffffff\"/><defs><clipPath id=\"w1c407\"><rect x=\"40.0\" y=\"30.0\" width=\"234.0\" height=\"208.0\"/></clipPath></defs><line x1=\"40.0\" y1=\"238.0\" x2=\"40.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"66.0\" y1=\"238.0\" x2=\"66.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"92.0\" y1=\"238.0\" x2=\"92.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"118.0\" y1=\"238.0\" x2=\"118.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"144.0\" y1=\"238.0\" x2=\"144.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"170.0\" y1=\"238.0\" x2=\"170.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"196.0\" y1=\"238.0\" x2=\"196.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"222.0\" y1=\"238.0\" x2=\"222.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"248.0\" y1=\"238.0\" x2=\"248.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"274.0\" y1=\"238.0\" x2=\"274.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"238.0\" x2=\"274.0\" y2=\"238.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"212.0\" x2=\"274.0\" y2=\"212.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"186.0\" x2=\"274.0\" y2=\"186.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"160.0\" x2=\"274.0\" y2=\"160.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"134.0\" x2=\"274.0\" y2=\"134.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"108.0\" x2=\"274.0\" y2=\"108.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"82.0\" x2=\"274.0\" y2=\"82.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"56.0\" x2=\"274.0\" y2=\"56.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"30.0\" x2=\"274.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"212.0\" x2=\"274.0\" y2=\"212.0\" stroke=\"#222\" stroke-width=\"1.6\"/><line x1=\"66.0\" y1=\"238.0\" x2=\"66.0\" y2=\"30.0\" stroke=\"#222\" stroke-width=\"1.6\"/><text x=\"40.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">−1</text><text x=\"92.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">1</text><text x=\"118.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">2</text><text x=\"144.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">3</text><text x=\"170.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">4</text><text x=\"196.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">5</text><text x=\"222.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">6</text><text x=\"248.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">7</text><text x=\"274.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">8</text><text x=\"61.0\" y=\"242.0\" fill=\"#333\" text-anchor=\"end\">−2</text><text x=\"61.0\" y=\"190.0\" fill=\"#333\" text-anchor=\"end\">2</text><text x=\"61.0\" y=\"164.0\" fill=\"#333\" text-anchor=\"end\">4</text><text x=\"61.0\" y=\"138.0\" fill=\"#333\" text-anchor=\"end\">6</text><text x=\"61.0\" y=\"112.0\" fill=\"#333\" text-anchor=\"end\">8</text><text x=\"61.0\" y=\"86.0\" fill=\"#333\" text-anchor=\"end\">10</text><text x=\"61.0\" y=\"60.0\" fill=\"#333\" text-anchor=\"end\">12</text><text x=\"61.0\" y=\"34.0\" fill=\"#333\" text-anchor=\"end\">14</text><text x=\"61.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"end\" font-style=\"italic\">O</text><text x=\"280.0\" y=\"216.0\" fill=\"#222\" font-style=\"italic\">x</text><text x=\"62.0\" y=\"20.0\" fill=\"#222\" font-style=\"italic\">y</text><line clip-path=\"url(#w1c407)\" x1=\"14.0\" y1=\"212.0\" x2=\"300.0\" y2=\"-2.5\" stroke=\"#c2185b\" stroke-width=\"2.6\"/><text x=\"251.4\" y=\"30.4\" fill=\"#c2185b\" font-weight=\"bold\" font-style=\"italic\" font-size=\"14\">p</text><line clip-path=\"url(#w1c407)\" x1=\"14.0\" y1=\"121.0\" x2=\"300.0\" y2=\"-22.0\" stroke=\"#0d9488\" stroke-width=\"2.6\"/><text x=\"186.4\" y=\"29.8\" fill=\"#0d9488\" font-weight=\"bold\" font-style=\"italic\" font-size=\"14\">q</text><circle cx=\"66.0\" cy=\"173.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"222.0\" cy=\"56.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"66.0\" cy=\"95.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"196.0\" cy=\"30.0\" r=\"3.5\" fill=\"#222\"/></svg>",
      "opties": [
        "(12, 21)",
        "(21, 12)",
        "(14, 24)",
        "(12, 12)"
      ],
      "antwoord": 0
    },
    {
      "type": "invul",
      "vraag": "Substitueer M: n = −2p + 6 in P: K = 4n − 2 en vereenvoudig tot K = …p + …. Welk getal staat er vóór p?",
      "antwoord": "-8",
      "uitleg": "Vervang n door (−2p + 6), met haakjes: K = 4(−2p + 6) − 2 = −8p + 24 − 2 = −8p + 22. Het getal vóór de haakjes keer álle termen, ook het losse getal."
    },
    {
      "type": "invul",
      "vraag": "Het wegdek van een brug gaat van punt O naar punt P. Met h = −0,002(a − 60)² + 38 bereken je de hoogte h in meters van de boog boven het wegdek, op a meter van O. Hoeveel meter is de boog op zijn hoogste punt?",
      "antwoord": "38",
      "uitleg": "Het hoogste punt is de top: bij a = 60 is (a − 60)² = 0, dus h = 38 m."
    },
    {
      "type": "mc",
      "vraag": "Het aantal inwoners van een dorp is nu 640 en neemt elk jaar met 15% af. Welke formule hoort bij het aantal A na t jaar?",
      "uitleg": "Elk jaar een vast percentage: exponentieel met groeifactor 0,85 (85%). A = begin · 0,85ᵗ.",
      "opties": [
        "A = 640 − 15t",
        "A = 640 · 1,15ᵗ",
        "A = 640 · 0,85ᵗ",
        "A = 640 · 0,15ᵗ"
      ],
      "antwoord": 2
    },
    {
      "type": "invul",
      "vraag": "De parabool bij y = −2x² + 8x − 4 heeft als top (2, 4). Bij x = 1 hoort y = 2. Bij welke andere x-waarde hoort ook y = 2?",
      "antwoord": "3",
      "uitleg": "De parabool is symmetrisch in de lijn x = 2. x = 1 ligt 1 links van de symmetrieas, dus ook 1 rechts: x = 3."
    },
    {
      "type": "invul",
      "vraag": "Het wegdek van een brug gaat van punt O naar punt P. Met h = −0,004(a − 40)² + 44 bereken je de hoogte h in meters van de boog boven het wegdek, op a meter van O. De boog is boven P even hoog als boven O. Bereken OP in meters.",
      "antwoord": "80",
      "uitleg": "De top ligt bij a = 40 (dan is het kwadraat 0). O ligt 40 m links van de top, P even hoog dus 40 m rechts: OP = 2 · 40 = 80 m."
    }
  ]
});
