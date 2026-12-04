/* Duru's Wiskunde (HAVO 3) — Herkansing H3 · Zwakke punten 9 — haakjes, top, groei
   Gegenereerd met tools/gen_wiskunde_herkansing_h3_zwakte.py */
DURU.registerExamen({
  "id": "ex-wiskunde-herkansing-h3-28",
  "hoofdstuk": 91,
  "paragraaf": "mix",
  "titel": "Herkansing H3 · Zwakke punten 9 — haakjes, top, groei",
  "vak": "Wiskunde · Herkansing H3",
  "icoon": "🎯",
  "duurMin": 35,
  "vragen": [
    {
      "type": "invul",
      "vraag": "Schrijf y = (x + 8)(x − 3) zonder haakjes: y = x² + …x + …. Welk getal staat er vóór x? (Tip: tel de twee getallen in de haakjes op.)",
      "antwoord": "5",
      "uitleg": "Elke term uit het eerste haakje keer elke term uit het tweede: x · x = x², x · (−3) = −3x, 8 · x = 8x, 8 · (−3) = −24. Samen: y = x² + 5x − 24. Vóór x staat 8 + (−3) = 5."
    },
    {
      "type": "invul",
      "vraag": "Schrijf y = (x + 3)(x + 6) zonder haakjes: y = x² + …x + …. Welk getal staat er los? (Tip: vermenigvuldig de twee getallen in de haakjes.)",
      "antwoord": "18",
      "uitleg": "Elke term uit het eerste haakje keer elke term uit het tweede: x · x = x², x · 6 = 6x, 3 · x = 3x, 3 · 6 = 18. Samen: y = x² + 9x + 18. Los getal = 3 · 6 = 18."
    },
    {
      "type": "invul",
      "vraag": "Schrijf y = 4(x + 3)(x + 9) in de vorm y = ax² + bx + c. Hoe groot is b?",
      "antwoord": "48",
      "uitleg": "(x + 3)(x + 9) = x² + 12x + 27; keer 4 geeft y = 4x² + 48x + 108, dus b = 48."
    },
    {
      "type": "invul",
      "vraag": "Een parabool snijdt de x-as in x = −3 en x = 7. De top ligt precies in het midden tussen die twee punten. Bereken de x-coördinaat van de top. Een breuk of decimaal getal mag.",
      "antwoord": "2",
      "uitleg": "Midden = (eerste + tweede) : 2 = (−3 + 7) : 2 = 4 : 2 = 2. Zo vind je ook de top van een tunnelboog of van y = a(x − p)(x − q): eerst de nulpunten, dan het midden."
    },
    {
      "type": "invul",
      "vraag": "Bereken de x-coördinaat van de top van de parabool bij y = (x + 7)(x + 5).",
      "antwoord": "-6",
      "uitleg": "(x + 7)(x + 5) = 0 → x = −7 of x = −5: de snijpunten met de x-as zijn (−7, 0) en (−5, 0). De top ligt midden tussen x = −7 en x = −5: x = (−7 + (−5)) / 2 = −6. y = (−6 − (−7))(−6 − (−5)) = −1. Top (−6, −1)."
    },
    {
      "type": "invul",
      "vraag": "Een tunnelboog hoort bij h = 5,6a − 0,4a² (h en a in meters, a vanaf de linkermuur). Stap 1: haal a buiten haakjes: h = a(5,6 − 0,4a). Stap 2: h = 0 als a = 0 of als 5,6 − 0,4a = 0. Bereken die tweede a: hoe breed is de tunnel in meters?",
      "antwoord": "14",
      "uitleg": "5,6 − 0,4a = 0 → 0,4a = 5,6 → a = 5,6 : 0,4 = 14. De tunnel loopt van a = 0 tot a = 14, dus 14 m breed. Het hoogste punt ligt in het midden, bij a = 7."
    },
    {
      "type": "invul",
      "vraag": "Het aantal muggen verandert exponentieel met groeifactor 1,25 per uur. Om 08.00 uur zijn er 4800 muggen. Hoeveel muggen waren er om 07.00 uur? Rond af op een geheel getal.",
      "antwoord": "3840",
      "uitleg": "Terug in de tijd: delen door de groeifactor. 4800 : 1,25 ≈ 3840,0 → 3840 muggen.",
      "tolerantie": 1
    },
    {
      "type": "invul",
      "vraag": "Het wegdek van een brug gaat van punt O naar punt P. Met h = −0,004(a − 75)² + 35 bereken je de hoogte h in meters van de boog boven het wegdek, op a meter van O. De boog is boven P even hoog als boven O. Bereken OP in meters.",
      "antwoord": "150",
      "uitleg": "De top ligt bij a = 75 (dan is het kwadraat 0). O ligt 75 m links van de top, P even hoog dus 75 m rechts: OP = 2 · 75 = 150 m."
    },
    {
      "type": "mc",
      "vraag": "In de figuur zie je een parabool met top (−2, 2). Welke formule hoort bij deze parabool?",
      "uitleg": "1 Uit x = 0 volgt y = −2. 2 −x² − 4x − 2 = −2 → −x² − 4x = 0 → x(−x − 4) = 0 → x = 0 of x = −4. 3 De x-coördinaat van de top ligt midden tussen 0 en −4: x = −2. 4 y = −(−2)² − 4 · (−2) − 2 = 2. 5 De top is (−2, 2). Bij de andere formules ligt de top ergens anders of is het een dalparabool.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 378 252\" width=\"378\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"12\"><rect x=\"0\" y=\"0\" width=\"378\" height=\"252\" rx=\"12\" fill=\"#ffffff\"/><defs><clipPath id=\"w1c1228\"><rect x=\"40.0\" y=\"30.0\" width=\"288.0\" height=\"192.0\"/></clipPath></defs><line x1=\"40.0\" y1=\"222.0\" x2=\"40.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"64.0\" y1=\"222.0\" x2=\"64.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"88.0\" y1=\"222.0\" x2=\"88.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"112.0\" y1=\"222.0\" x2=\"112.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"136.0\" y1=\"222.0\" x2=\"136.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"160.0\" y1=\"222.0\" x2=\"160.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"184.0\" y1=\"222.0\" x2=\"184.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"208.0\" y1=\"222.0\" x2=\"208.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"232.0\" y1=\"222.0\" x2=\"232.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"256.0\" y1=\"222.0\" x2=\"256.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"280.0\" y1=\"222.0\" x2=\"280.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"304.0\" y1=\"222.0\" x2=\"304.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"328.0\" y1=\"222.0\" x2=\"328.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"222.0\" x2=\"328.0\" y2=\"222.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"198.0\" x2=\"328.0\" y2=\"198.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"174.0\" x2=\"328.0\" y2=\"174.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"150.0\" x2=\"328.0\" y2=\"150.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"126.0\" x2=\"328.0\" y2=\"126.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"102.0\" x2=\"328.0\" y2=\"102.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"78.0\" x2=\"328.0\" y2=\"78.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"54.0\" x2=\"328.0\" y2=\"54.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"30.0\" x2=\"328.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"126.0\" x2=\"328.0\" y2=\"126.0\" stroke=\"#222\" stroke-width=\"1.6\"/><line x1=\"184.0\" y1=\"222.0\" x2=\"184.0\" y2=\"30.0\" stroke=\"#222\" stroke-width=\"1.6\"/><text x=\"40.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−6</text><text x=\"64.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−5</text><text x=\"88.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−4</text><text x=\"112.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−3</text><text x=\"136.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−2</text><text x=\"160.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−1</text><text x=\"208.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">1</text><text x=\"232.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">2</text><text x=\"256.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">3</text><text x=\"280.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">4</text><text x=\"304.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">5</text><text x=\"328.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">6</text><text x=\"179.0\" y=\"226.0\" fill=\"#333\" text-anchor=\"end\">−8</text><text x=\"179.0\" y=\"202.0\" fill=\"#333\" text-anchor=\"end\">−6</text><text x=\"179.0\" y=\"178.0\" fill=\"#333\" text-anchor=\"end\">−4</text><text x=\"179.0\" y=\"154.0\" fill=\"#333\" text-anchor=\"end\">−2</text><text x=\"179.0\" y=\"106.0\" fill=\"#333\" text-anchor=\"end\">2</text><text x=\"179.0\" y=\"82.0\" fill=\"#333\" text-anchor=\"end\">4</text><text x=\"179.0\" y=\"58.0\" fill=\"#333\" text-anchor=\"end\">6</text><text x=\"179.0\" y=\"34.0\" fill=\"#333\" text-anchor=\"end\">8</text><text x=\"179.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"end\" font-style=\"italic\">O</text><text x=\"334.0\" y=\"130.0\" fill=\"#222\" font-style=\"italic\">x</text><text x=\"180.0\" y=\"20.0\" fill=\"#222\" font-style=\"italic\">y</text><polyline clip-path=\"url(#w1c1228)\" points=\"40.0,294.0 43.6,279.9 47.2,266.3 50.8,253.2 54.4,240.7 58.0,228.8 61.6,217.3 65.2,206.4 68.8,196.1 72.4,186.3 76.0,177.0 79.6,168.3 83.2,160.1 86.8,152.4 90.4,145.3 94.0,138.8 97.6,132.7 101.2,127.2 104.8,122.3 108.4,117.9 112.0,114.0 115.6,110.7 119.2,107.9 122.8,105.6 126.4,103.9 130.0,102.8 133.6,102.1 137.2,102.0 140.8,102.5 144.4,103.5 148.0,105.0 151.6,107.1 155.2,109.7 158.8,112.8 162.4,116.5 166.0,120.8 169.6,125.5 173.2,130.8 176.8,136.7 180.4,143.1 184.0,150.0 187.6,157.5 191.2,165.5 194.8,174.0 198.4,183.1 202.0,192.8 205.6,202.9 209.2,213.6 212.8,224.9 216.4,236.7 220.0,249.0 223.6,261.9 227.2,275.3 230.8,289.2 234.4,303.7 238.0,318.8 241.6,334.3 245.2,350.4 248.8,367.1 252.4,384.3 256.0,402.0 259.6,420.3 263.2,439.1 266.8,458.4 270.4,478.3 274.0,498.8 277.6,519.7 281.2,541.2 284.8,563.3 288.4,585.9 292.0,609.0 295.6,632.7 299.2,656.9 302.8,681.6 306.4,706.9 310.0,732.8 313.6,759.1 317.2,786.0 320.8,813.5 324.4,841.5 328.0,870.0\" fill=\"none\" stroke=\"#c2185b\" stroke-width=\"2.6\"/><circle cx=\"136.0\" cy=\"102.0\" r=\"3.5\" fill=\"#222\"/><text x=\"142.0\" y=\"96.0\" fill=\"#222\" font-size=\"11\">(−2, 2)</text></svg>",
      "opties": [
        "y = −x² − 4x + 1",
        "y = x² + 4x + 2",
        "y = −x² − 4x − 2",
        "y = −x² + 4x − 2"
      ],
      "antwoord": 2
    },
    {
      "type": "invul",
      "vraag": "Bereken de x-coördinaat van de top van de parabool bij de formule y = −½x² − 4x − 13.",
      "antwoord": "-4",
      "uitleg": "1 Uit x = 0 volgt y = −13. 2 −½x² − 4x − 13 = −13 → −½x² − 4x = 0 → x(−½x − 4) = 0 → x = 0 of x = −8. 3 De x-coördinaat van de top ligt midden tussen 0 en −8: x = −4. 4 y = −½·(−4)² − 4 · (−4) − 13 = −5. 5 De top is (−4, −5)."
    },
    {
      "type": "invul",
      "vraag": "Substitueer M: q = 2r − 1 in P: W = 4q − 5 en vereenvoudig tot W = …r + …. Welk getal staat er los (zonder r)?",
      "antwoord": "-9",
      "uitleg": "Vervang q door (2r − 1), met haakjes: W = 4(2r − 1) − 5 = 8r − 4 − 5 = 8r − 9. Het getal vóór de haakjes keer álle termen, ook het losse getal."
    },
    {
      "type": "invul",
      "vraag": "De formule h = 8a − 0,8a² hoort bij de hoogte van een tunnelboog (h in meters, a in meters vanaf de linkermuur). Hoeveel meter hoog is de tunnel in het midden?",
      "antwoord": "20",
      "uitleg": "8a − 0,8a² = 0 → a(8 − 0,8a) = 0 → a = 0 of a = 8 / 0,8 = 10. De tunnel is 10 m breed. Midden: a = 5, h = 8 · 5 − 0,8 · 5² = 20 m."
    },
    {
      "type": "mc",
      "vraag": "Het aantal inwoners van een dorp neemt elk jaar met 12% toe. Wat is de groeifactor per jaar?",
      "uitleg": "+12% → groeifactor 1 + 0,12 = 1,12.",
      "opties": [
        "0,88",
        "1,12",
        "2,2",
        "0,12"
      ],
      "antwoord": 1
    },
    {
      "type": "invul",
      "vraag": "Geef de y-coördinaat van het snijpunt van de parabool bij y = −(x − 9)(x + 3) met de y-as.",
      "antwoord": "27",
      "uitleg": "Vul x = 0 in: y = −(0 − 9)(0 − (−3)) = 27. Het snijpunt is (0, 27)."
    },
    {
      "type": "waaronwaar",
      "vraag": "Bij de formule y = x² + 2x + 8 hoort het punt (−3, 11).",
      "antwoord": true,
      "uitleg": "Waar. x = −3 invullen: y = (−3)² + 2 · (−3) + 8 = 11."
    },
    {
      "type": "invul",
      "vraag": "Geef de formule van de symmetrieas van de parabool bij y = −½x² − 4x − 3. Vul in: x = …",
      "antwoord": "-4",
      "uitleg": "1 Uit x = 0 volgt y = −3. 2 −½x² − 4x − 3 = −3 → −½x² − 4x = 0 → x(−½x − 4) = 0 → x = 0 of x = −8. 3 De x-coördinaat van de top ligt midden tussen 0 en −8: x = −4. 4 y = −½·(−4)² − 4 · (−4) − 3 = 5. 5 De top is (−4, 5). De symmetrieas is de lijn x = −4."
    },
    {
      "type": "mc",
      "vraag": "Gegeven zijn A: 6t − p = 7 en B: 3t + q = 9. Substitueer formule B in formule A en druk p uit in q.",
      "uitleg": "Maak eerst 3t vrij uit B: 3t = 9 − q. Schrijf A als p = 6t − 7. 6t = 2 · 3t = 2(9 − q) = 18 − 2q. Dus p = 18 − 2q − 7 = 11 − 2q.",
      "opties": [
        "p = 25 − 2q",
        "p = 11 − 2q",
        "p = 2 − 2q",
        "p = 11 + 2q"
      ],
      "antwoord": 1
    },
    {
      "type": "mc",
      "vraag": "Lijn p gaat door (0, 4) en lijn q door (0, 10). De lijnen snijden elkaar buiten de figuur. Stel bij beide lijnen een formule op en bereken de coördinaten van het snijpunt.",
      "uitleg": "Lijn p: y = x + 4. Lijn q: y = 0,5x + 10. Gelijkstellen: x + 4 = 0,5x + 10 geeft x = 12 en y = 16.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 304 268\" width=\"304\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"12\"><rect x=\"0\" y=\"0\" width=\"304\" height=\"268\" rx=\"12\" fill=\"#ffffff\"/><defs><clipPath id=\"w1c1227\"><rect x=\"40.0\" y=\"30.0\" width=\"234.0\" height=\"208.0\"/></clipPath></defs><line x1=\"40.0\" y1=\"238.0\" x2=\"40.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"66.0\" y1=\"238.0\" x2=\"66.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"92.0\" y1=\"238.0\" x2=\"92.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"118.0\" y1=\"238.0\" x2=\"118.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"144.0\" y1=\"238.0\" x2=\"144.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"170.0\" y1=\"238.0\" x2=\"170.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"196.0\" y1=\"238.0\" x2=\"196.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"222.0\" y1=\"238.0\" x2=\"222.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"248.0\" y1=\"238.0\" x2=\"248.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"274.0\" y1=\"238.0\" x2=\"274.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"238.0\" x2=\"274.0\" y2=\"238.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"212.0\" x2=\"274.0\" y2=\"212.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"186.0\" x2=\"274.0\" y2=\"186.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"160.0\" x2=\"274.0\" y2=\"160.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"134.0\" x2=\"274.0\" y2=\"134.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"108.0\" x2=\"274.0\" y2=\"108.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"82.0\" x2=\"274.0\" y2=\"82.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"56.0\" x2=\"274.0\" y2=\"56.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"30.0\" x2=\"274.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"212.0\" x2=\"274.0\" y2=\"212.0\" stroke=\"#222\" stroke-width=\"1.6\"/><line x1=\"66.0\" y1=\"238.0\" x2=\"66.0\" y2=\"30.0\" stroke=\"#222\" stroke-width=\"1.6\"/><text x=\"40.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">−1</text><text x=\"92.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">1</text><text x=\"118.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">2</text><text x=\"144.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">3</text><text x=\"170.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">4</text><text x=\"196.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">5</text><text x=\"222.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">6</text><text x=\"248.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">7</text><text x=\"274.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">8</text><text x=\"61.0\" y=\"242.0\" fill=\"#333\" text-anchor=\"end\">−2</text><text x=\"61.0\" y=\"190.0\" fill=\"#333\" text-anchor=\"end\">2</text><text x=\"61.0\" y=\"164.0\" fill=\"#333\" text-anchor=\"end\">4</text><text x=\"61.0\" y=\"138.0\" fill=\"#333\" text-anchor=\"end\">6</text><text x=\"61.0\" y=\"112.0\" fill=\"#333\" text-anchor=\"end\">8</text><text x=\"61.0\" y=\"86.0\" fill=\"#333\" text-anchor=\"end\">10</text><text x=\"61.0\" y=\"60.0\" fill=\"#333\" text-anchor=\"end\">12</text><text x=\"61.0\" y=\"34.0\" fill=\"#333\" text-anchor=\"end\">14</text><text x=\"61.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"end\" font-style=\"italic\">O</text><text x=\"280.0\" y=\"216.0\" fill=\"#222\" font-style=\"italic\">x</text><text x=\"62.0\" y=\"20.0\" fill=\"#222\" font-style=\"italic\">y</text><line clip-path=\"url(#w1c1227)\" x1=\"14.0\" y1=\"186.0\" x2=\"300.0\" y2=\"43.0\" stroke=\"#c2185b\" stroke-width=\"2.6\"/><text x=\"264.4\" y=\"55.8\" fill=\"#c2185b\" font-weight=\"bold\" font-style=\"italic\" font-size=\"14\">p</text><line clip-path=\"url(#w1c1227)\" x1=\"14.0\" y1=\"95.0\" x2=\"300.0\" y2=\"23.5\" stroke=\"#0d9488\" stroke-width=\"2.6\"/><text x=\"238.4\" y=\"32.4\" fill=\"#0d9488\" font-weight=\"bold\" font-style=\"italic\" font-size=\"14\">q</text><circle cx=\"66.0\" cy=\"160.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"274.0\" cy=\"56.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"66.0\" cy=\"82.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"274.0\" cy=\"30.0\" r=\"3.5\" fill=\"#222\"/></svg>",
      "opties": [
        "(12, 6)",
        "(14, 18)",
        "(16, 12)",
        "(12, 16)"
      ],
      "antwoord": 3
    },
    {
      "type": "mc",
      "vraag": "Het aantal volgers van een vlog is nu 1200 en neemt elk jaar met 300 toe. Welke formule hoort bij het aantal A na t jaar?",
      "uitleg": "Er gaat elk jaar hetzelfde aantal (300) bij: lineair, A = begin + 300t.",
      "opties": [
        "A = 1200 · 300ᵗ",
        "A = 300 + 1200t",
        "A = 1200 · 3ᵗ",
        "A = 1200 + 300t"
      ],
      "antwoord": 3
    },
    {
      "type": "invul",
      "vraag": "Het wegdek van een brug gaat van punt O naar punt P. Met h = −0,005(a − 40)² + 35 bereken je de hoogte h in meters van de boog boven het wegdek, op a meter van O. Hoeveel meter is de boog op zijn hoogste punt?",
      "antwoord": "35",
      "uitleg": "Het hoogste punt is de top: bij a = 40 is (a − 40)² = 0, dus h = 35 m."
    }
  ]
});
