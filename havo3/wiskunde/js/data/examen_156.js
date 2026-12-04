/* Duru's Wiskunde (HAVO 3) — Herkansing H3 · Zwakke punten 6 — haakjes, top, groei
   Gegenereerd met tools/gen_wiskunde_herkansing_h3_zwakte.py */
DURU.registerExamen({
  "id": "ex-wiskunde-herkansing-h3-25",
  "hoofdstuk": 91,
  "paragraaf": "mix",
  "titel": "Herkansing H3 · Zwakke punten 6 — haakjes, top, groei",
  "vak": "Wiskunde · Herkansing H3",
  "icoon": "🎯",
  "duurMin": 35,
  "vragen": [
    {
      "type": "invul",
      "vraag": "Schrijf y = (x + 4)(x + 6) zonder haakjes: y = x² + …x + …. Welk getal staat er vóór x? (Tip: tel de twee getallen in de haakjes op.)",
      "antwoord": "10",
      "uitleg": "Elke term uit het eerste haakje keer elke term uit het tweede: x · x = x², x · 6 = 6x, 4 · x = 4x, 4 · 6 = 24. Samen: y = x² + 10x + 24. Vóór x staat 4 + 6 = 10."
    },
    {
      "type": "invul",
      "vraag": "Schrijf y = (x + 1)(x − 4) zonder haakjes: y = x² + …x + …. Welk getal staat er los? (Tip: vermenigvuldig de twee getallen in de haakjes.)",
      "antwoord": "-4",
      "uitleg": "Elke term uit het eerste haakje keer elke term uit het tweede: x · x = x², x · (−4) = −4x, 1 · x = 1x, 1 · (−4) = −4. Samen: y = x² − 3x − 4. Los getal = 1 · (−4) = −4; plus keer min is min."
    },
    {
      "type": "invul",
      "vraag": "Schrijf y = −3(x + 9)(x + 2) in de vorm y = ax² + bx + c. Hoe groot is b?",
      "antwoord": "-33",
      "uitleg": "(x + 9)(x + 2) = x² + 11x + 18; keer −3 geeft y = −3x² − 33x − 54, dus b = −33."
    },
    {
      "type": "invul",
      "vraag": "Een parabool snijdt de x-as in x = −2 en x = 1. De top ligt precies in het midden tussen die twee punten. Bereken de x-coördinaat van de top. Een breuk of decimaal getal mag.",
      "antwoord": "-0,5",
      "uitleg": "Midden = (eerste + tweede) : 2 = (−2 + 1) : 2 = −1 : 2 = −0,5. Zo vind je ook de top van een tunnelboog of van y = a(x − p)(x − q): eerst de nulpunten, dan het midden."
    },
    {
      "type": "invul",
      "vraag": "Bereken de x-coördinaat van de top van de parabool bij y = −x(x − 3). Een breuk of decimaal getal mag.",
      "antwoord": "1,5",
      "uitleg": "−x(x − 3) = 0 → x = 0 of x = 3: de snijpunten met de x-as zijn (0, 0) en (3, 0). De top ligt midden tussen x = 0 en x = 3: x = (0 + 3) / 2 = 1,5. y = −(1,5 − 0)(1,5 − 3) = 2,25. Top (1,5, 2,25)."
    },
    {
      "type": "invul",
      "vraag": "De formule h = 2a − 0,5a² hoort bij de hoogte van een tunnelboog (h in meters, a in meters vanaf de linkermuur). Hoeveel meter hoog is de tunnel in het midden?",
      "antwoord": "2",
      "uitleg": "2a − 0,5a² = 0 → a(2 − 0,5a) = 0 → a = 0 of a = 2 / 0,5 = 4. De tunnel is 4 m breed. Midden: a = 2, h = 2 · 2 − 0,5 · 2² = 2 m."
    },
    {
      "type": "mc",
      "vraag": "Wat zijn de snijpunten van de parabool bij y = (x − 2)(x − 8) met de x-as?",
      "uitleg": "Los (x − 2)(x − 8) = 0 op: (x − 2) = 0 of (x − 8) = 0, dus x = 2 of x = 8. Let op het teken: bij (x − 2) hoort x = 2.",
      "opties": [
        "(2, 0) en (8, 0)",
        "(0, 2) en (0, 8)",
        "(2, 0) en (−8, 0)",
        "(−2, 0) en (−8, 0)"
      ],
      "antwoord": 0
    },
    {
      "type": "mc",
      "vraag": "Het aantal bezoekers van een museum is nu 5000 en neemt elk jaar met 12% toe. Welke formule hoort bij het aantal A na t jaar?",
      "uitleg": "Elk jaar een vast percentage: exponentieel met groeifactor 1,12 (112%). A = begin · 1,12ᵗ.",
      "opties": [
        "A = 5000 · 0,12ᵗ",
        "A = 5000 · 0,88ᵗ",
        "A = 5000 · 1,12ᵗ",
        "A = 5000 + 12t"
      ],
      "antwoord": 2
    },
    {
      "type": "invul",
      "vraag": "Substitueer M: n = 4p + 3 in P: K = 4n + 5 en vereenvoudig tot K = …p + …. Welk getal staat er los (zonder p)?",
      "antwoord": "17",
      "uitleg": "Vervang n door (4p + 3), met haakjes: K = 4(4p + 3) + 5 = 16p + 12 + 5 = 16p + 17. Het getal vóór de haakjes keer álle termen, ook het losse getal."
    },
    {
      "type": "waaronwaar",
      "vraag": "In 2019 had dorp A 1680 inwoners; het aantal groeit exponentieel met groeifactor 1,05. In 2022 had dorp B 1980 inwoners; dat aantal groeit exponentieel met 10% per jaar. Bewering: in 2015 had dorp A meer inwoners dan dorp B.",
      "antwoord": true,
      "uitleg": "Waar. Terugrekenen (delen): A 4 jaar terug: 1680 : 1,05^4 ≈ 1382; B 7 jaar terug: 1980 : 1,1^7 ≈ 1016. Dorp A had er meer."
    },
    {
      "type": "invul",
      "vraag": "Het wegdek van een brug gaat van punt O naar punt P. Met h = −0,002(a − 40)² + 39 bereken je de hoogte h in meters van de boog boven het wegdek, op a meter van O. De boog is boven P even hoog als boven O. Bereken OP in meters.",
      "antwoord": "80",
      "uitleg": "De top ligt bij a = 40 (dan is het kwadraat 0). O ligt 40 m links van de top, P even hoog dus 40 m rechts: OP = 2 · 40 = 80 m."
    },
    {
      "type": "mc",
      "vraag": "Lijn p gaat door (0, −1) en lijn q door (0, 6). De lijnen snijden elkaar buiten de figuur. Stel bij beide lijnen een formule op en bereken de coördinaten van het snijpunt.",
      "uitleg": "Lijn p: y = 0,5x − 1. Lijn q: y = 6. Gelijkstellen: 0,5x − 1 = 6 geeft x = 14 en y = 6.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 304 268\" width=\"304\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"12\"><rect x=\"0\" y=\"0\" width=\"304\" height=\"268\" rx=\"12\" fill=\"#ffffff\"/><defs><clipPath id=\"w1c414\"><rect x=\"40.0\" y=\"30.0\" width=\"234.0\" height=\"208.0\"/></clipPath></defs><line x1=\"40.0\" y1=\"238.0\" x2=\"40.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"66.0\" y1=\"238.0\" x2=\"66.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"92.0\" y1=\"238.0\" x2=\"92.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"118.0\" y1=\"238.0\" x2=\"118.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"144.0\" y1=\"238.0\" x2=\"144.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"170.0\" y1=\"238.0\" x2=\"170.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"196.0\" y1=\"238.0\" x2=\"196.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"222.0\" y1=\"238.0\" x2=\"222.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"248.0\" y1=\"238.0\" x2=\"248.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"274.0\" y1=\"238.0\" x2=\"274.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"238.0\" x2=\"274.0\" y2=\"238.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"212.0\" x2=\"274.0\" y2=\"212.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"186.0\" x2=\"274.0\" y2=\"186.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"160.0\" x2=\"274.0\" y2=\"160.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"134.0\" x2=\"274.0\" y2=\"134.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"108.0\" x2=\"274.0\" y2=\"108.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"82.0\" x2=\"274.0\" y2=\"82.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"56.0\" x2=\"274.0\" y2=\"56.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"30.0\" x2=\"274.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"212.0\" x2=\"274.0\" y2=\"212.0\" stroke=\"#222\" stroke-width=\"1.6\"/><line x1=\"66.0\" y1=\"238.0\" x2=\"66.0\" y2=\"30.0\" stroke=\"#222\" stroke-width=\"1.6\"/><text x=\"40.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">−1</text><text x=\"92.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">1</text><text x=\"118.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">2</text><text x=\"144.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">3</text><text x=\"170.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">4</text><text x=\"196.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">5</text><text x=\"222.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">6</text><text x=\"248.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">7</text><text x=\"274.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">8</text><text x=\"61.0\" y=\"242.0\" fill=\"#333\" text-anchor=\"end\">−2</text><text x=\"61.0\" y=\"190.0\" fill=\"#333\" text-anchor=\"end\">2</text><text x=\"61.0\" y=\"164.0\" fill=\"#333\" text-anchor=\"end\">4</text><text x=\"61.0\" y=\"138.0\" fill=\"#333\" text-anchor=\"end\">6</text><text x=\"61.0\" y=\"112.0\" fill=\"#333\" text-anchor=\"end\">8</text><text x=\"61.0\" y=\"86.0\" fill=\"#333\" text-anchor=\"end\">10</text><text x=\"61.0\" y=\"60.0\" fill=\"#333\" text-anchor=\"end\">12</text><text x=\"61.0\" y=\"34.0\" fill=\"#333\" text-anchor=\"end\">14</text><text x=\"61.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"end\" font-style=\"italic\">O</text><text x=\"280.0\" y=\"216.0\" fill=\"#222\" font-style=\"italic\">x</text><text x=\"62.0\" y=\"20.0\" fill=\"#222\" font-style=\"italic\">y</text><line clip-path=\"url(#w1c414)\" x1=\"14.0\" y1=\"238.0\" x2=\"300.0\" y2=\"166.5\" stroke=\"#c2185b\" stroke-width=\"2.6\"/><text x=\"264.4\" y=\"168.9\" fill=\"#c2185b\" font-weight=\"bold\" font-style=\"italic\" font-size=\"14\">p</text><line clip-path=\"url(#w1c414)\" x1=\"14.0\" y1=\"134.0\" x2=\"300.0\" y2=\"134.0\" stroke=\"#0d9488\" stroke-width=\"2.6\"/><text x=\"264.4\" y=\"126.0\" fill=\"#0d9488\" font-weight=\"bold\" font-style=\"italic\" font-size=\"14\">q</text><circle cx=\"66.0\" cy=\"225.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"274.0\" cy=\"173.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"66.0\" cy=\"134.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"274.0\" cy=\"134.0\" r=\"3.5\" fill=\"#222\"/></svg>",
      "opties": [
        "(14, 0)",
        "(14, 6)",
        "(16, 7)",
        "(6, 14)"
      ],
      "antwoord": 1
    },
    {
      "type": "invul",
      "vraag": "Bereken de x-coördinaat van de top van de parabool bij de formule y = x² + 8x + 16.",
      "antwoord": "-4",
      "uitleg": "1 Uit x = 0 volgt y = 16. 2 x² + 8x + 16 = 16 → x² + 8x = 0 → x(x + 8) = 0 → x = 0 of x = −8. 3 De x-coördinaat van de top ligt midden tussen 0 en −8: x = −4. 4 y = (−4)² + 8 · (−4) + 16 = 0. 5 De top is (−4, 0)."
    },
    {
      "type": "mc",
      "vraag": "In de figuur zie je een parabool met top (−3, −1). Welke formule hoort bij deze parabool?",
      "uitleg": "1 Uit x = 0 volgt y = −10. 2 −x² − 6x − 10 = −10 → −x² − 6x = 0 → x(−x − 6) = 0 → x = 0 of x = −6. 3 De x-coördinaat van de top ligt midden tussen 0 en −6: x = −3. 4 y = −(−3)² − 6 · (−3) − 10 = −1. 5 De top is (−3, −1). Bij de andere formules ligt de top ergens anders of is het een dalparabool.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 378 252\" width=\"378\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"12\"><rect x=\"0\" y=\"0\" width=\"378\" height=\"252\" rx=\"12\" fill=\"#ffffff\"/><defs><clipPath id=\"w1c415\"><rect x=\"40.0\" y=\"30.0\" width=\"288.0\" height=\"192.0\"/></clipPath></defs><line x1=\"40.0\" y1=\"222.0\" x2=\"40.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"64.0\" y1=\"222.0\" x2=\"64.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"88.0\" y1=\"222.0\" x2=\"88.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"112.0\" y1=\"222.0\" x2=\"112.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"136.0\" y1=\"222.0\" x2=\"136.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"160.0\" y1=\"222.0\" x2=\"160.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"184.0\" y1=\"222.0\" x2=\"184.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"208.0\" y1=\"222.0\" x2=\"208.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"232.0\" y1=\"222.0\" x2=\"232.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"256.0\" y1=\"222.0\" x2=\"256.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"280.0\" y1=\"222.0\" x2=\"280.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"304.0\" y1=\"222.0\" x2=\"304.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"328.0\" y1=\"222.0\" x2=\"328.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"222.0\" x2=\"328.0\" y2=\"222.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"198.0\" x2=\"328.0\" y2=\"198.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"174.0\" x2=\"328.0\" y2=\"174.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"150.0\" x2=\"328.0\" y2=\"150.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"126.0\" x2=\"328.0\" y2=\"126.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"102.0\" x2=\"328.0\" y2=\"102.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"78.0\" x2=\"328.0\" y2=\"78.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"54.0\" x2=\"328.0\" y2=\"54.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"30.0\" x2=\"328.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"126.0\" x2=\"328.0\" y2=\"126.0\" stroke=\"#222\" stroke-width=\"1.6\"/><line x1=\"184.0\" y1=\"222.0\" x2=\"184.0\" y2=\"30.0\" stroke=\"#222\" stroke-width=\"1.6\"/><text x=\"40.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−6</text><text x=\"64.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−5</text><text x=\"88.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−4</text><text x=\"112.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−3</text><text x=\"136.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−2</text><text x=\"160.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−1</text><text x=\"208.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">1</text><text x=\"232.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">2</text><text x=\"256.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">3</text><text x=\"280.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">4</text><text x=\"304.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">5</text><text x=\"328.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">6</text><text x=\"179.0\" y=\"226.0\" fill=\"#333\" text-anchor=\"end\">−8</text><text x=\"179.0\" y=\"202.0\" fill=\"#333\" text-anchor=\"end\">−6</text><text x=\"179.0\" y=\"178.0\" fill=\"#333\" text-anchor=\"end\">−4</text><text x=\"179.0\" y=\"154.0\" fill=\"#333\" text-anchor=\"end\">−2</text><text x=\"179.0\" y=\"106.0\" fill=\"#333\" text-anchor=\"end\">2</text><text x=\"179.0\" y=\"82.0\" fill=\"#333\" text-anchor=\"end\">4</text><text x=\"179.0\" y=\"58.0\" fill=\"#333\" text-anchor=\"end\">6</text><text x=\"179.0\" y=\"34.0\" fill=\"#333\" text-anchor=\"end\">8</text><text x=\"179.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"end\" font-style=\"italic\">O</text><text x=\"334.0\" y=\"130.0\" fill=\"#222\" font-style=\"italic\">x</text><text x=\"180.0\" y=\"20.0\" fill=\"#222\" font-style=\"italic\">y</text><polyline clip-path=\"url(#w1c415)\" points=\"40.0,246.0 43.6,235.5 47.2,225.5 50.8,216.0 54.4,207.1 58.0,198.8 61.6,190.9 65.2,183.6 68.8,176.9 72.4,170.7 76.0,165.0 79.6,159.9 83.2,155.3 86.8,151.2 90.4,147.7 94.0,144.8 97.6,142.3 101.2,140.4 104.8,139.1 108.4,138.3 112.0,138.0 115.6,138.3 119.2,139.1 122.8,140.4 126.4,142.3 130.0,144.8 133.6,147.7 137.2,151.2 140.8,155.3 144.4,159.9 148.0,165.0 151.6,170.7 155.2,176.9 158.8,183.6 162.4,190.9 166.0,198.8 169.6,207.1 173.2,216.0 176.8,225.5 180.4,235.5 184.0,246.0 187.6,257.1 191.2,268.7 194.8,280.8 198.4,293.5 202.0,306.8 205.6,320.5 209.2,334.8 212.8,349.7 216.4,365.1 220.0,381.0 223.6,397.5 227.2,414.5 230.8,432.0 234.4,450.1 238.0,468.8 241.6,487.9 245.2,507.6 248.8,527.9 252.4,548.7 256.0,570.0 259.6,591.9 263.2,614.3 266.8,637.2 270.4,660.7 274.0,684.8 277.6,709.3 281.2,734.4 284.8,760.1 288.4,786.3 292.0,813.0 295.6,840.3 299.2,868.1 302.8,896.4 306.4,925.3 310.0,954.8 313.6,984.7 317.2,1015.2 320.8,1046.3 324.4,1077.9 328.0,1110.0\" fill=\"none\" stroke=\"#c2185b\" stroke-width=\"2.6\"/><circle cx=\"112.0\" cy=\"138.0\" r=\"3.5\" fill=\"#222\"/><text x=\"118.0\" y=\"132.0\" fill=\"#222\" font-size=\"11\">(−3, −1)</text></svg>",
      "opties": [
        "y = x² + 6x + 10",
        "y = −x² − 6x − 8",
        "y = −x² + 6x − 10",
        "y = −x² − 6x − 10"
      ],
      "antwoord": 3
    },
    {
      "type": "invul",
      "vraag": "Geef de y-coördinaat van het snijpunt van de parabool bij y = −x² − 5x − 5 met de y-as.",
      "antwoord": "-5",
      "uitleg": "Bij x = 0 blijft alleen c over: het snijpunt met de y-as is (0, −5)."
    },
    {
      "type": "invul",
      "vraag": "Het aantal vliegjes in een kas verandert exponentieel met groeifactor 1,2 per uur. Om 10.00 uur zijn er 6000 vliegjes. Hoeveel waren er om 08.00 uur? Rond af op een geheel getal.",
      "antwoord": "4167",
      "uitleg": "Twee uur terug: twee keer delen door 1,2, dus 6000 : 1,2² ≈ 4166,7 → 4167.",
      "tolerantie": 1
    },
    {
      "type": "mc",
      "vraag": "Gegeven zijn A: 3t − p = 1 en B: 3t + q = 13. Substitueer formule B in formule A en druk p uit in q.",
      "uitleg": "Maak eerst 3t vrij uit B: 3t = 13 − q. Schrijf A als p = 3t − 1. Dus p = 13 − q − 1 = 12 − q.",
      "opties": [
        "p = 12 + q",
        "p = 12 − 3q",
        "p = 14 − q",
        "p = 12 − q"
      ],
      "antwoord": 3
    },
    {
      "type": "invul",
      "vraag": "Het wegdek van een brug gaat van punt O naar punt P. Met h = −0,01(a − 40)² + 36 bereken je de hoogte h in meters van de boog boven het wegdek, op a meter van O. Hoeveel meter hoog is de boog op 20 meter van O?",
      "antwoord": "32",
      "uitleg": "a = 20: h = −0,01 · (20 − 40)² + 36 = −0,01 · (−20)² + 36 = −0,01 · 400 + 36 = −4 + 36 = 32. Let op: (−20)² is positief."
    },
    {
      "type": "invul",
      "vraag": "Bij een hangbrug hoort de formule h = 0,02a² − 0,6a + 16. Hierin is h de hoogte boven de grond in meters en a de afstand in meters vanaf punt P (a = 0). Hoeveel meter hangt de brug minimaal boven de grond?",
      "antwoord": "11,5",
      "uitleg": "P ligt op hoogte 16. Zelfde hoogte: 0,02a² − 0,6a = 0 → a = 0 of a = 0,6 / 0,02 = 30. Laagste punt in het midden: a = 15, h = 11,5 m."
    },
    {
      "type": "waaronwaar",
      "vraag": "De bovenkant van een korf hangt 3 meter hoog. De baan van de bal is h = −¼a² + a + 2,25, met h de hoogte in meters en a de afstand in meters vanaf de speler. De speler staat 3 meter van de korf. Bewering: op 3 meter afstand is de bal precies 3 meter hoog.",
      "antwoord": true,
      "uitleg": "Waar. a = 3: h = −0,25 · 9 + 1 · 3 + 2,25 = −2,25 + 3 + 2,25 = 3. Dat is precies de hoogte van de korf."
    }
  ]
});
