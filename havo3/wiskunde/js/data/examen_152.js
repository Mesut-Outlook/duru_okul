/* Duru's Wiskunde (HAVO 3) — Herkansing H3 · Zwakke punten 2 — haakjes, top, groei
   Gegenereerd met tools/gen_wiskunde_herkansing_h3_zwakte.py */
DURU.registerExamen({
  "id": "ex-wiskunde-herkansing-h3-21",
  "hoofdstuk": 91,
  "paragraaf": "mix",
  "titel": "Herkansing H3 · Zwakke punten 2 — haakjes, top, groei",
  "vak": "Wiskunde · Herkansing H3",
  "icoon": "🎯",
  "duurMin": 35,
  "vragen": [
    {
      "type": "invul",
      "vraag": "Schrijf y = (x − 5)(x + 1) zonder haakjes: y = x² + …x + …. Welk getal staat er vóór x? (Tip: tel de twee getallen in de haakjes op.)",
      "antwoord": "-4",
      "uitleg": "Elke term uit het eerste haakje keer elke term uit het tweede: x · x = x², x · 1 = 1x, −5 · x = −5x, −5 · 1 = −5. Samen: y = x² − 4x − 5. Vóór x staat −5 + 1 = −4."
    },
    {
      "type": "invul",
      "vraag": "Schrijf y = (x − 7)(x + 4) zonder haakjes: y = x² + …x + …. Welk getal staat er los? (Tip: vermenigvuldig de twee getallen in de haakjes.)",
      "antwoord": "-28",
      "uitleg": "Elke term uit het eerste haakje keer elke term uit het tweede: x · x = x², x · 4 = 4x, −7 · x = −7x, −7 · 4 = −28. Samen: y = x² − 3x − 28. Los getal = −7 · 4 = −28; plus keer min is min."
    },
    {
      "type": "invul",
      "vraag": "Schrijf y = −2(x − 4)(x + 6) in de vorm y = ax² + bx + c. Hoe groot is b?",
      "antwoord": "-4",
      "uitleg": "(x − 4)(x + 6) = x² + 2x − 24; keer −2 geeft y = −2x² − 4x + 48, dus b = −4."
    },
    {
      "type": "invul",
      "vraag": "Een parabool snijdt de x-as in x = 6 en x = 12. De top ligt precies in het midden tussen die twee punten. Bereken de x-coördinaat van de top. Een breuk of decimaal getal mag.",
      "antwoord": "9",
      "uitleg": "Midden = (eerste + tweede) : 2 = (6 + 12) : 2 = 18 : 2 = 9. Zo vind je ook de top van een tunnelboog of van y = a(x − p)(x − q): eerst de nulpunten, dan het midden."
    },
    {
      "type": "invul",
      "vraag": "Bereken de x-coördinaat van de top van de parabool bij y = ½(x + 3)(x − 5).",
      "antwoord": "1",
      "uitleg": "½(x + 3)(x − 5) = 0 → x = −3 of x = 5: de snijpunten met de x-as zijn (−3, 0) en (5, 0). De top ligt midden tussen x = −3 en x = 5: x = (−3 + 5) / 2 = 1. y = ½ · (1 − (−3))(1 − 5) = −8. Top (1, −8)."
    },
    {
      "type": "invul",
      "vraag": "Een tunnelboog hoort bij h = 16,5a − 1,5a² (h en a in meters, a vanaf de linkermuur). Stap 1: haal a buiten haakjes: h = a(16,5 − 1,5a). Stap 2: h = 0 als a = 0 of als 16,5 − 1,5a = 0. Bereken die tweede a: hoe breed is de tunnel in meters?",
      "antwoord": "11",
      "uitleg": "16,5 − 1,5a = 0 → 1,5a = 16,5 → a = 16,5 : 1,5 = 11. De tunnel loopt van a = 0 tot a = 11, dus 11 m breed. Het hoogste punt ligt in het midden, bij a = 5,5."
    },
    {
      "type": "waaronwaar",
      "vraag": "De bovenkant van een korf hangt 3 meter hoog. De baan van de bal is h = −½a² + 2,6a + 2,5, met h de hoogte in meters en a de afstand in meters vanaf de speler. De speler staat 5 meter van de korf. Bewering: op 5 meter afstand is de bal precies 3 meter hoog.",
      "antwoord": true,
      "uitleg": "Waar. a = 5: h = −0,5 · 25 + 2,6 · 5 + 2,5 = −12,5 + 13 + 2,5 = 3. Dat is precies de hoogte van de korf."
    },
    {
      "type": "mc",
      "vraag": "Gegeven zijn de formules y = 4x² + 8x + 5, y = −¼x² − 7x + 6, y = −3x² + 4x en y = −5x² − 8x + 5. Bij welke formule is de parabool het smalst?",
      "uitleg": "Vergelijk de getallen voor x²: 4, −¼, −3, −5. Het verst van 0 ligt −5, dus die parabool is het smalst.",
      "opties": [
        "y = −5x² − 8x + 5",
        "y = −3x² + 4x",
        "y = −¼x² − 7x + 6",
        "y = 4x² + 8x + 5"
      ],
      "antwoord": 0
    },
    {
      "type": "mc",
      "vraag": "Het aantal abonnees van een krant is nu 5000 en neemt elk jaar met 40 af. Welke formule hoort bij het aantal A na t jaar?",
      "uitleg": "Er gaat elk jaar hetzelfde aantal (40) af: lineair, A = begin − 40t.",
      "opties": [
        "A = 5000 · 40ᵗ",
        "A = 5000 − 40t",
        "A = 5000 · 0,6ᵗ",
        "A = 40 − 5000t"
      ],
      "antwoord": 1
    },
    {
      "type": "mc",
      "vraag": "Lijn p gaat door (0, −2) en lijn q door (0, 10). De lijnen snijden elkaar buiten de figuur. Stel bij beide lijnen een formule op en bereken de coördinaten van het snijpunt.",
      "uitleg": "Lijn p: y = 1,5x − 2. Lijn q: y = x + 10. Gelijkstellen: 1,5x − 2 = x + 10 geeft x = 24 en y = 34.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 304 268\" width=\"304\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"12\"><rect x=\"0\" y=\"0\" width=\"304\" height=\"268\" rx=\"12\" fill=\"#ffffff\"/><defs><clipPath id=\"w1c4\"><rect x=\"40.0\" y=\"30.0\" width=\"234.0\" height=\"208.0\"/></clipPath></defs><line x1=\"40.0\" y1=\"238.0\" x2=\"40.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"66.0\" y1=\"238.0\" x2=\"66.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"92.0\" y1=\"238.0\" x2=\"92.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"118.0\" y1=\"238.0\" x2=\"118.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"144.0\" y1=\"238.0\" x2=\"144.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"170.0\" y1=\"238.0\" x2=\"170.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"196.0\" y1=\"238.0\" x2=\"196.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"222.0\" y1=\"238.0\" x2=\"222.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"248.0\" y1=\"238.0\" x2=\"248.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"274.0\" y1=\"238.0\" x2=\"274.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"238.0\" x2=\"274.0\" y2=\"238.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"212.0\" x2=\"274.0\" y2=\"212.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"186.0\" x2=\"274.0\" y2=\"186.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"160.0\" x2=\"274.0\" y2=\"160.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"134.0\" x2=\"274.0\" y2=\"134.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"108.0\" x2=\"274.0\" y2=\"108.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"82.0\" x2=\"274.0\" y2=\"82.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"56.0\" x2=\"274.0\" y2=\"56.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"30.0\" x2=\"274.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"212.0\" x2=\"274.0\" y2=\"212.0\" stroke=\"#222\" stroke-width=\"1.6\"/><line x1=\"66.0\" y1=\"238.0\" x2=\"66.0\" y2=\"30.0\" stroke=\"#222\" stroke-width=\"1.6\"/><text x=\"40.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">−1</text><text x=\"92.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">1</text><text x=\"118.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">2</text><text x=\"144.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">3</text><text x=\"170.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">4</text><text x=\"196.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">5</text><text x=\"222.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">6</text><text x=\"248.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">7</text><text x=\"274.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">8</text><text x=\"61.0\" y=\"242.0\" fill=\"#333\" text-anchor=\"end\">−2</text><text x=\"61.0\" y=\"190.0\" fill=\"#333\" text-anchor=\"end\">2</text><text x=\"61.0\" y=\"164.0\" fill=\"#333\" text-anchor=\"end\">4</text><text x=\"61.0\" y=\"138.0\" fill=\"#333\" text-anchor=\"end\">6</text><text x=\"61.0\" y=\"112.0\" fill=\"#333\" text-anchor=\"end\">8</text><text x=\"61.0\" y=\"86.0\" fill=\"#333\" text-anchor=\"end\">10</text><text x=\"61.0\" y=\"60.0\" fill=\"#333\" text-anchor=\"end\">12</text><text x=\"61.0\" y=\"34.0\" fill=\"#333\" text-anchor=\"end\">14</text><text x=\"61.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"end\" font-style=\"italic\">O</text><text x=\"280.0\" y=\"216.0\" fill=\"#222\" font-style=\"italic\">x</text><text x=\"62.0\" y=\"20.0\" fill=\"#222\" font-style=\"italic\">y</text><line clip-path=\"url(#w1c4)\" x1=\"14.0\" y1=\"277.0\" x2=\"300.0\" y2=\"62.5\" stroke=\"#c2185b\" stroke-width=\"2.6\"/><text x=\"264.4\" y=\"85.7\" fill=\"#c2185b\" font-weight=\"bold\" font-style=\"italic\" font-size=\"14\">p</text><line clip-path=\"url(#w1c4)\" x1=\"14.0\" y1=\"108.0\" x2=\"300.0\" y2=\"-35.0\" stroke=\"#0d9488\" stroke-width=\"2.6\"/><text x=\"160.4\" y=\"29.8\" fill=\"#0d9488\" font-weight=\"bold\" font-style=\"italic\" font-size=\"14\">q</text><circle cx=\"66.0\" cy=\"238.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"274.0\" cy=\"82.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"66.0\" cy=\"82.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"170.0\" cy=\"30.0\" r=\"3.5\" fill=\"#222\"/></svg>",
      "opties": [
        "(24, 24)",
        "(24, 34)",
        "(26, 37)",
        "(34, 24)"
      ],
      "antwoord": 1
    },
    {
      "type": "mc",
      "vraag": "In de figuur zie je een parabool met top (3, −1). Welke formule hoort bij deze parabool?",
      "uitleg": "1 Uit x = 0 volgt y = −19. 2 −2x² + 12x − 19 = −19 → −2x² + 12x = 0 → x(−2x + 12) = 0 → x = 0 of x = 6. 3 De x-coördinaat van de top ligt midden tussen 0 en 6: x = 3. 4 y = −2·3² + 12 · 3 − 19 = −1. 5 De top is (3, −1). Bij de andere formules ligt de top ergens anders of is het een dalparabool.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 378 252\" width=\"378\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"12\"><rect x=\"0\" y=\"0\" width=\"378\" height=\"252\" rx=\"12\" fill=\"#ffffff\"/><defs><clipPath id=\"w1c5\"><rect x=\"40.0\" y=\"30.0\" width=\"288.0\" height=\"192.0\"/></clipPath></defs><line x1=\"40.0\" y1=\"222.0\" x2=\"40.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"64.0\" y1=\"222.0\" x2=\"64.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"88.0\" y1=\"222.0\" x2=\"88.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"112.0\" y1=\"222.0\" x2=\"112.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"136.0\" y1=\"222.0\" x2=\"136.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"160.0\" y1=\"222.0\" x2=\"160.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"184.0\" y1=\"222.0\" x2=\"184.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"208.0\" y1=\"222.0\" x2=\"208.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"232.0\" y1=\"222.0\" x2=\"232.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"256.0\" y1=\"222.0\" x2=\"256.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"280.0\" y1=\"222.0\" x2=\"280.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"304.0\" y1=\"222.0\" x2=\"304.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"328.0\" y1=\"222.0\" x2=\"328.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"222.0\" x2=\"328.0\" y2=\"222.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"198.0\" x2=\"328.0\" y2=\"198.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"174.0\" x2=\"328.0\" y2=\"174.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"150.0\" x2=\"328.0\" y2=\"150.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"126.0\" x2=\"328.0\" y2=\"126.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"102.0\" x2=\"328.0\" y2=\"102.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"78.0\" x2=\"328.0\" y2=\"78.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"54.0\" x2=\"328.0\" y2=\"54.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"30.0\" x2=\"328.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"126.0\" x2=\"328.0\" y2=\"126.0\" stroke=\"#222\" stroke-width=\"1.6\"/><line x1=\"184.0\" y1=\"222.0\" x2=\"184.0\" y2=\"30.0\" stroke=\"#222\" stroke-width=\"1.6\"/><text x=\"40.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−6</text><text x=\"64.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−5</text><text x=\"88.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−4</text><text x=\"112.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−3</text><text x=\"136.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−2</text><text x=\"160.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−1</text><text x=\"208.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">1</text><text x=\"232.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">2</text><text x=\"256.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">3</text><text x=\"280.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">4</text><text x=\"304.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">5</text><text x=\"328.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">6</text><text x=\"179.0\" y=\"226.0\" fill=\"#333\" text-anchor=\"end\">−8</text><text x=\"179.0\" y=\"202.0\" fill=\"#333\" text-anchor=\"end\">−6</text><text x=\"179.0\" y=\"178.0\" fill=\"#333\" text-anchor=\"end\">−4</text><text x=\"179.0\" y=\"154.0\" fill=\"#333\" text-anchor=\"end\">−2</text><text x=\"179.0\" y=\"106.0\" fill=\"#333\" text-anchor=\"end\">2</text><text x=\"179.0\" y=\"82.0\" fill=\"#333\" text-anchor=\"end\">4</text><text x=\"179.0\" y=\"58.0\" fill=\"#333\" text-anchor=\"end\">6</text><text x=\"179.0\" y=\"34.0\" fill=\"#333\" text-anchor=\"end\">8</text><text x=\"179.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"end\" font-style=\"italic\">O</text><text x=\"334.0\" y=\"130.0\" fill=\"#222\" font-style=\"italic\">x</text><text x=\"180.0\" y=\"20.0\" fill=\"#222\" font-style=\"italic\">y</text><polyline clip-path=\"url(#w1c5)\" points=\"40.0,2082.0 43.6,2017.7 47.2,1954.6 50.8,1892.5 54.4,1831.4 58.0,1771.5 61.6,1712.6 65.2,1654.9 68.8,1598.2 72.4,1542.5 76.0,1488.0 79.6,1434.5 83.2,1382.2 86.8,1330.9 90.4,1280.6 94.0,1231.5 97.6,1183.4 101.2,1136.5 104.8,1090.6 108.4,1045.7 112.0,1002.0 115.6,959.3 119.2,917.8 122.8,877.3 126.4,837.8 130.0,799.5 133.6,762.2 137.2,726.1 140.8,691.0 144.4,656.9 148.0,624.0 151.6,592.1 155.2,561.4 158.8,531.7 162.4,503.0 166.0,475.5 169.6,449.0 173.2,423.7 176.8,399.4 180.4,376.1 184.0,354.0 187.6,332.9 191.2,313.0 194.8,294.1 198.4,276.2 202.0,259.5 205.6,243.8 209.2,229.3 212.8,215.8 216.4,203.3 220.0,192.0 223.6,181.7 227.2,172.6 230.8,164.5 234.4,157.4 238.0,151.5 241.6,146.6 245.2,142.9 248.8,140.2 252.4,138.5 256.0,138.0 259.6,138.5 263.2,140.2 266.8,142.9 270.4,146.6 274.0,151.5 277.6,157.4 281.2,164.5 284.8,172.6 288.4,181.7 292.0,192.0 295.6,203.3 299.2,215.8 302.8,229.3 306.4,243.8 310.0,259.5 313.6,276.2 317.2,294.1 320.8,313.0 324.4,332.9 328.0,354.0\" fill=\"none\" stroke=\"#c2185b\" stroke-width=\"2.6\"/><circle cx=\"256.0\" cy=\"138.0\" r=\"3.5\" fill=\"#222\"/><text x=\"262.0\" y=\"132.0\" fill=\"#222\" font-size=\"11\">(3, −1)</text></svg>",
      "opties": [
        "y = 2x² − 12x + 19",
        "y = −2x² − 12x − 19",
        "y = −2x² + 12x − 17",
        "y = −2x² + 12x − 19"
      ],
      "antwoord": 3
    },
    {
      "type": "invul",
      "vraag": "Bij een hangbrug hoort de formule h = 0,04a² − 1,2a + 34. Hierin is h de hoogte boven de grond in meters en a de afstand in meters vanaf punt P (a = 0). Hoeveel meter hangt de brug minimaal boven de grond?",
      "antwoord": "25",
      "uitleg": "P ligt op hoogte 34. Zelfde hoogte: 0,04a² − 1,2a = 0 → a = 0 of a = 1,2 / 0,04 = 30. Laagste punt in het midden: a = 15, h = 25 m."
    },
    {
      "type": "invul",
      "vraag": "Het aantal vliegjes in een kas verandert exponentieel met groeifactor 1,2 per uur. Om 14.00 uur zijn er 2400 vliegjes. Hoeveel waren er om 12.00 uur? Rond af op een geheel getal.",
      "antwoord": "1667",
      "uitleg": "Twee uur terug: twee keer delen door 1,2, dus 2400 : 1,2² ≈ 1666,7 → 1667.",
      "tolerantie": 1
    },
    {
      "type": "mc",
      "vraag": "Wat voor grafiek hoort bij de formule y = (x − 3)(5 − x) + 4x²?",
      "uitleg": "(x − 3)(5 − x) = −x² + 8x − 15. Samen met 4x²: y = 3x² + 8x − 15.",
      "opties": [
        "een rechte lijn, want er staan haakjes in de formule",
        "een bergparabool, want de formule begint met een minteken",
        "een dalparabool, want na haakjes wegwerken staat er 3x²",
        "een bergparabool, want na haakjes wegwerken staat er −3x²"
      ],
      "antwoord": 2
    },
    {
      "type": "invul",
      "vraag": "Het wegdek van een brug gaat van punt O naar punt P. Met h = −0,002(a − 60)² + 42 bereken je de hoogte h in meters van de boog boven het wegdek, op a meter van O. Hoeveel meter hoog is de boog op 50 meter van O?",
      "antwoord": "41,8",
      "uitleg": "a = 50: h = −0,002 · (50 − 60)² + 42 = −0,002 · (−10)² + 42 = −0,002 · 100 + 42 = −0,2 + 42 = 41,8. Let op: (−10)² is positief."
    },
    {
      "type": "waaronwaar",
      "vraag": "In 2016 had dorp A 3260 inwoners; het aantal groeit exponentieel met groeifactor 1,06. In 2017 had dorp B 3660 inwoners; dat aantal groeit exponentieel met 10% per jaar. Bewering: in 2011 had dorp A meer inwoners dan dorp B.",
      "antwoord": true,
      "uitleg": "Waar. Terugrekenen (delen): A 5 jaar terug: 3260 : 1,06^5 ≈ 2436; B 6 jaar terug: 3660 : 1,1^6 ≈ 2066. Dorp A had er meer."
    },
    {
      "type": "invul",
      "vraag": "Bereken de x-coördinaat van de top van de parabool bij de formule y = 3x² + 6x − 5.",
      "antwoord": "-1",
      "uitleg": "1 Uit x = 0 volgt y = −5. 2 3x² + 6x − 5 = −5 → 3x² + 6x = 0 → x(3x + 6) = 0 → x = 0 of x = −2. 3 De x-coördinaat van de top ligt midden tussen 0 en −2: x = −1. 4 y = 3·(−1)² + 6 · (−1) − 5 = −8. 5 De top is (−1, −8)."
    },
    {
      "type": "invul",
      "vraag": "Substitueer M: x = 3u − 1 in P: y = 5x − 5 en vereenvoudig tot y = …u + …. Welk getal staat er vóór u?",
      "antwoord": "15",
      "uitleg": "Vervang x door (3u − 1), met haakjes: y = 5(3u − 1) − 5 = 15u − 5 − 5 = 15u − 10. Het getal vóór de haakjes keer álle termen, ook het losse getal."
    },
    {
      "type": "mc",
      "vraag": "Gegeven zijn A: 4t − p = 5 en B: 2t + q = 6. Substitueer formule B in formule A en druk p uit in q.",
      "uitleg": "Maak eerst 2t vrij uit B: 2t = 6 − q. Schrijf A als p = 4t − 5. 4t = 2 · 2t = 2(6 − q) = 12 − 2q. Dus p = 12 − 2q − 5 = 7 − 2q.",
      "opties": [
        "p = 7 + 2q",
        "p = 1 − 2q",
        "p = 7 − 2q",
        "p = 17 − 2q"
      ],
      "antwoord": 2
    },
    {
      "type": "invul",
      "vraag": "De lijnen l: y = −2x + 10 en m: y = 5x + 45 snijden elkaar in punt S. Bereken de x-coördinaat van S.",
      "antwoord": "-5",
      "uitleg": "Stel gelijk: −2x + 10 = 5x + 45 → −7x = 35 → x = −5."
    }
  ]
});
