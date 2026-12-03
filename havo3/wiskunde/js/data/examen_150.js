/* Duru's Wiskunde (HAVO 3) — Herkansing H3 · Gemengd 10 — alle toetsvragen
   Gegenereerd met tools/gen_wiskunde_herkansing_h3_gemengd.py */
DURU.registerExamen({
  "id": "ex-wiskunde-herkansing-h3-19",
  "hoofdstuk": 91,
  "paragraaf": "mix",
  "titel": "Herkansing H3 · Gemengd 10 — alle toetsvragen",
  "vak": "Wiskunde · Herkansing H3",
  "icoon": "🔁",
  "duurMin": 35,
  "vragen": [
    {
      "type": "invul",
      "vraag": "Het wegdek van een brug gaat van punt O naar punt P. Met h = −0,002(a − 30)² + 45 bereken je de hoogte h in meters van de boog boven het wegdek, op a meter van O. De boog is boven P even hoog als boven O. Bereken OP in meters.",
      "antwoord": "60",
      "uitleg": "De top ligt bij a = 30 (dan is het kwadraat 0). O ligt 30 m links van de top, P even hoog dus 30 m rechts: OP = 2 · 30 = 60 m."
    },
    {
      "type": "invul",
      "vraag": "Het wegdek van een brug gaat van punt O naar punt P. Met h = −0,01(a − 60)² + 38 bereken je de hoogte h in meters van de boog boven het wegdek, op a meter van O. Hoeveel meter hoog is de boog op 30 meter van O?",
      "antwoord": "29",
      "uitleg": "a = 30: h = −0,01 · (30 − 60)² + 38 = −0,01 · (−30)² + 38 = −0,01 · 900 + 38 = −9 + 38 = 29. Let op: (−30)² is positief."
    },
    {
      "type": "invul",
      "vraag": "Het wegdek van een brug gaat van punt O naar punt P. Met h = −0,005(a − 50)² + 26 bereken je de hoogte h in meters van de boog boven het wegdek, op a meter van O. Hoeveel meter is de boog op zijn hoogste punt?",
      "antwoord": "26",
      "uitleg": "Het hoogste punt is de top: bij a = 50 is (a − 50)² = 0, dus h = 26 m."
    },
    {
      "type": "mc",
      "vraag": "Wat zijn de snijpunten van de parabool bij y = −(x + 4)(x + 6) met de x-as?",
      "uitleg": "Los −(x + 4)(x + 6) = 0 op: (x + 4) = 0 of (x + 6) = 0, dus x = −4 of x = −6. Let op het teken: bij (x + 4) hoort x = −4.",
      "opties": [
        "(0, −6) en (0, −4)",
        "(6, 0) en (4, 0)",
        "(−6, 0) en (4, 0)",
        "(−6, 0) en (−4, 0)"
      ],
      "antwoord": 3
    },
    {
      "type": "mc",
      "vraag": "Wat zijn de snijpunten van de parabool bij y = 2(x + 3)(x + 7) met de x-as?",
      "uitleg": "Los 2(x + 3)(x + 7) = 0 op: (x + 3) = 0 of (x + 7) = 0, dus x = −3 of x = −7. Let op het teken: bij (x + 3) hoort x = −3.",
      "opties": [
        "(0, −7) en (0, −3)",
        "(−7, 0) en (−3, 0)",
        "(7, 0) en (3, 0)",
        "(−7, 0) en (3, 0)"
      ],
      "antwoord": 1
    },
    {
      "type": "mc",
      "vraag": "Schrijf de formule y = −(x − 3)(x − 1) zonder haakjes.",
      "uitleg": "Eerst (x − 3)(x − 1) = x² − 4x + 3. Dan elke term keer −1: y = −x² + 4x − 3.",
      "opties": [
        "y = −x² − 4x + 3",
        "y = −x² + 4x + 3",
        "y = −x² + 4x − 3",
        "y = −x² − 4x − 3"
      ],
      "antwoord": 2
    },
    {
      "type": "waaronwaar",
      "vraag": "De grafiek bij de formule y = (2x − 2)(2 − x) − 3x² is een dalparabool.",
      "antwoord": false,
      "uitleg": "Onwaar. (2x − 2)(2 − x) = −2x² + 6x − 4. Samen met −3x²: y = −5x² + 6x − 4. Het getal voor x² is −5: een bergparabool."
    },
    {
      "type": "invul",
      "vraag": "Het aantal downloads van een app neemt per uur met 12% af. Om 10.00 uur zijn er 2000 downloads. Bereken het aantal downloads om 12.00 uur. Rond af op een geheel getal.",
      "antwoord": "1549",
      "uitleg": "Groeifactor 0,88. Na 2 uur: 2000 · 0,88² ≈ 1548,8 → 1549.",
      "tolerantie": 1
    },
    {
      "type": "invul",
      "vraag": "Het aantal muggen verandert exponentieel met groeifactor 0,9 per uur. Om 04.00 uur zijn er 960 muggen. Hoeveel muggen waren er om 03.00 uur? Rond af op een geheel getal.",
      "antwoord": "1067",
      "uitleg": "Terug in de tijd: delen door de groeifactor. 960 : 0,9 ≈ 1066,7 → 1067 muggen.",
      "tolerantie": 1
    },
    {
      "type": "waaronwaar",
      "vraag": "In 2018 had dorp A 2340 inwoners; het aantal groeit exponentieel met groeifactor 1,04. In 2019 had dorp B 3200 inwoners; dat aantal groeit exponentieel met 6% per jaar. Bewering: in 2012 had dorp A meer inwoners dan dorp B.",
      "antwoord": false,
      "uitleg": "Onwaar. Terugrekenen (delen): A 6 jaar terug: 2340 : 1,04^6 ≈ 1849; B 7 jaar terug: 3200 : 1,06^7 ≈ 2128. Dorp B had er meer."
    },
    {
      "type": "mc",
      "vraag": "Lijn l in de figuur gaat onder andere door het punt (1, −4). Welke formule hoort bij lijn l?",
      "uitleg": "Lijn l snijdt de y-as in (0, −3), dus het startgetal is −3. Tussen de stippen (−1, −2) en (1, −4): rc = −2 / 2 = −1. Dus y = −x − 3.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 284 340\" width=\"284\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"12\"><rect x=\"0\" y=\"0\" width=\"284\" height=\"340\" rx=\"12\" fill=\"#ffffff\"/><defs><clipPath id=\"w1c1651\"><rect x=\"30.0\" y=\"30.0\" width=\"224.0\" height=\"280.0\"/></clipPath></defs><line x1=\"30.0\" y1=\"310.0\" x2=\"30.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"58.0\" y1=\"310.0\" x2=\"58.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"86.0\" y1=\"310.0\" x2=\"86.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"114.0\" y1=\"310.0\" x2=\"114.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"142.0\" y1=\"310.0\" x2=\"142.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"170.0\" y1=\"310.0\" x2=\"170.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"198.0\" y1=\"310.0\" x2=\"198.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"226.0\" y1=\"310.0\" x2=\"226.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"254.0\" y1=\"310.0\" x2=\"254.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"310.0\" x2=\"254.0\" y2=\"310.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"282.0\" x2=\"254.0\" y2=\"282.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"254.0\" x2=\"254.0\" y2=\"254.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"226.0\" x2=\"254.0\" y2=\"226.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"198.0\" x2=\"254.0\" y2=\"198.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"170.0\" x2=\"254.0\" y2=\"170.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"142.0\" x2=\"254.0\" y2=\"142.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"114.0\" x2=\"254.0\" y2=\"114.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"86.0\" x2=\"254.0\" y2=\"86.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"58.0\" x2=\"254.0\" y2=\"58.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"30.0\" x2=\"254.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"198.0\" x2=\"254.0\" y2=\"198.0\" stroke=\"#222\" stroke-width=\"1.6\"/><line x1=\"58.0\" y1=\"310.0\" x2=\"58.0\" y2=\"30.0\" stroke=\"#222\" stroke-width=\"1.6\"/><text x=\"30.0\" y=\"213.0\" fill=\"#333\" text-anchor=\"middle\">−1</text><text x=\"86.0\" y=\"213.0\" fill=\"#333\" text-anchor=\"middle\">1</text><text x=\"114.0\" y=\"213.0\" fill=\"#333\" text-anchor=\"middle\">2</text><text x=\"142.0\" y=\"213.0\" fill=\"#333\" text-anchor=\"middle\">3</text><text x=\"170.0\" y=\"213.0\" fill=\"#333\" text-anchor=\"middle\">4</text><text x=\"198.0\" y=\"213.0\" fill=\"#333\" text-anchor=\"middle\">5</text><text x=\"226.0\" y=\"213.0\" fill=\"#333\" text-anchor=\"middle\">6</text><text x=\"254.0\" y=\"213.0\" fill=\"#333\" text-anchor=\"middle\">7</text><text x=\"53.0\" y=\"314.0\" fill=\"#333\" text-anchor=\"end\">−4</text><text x=\"53.0\" y=\"286.0\" fill=\"#333\" text-anchor=\"end\">−3</text><text x=\"53.0\" y=\"258.0\" fill=\"#333\" text-anchor=\"end\">−2</text><text x=\"53.0\" y=\"230.0\" fill=\"#333\" text-anchor=\"end\">−1</text><text x=\"53.0\" y=\"174.0\" fill=\"#333\" text-anchor=\"end\">1</text><text x=\"53.0\" y=\"146.0\" fill=\"#333\" text-anchor=\"end\">2</text><text x=\"53.0\" y=\"118.0\" fill=\"#333\" text-anchor=\"end\">3</text><text x=\"53.0\" y=\"90.0\" fill=\"#333\" text-anchor=\"end\">4</text><text x=\"53.0\" y=\"62.0\" fill=\"#333\" text-anchor=\"end\">5</text><text x=\"53.0\" y=\"34.0\" fill=\"#333\" text-anchor=\"end\">6</text><text x=\"53.0\" y=\"213.0\" fill=\"#333\" text-anchor=\"end\" font-style=\"italic\">O</text><text x=\"260.0\" y=\"202.0\" fill=\"#222\" font-style=\"italic\">x</text><text x=\"54.0\" y=\"20.0\" fill=\"#222\" font-style=\"italic\">y</text><line clip-path=\"url(#w1c1651)\" x1=\"2.0\" y1=\"226.0\" x2=\"282.0\" y2=\"506.0\" stroke=\"#c2185b\" stroke-width=\"2.6\"/><text x=\"61.2\" y=\"271.2\" fill=\"#c2185b\" font-weight=\"bold\" font-style=\"italic\" font-size=\"14\">l</text><circle cx=\"30.0\" cy=\"254.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"86.0\" cy=\"310.0\" r=\"3.5\" fill=\"#222\"/></svg>",
      "opties": [
        "y = x − 3",
        "y = −x − 3",
        "y = −x + 3",
        "y = −x − 2"
      ],
      "antwoord": 1
    },
    {
      "type": "invul",
      "vraag": "De lijnen l: y = 7x + 63 en m: y = −4x + 8 snijden elkaar in punt S. Bereken de x-coördinaat van S.",
      "antwoord": "-5",
      "uitleg": "Stel gelijk: 7x + 63 = −4x + 8 → 11x = −55 → x = −5."
    },
    {
      "type": "invul",
      "vraag": "De parabool bij y = −2x² + 20x − 44 snijdt de y-as in (0, −44). Er is nog een punt op de parabool met y = −44. Bereken de x-coördinaat van dat punt.",
      "antwoord": "10",
      "uitleg": "−2x² + 20x − 44 = −44 → −2x² + 20x = 0 → x(−2x + 20) = 0 → x = 0 of x = 10. Het andere punt is (10, −44)."
    },
    {
      "type": "invul",
      "vraag": "Bereken de x-coördinaat van de top van de parabool bij de formule y = 2x² − 20x + 43.",
      "antwoord": "5",
      "uitleg": "1 Uit x = 0 volgt y = 43. 2 2x² − 20x + 43 = 43 → 2x² − 20x = 0 → x(2x − 20) = 0 → x = 0 of x = 10. 3 De x-coördinaat van de top ligt midden tussen 0 en 10: x = 5. 4 y = 2·5² − 20 · 5 + 43 = −7. 5 De top is (5, −7)."
    },
    {
      "type": "waaronwaar",
      "vraag": "De parabool bij y = 4x² + 4x + 3 is smaller dan de parabool bij y = 2x² − 5x − 6.",
      "antwoord": true,
      "uitleg": "Waar. Kijk naar het getal voor x²: 4 en 2. Hoe verder van 0, hoe smaller. 4 ligt verder van 0 dan 2, dus de eerste parabool is smaller."
    },
    {
      "type": "mc",
      "vraag": "In de figuur zie je een parabool met top (2, 3). Welke formule hoort bij deze parabool?",
      "uitleg": "1 Uit x = 0 volgt y = −1. 2 −x² + 4x − 1 = −1 → −x² + 4x = 0 → x(−x + 4) = 0 → x = 0 of x = 4. 3 De x-coördinaat van de top ligt midden tussen 0 en 4: x = 2. 4 y = −2² + 4 · 2 − 1 = 3. 5 De top is (2, 3). Bij de andere formules ligt de top ergens anders of is het een dalparabool.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 378 252\" width=\"378\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"12\"><rect x=\"0\" y=\"0\" width=\"378\" height=\"252\" rx=\"12\" fill=\"#ffffff\"/><defs><clipPath id=\"w1c1652\"><rect x=\"40.0\" y=\"30.0\" width=\"288.0\" height=\"192.0\"/></clipPath></defs><line x1=\"40.0\" y1=\"222.0\" x2=\"40.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"64.0\" y1=\"222.0\" x2=\"64.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"88.0\" y1=\"222.0\" x2=\"88.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"112.0\" y1=\"222.0\" x2=\"112.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"136.0\" y1=\"222.0\" x2=\"136.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"160.0\" y1=\"222.0\" x2=\"160.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"184.0\" y1=\"222.0\" x2=\"184.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"208.0\" y1=\"222.0\" x2=\"208.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"232.0\" y1=\"222.0\" x2=\"232.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"256.0\" y1=\"222.0\" x2=\"256.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"280.0\" y1=\"222.0\" x2=\"280.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"304.0\" y1=\"222.0\" x2=\"304.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"328.0\" y1=\"222.0\" x2=\"328.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"222.0\" x2=\"328.0\" y2=\"222.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"198.0\" x2=\"328.0\" y2=\"198.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"174.0\" x2=\"328.0\" y2=\"174.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"150.0\" x2=\"328.0\" y2=\"150.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"126.0\" x2=\"328.0\" y2=\"126.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"102.0\" x2=\"328.0\" y2=\"102.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"78.0\" x2=\"328.0\" y2=\"78.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"54.0\" x2=\"328.0\" y2=\"54.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"30.0\" x2=\"328.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"126.0\" x2=\"328.0\" y2=\"126.0\" stroke=\"#222\" stroke-width=\"1.6\"/><line x1=\"184.0\" y1=\"222.0\" x2=\"184.0\" y2=\"30.0\" stroke=\"#222\" stroke-width=\"1.6\"/><text x=\"40.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−6</text><text x=\"64.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−5</text><text x=\"88.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−4</text><text x=\"112.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−3</text><text x=\"136.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−2</text><text x=\"160.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">−1</text><text x=\"208.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">1</text><text x=\"232.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">2</text><text x=\"256.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">3</text><text x=\"280.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">4</text><text x=\"304.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">5</text><text x=\"328.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"middle\">6</text><text x=\"179.0\" y=\"226.0\" fill=\"#333\" text-anchor=\"end\">−8</text><text x=\"179.0\" y=\"202.0\" fill=\"#333\" text-anchor=\"end\">−6</text><text x=\"179.0\" y=\"178.0\" fill=\"#333\" text-anchor=\"end\">−4</text><text x=\"179.0\" y=\"154.0\" fill=\"#333\" text-anchor=\"end\">−2</text><text x=\"179.0\" y=\"106.0\" fill=\"#333\" text-anchor=\"end\">2</text><text x=\"179.0\" y=\"82.0\" fill=\"#333\" text-anchor=\"end\">4</text><text x=\"179.0\" y=\"58.0\" fill=\"#333\" text-anchor=\"end\">6</text><text x=\"179.0\" y=\"34.0\" fill=\"#333\" text-anchor=\"end\">8</text><text x=\"179.0\" y=\"141.0\" fill=\"#333\" text-anchor=\"end\" font-style=\"italic\">O</text><text x=\"334.0\" y=\"130.0\" fill=\"#222\" font-style=\"italic\">x</text><text x=\"180.0\" y=\"20.0\" fill=\"#222\" font-style=\"italic\">y</text><polyline clip-path=\"url(#w1c1652)\" points=\"40.0,858.0 43.6,829.5 47.2,801.5 50.8,774.0 54.4,747.1 58.0,720.8 61.6,694.9 65.2,669.6 68.8,644.9 72.4,620.7 76.0,597.0 79.6,573.9 83.2,551.3 86.8,529.2 90.4,507.7 94.0,486.8 97.6,466.3 101.2,446.4 104.8,427.1 108.4,408.3 112.0,390.0 115.6,372.3 119.2,355.1 122.8,338.4 126.4,322.3 130.0,306.8 133.6,291.7 137.2,277.2 140.8,263.3 144.4,249.9 148.0,237.0 151.6,224.7 155.2,212.9 158.8,201.6 162.4,190.9 166.0,180.8 169.6,171.1 173.2,162.0 176.8,153.5 180.4,145.5 184.0,138.0 187.6,131.1 191.2,124.7 194.8,118.8 198.4,113.5 202.0,108.8 205.6,104.5 209.2,100.8 212.8,97.7 216.4,95.1 220.0,93.0 223.6,91.5 227.2,90.5 230.8,90.0 234.4,90.1 238.0,90.8 241.6,91.9 245.2,93.6 248.8,95.9 252.4,98.7 256.0,102.0 259.6,105.9 263.2,110.3 266.8,115.2 270.4,120.7 274.0,126.8 277.6,133.3 281.2,140.4 284.8,148.1 288.4,156.3 292.0,165.0 295.6,174.3 299.2,184.1 302.8,194.4 306.4,205.3 310.0,216.8 313.6,228.7 317.2,241.2 320.8,254.3 324.4,267.9 328.0,282.0\" fill=\"none\" stroke=\"#c2185b\" stroke-width=\"2.6\"/><circle cx=\"232.0\" cy=\"90.0\" r=\"3.5\" fill=\"#222\"/><text x=\"238.0\" y=\"84.0\" fill=\"#222\" font-size=\"11\">(2, 3)</text></svg>",
      "opties": [
        "y = −x² + 4x − 1",
        "y = −x² − 4x − 1",
        "y = x² − 4x + 1",
        "y = −x² + 4x + 1"
      ],
      "antwoord": 0
    },
    {
      "type": "mc",
      "vraag": "Gegeven zijn de formules A: N = −5a − 3 en B: a = −5q + 32. Substitueer formule B in formule A en vereenvoudig het resultaat.",
      "uitleg": "N = −5(−5q + 32) − 3 = 25q − 160 − 3, dus N = 25q − 163. Let op de haakjes: alles binnen de haakjes wordt met −5 vermenigvuldigd.",
      "opties": [
        "N = 25q − 157",
        "N = −10q + 29",
        "N = 25q + 29",
        "N = 25q − 163"
      ],
      "antwoord": 3
    },
    {
      "type": "invul",
      "vraag": "Substitueer M: n = 4p − 1 in P: K = 5n + 2 en vereenvoudig tot K = …p + …. Welk getal staat er los (zonder p)?",
      "antwoord": "-3",
      "uitleg": "Vervang n door (4p − 1), met haakjes: K = 5(4p − 1) + 2 = 20p − 5 + 2 = 20p − 3. Het getal vóór de haakjes keer álle termen, ook het losse getal."
    },
    {
      "type": "invul",
      "vraag": "Voor de parabool bij y = −2x² + 16x − 26 is de tabel gemaakt rondom de top (4, 6). Welk getal hoort in de tabel bij x = 3?",
      "antwoord": "4",
      "uitleg": "y = −2·3² + 16 · 3 − 26 = 4.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 210 62\" width=\"210\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"13\"><rect x=\"1\" y=\"1\" width=\"208\" height=\"60\" rx=\"8\" fill=\"#ffffff\" stroke=\"#9aa3b2\"/><rect x=\"1\" y=\"1\" width=\"26\" height=\"30\" fill=\"#fde7ef\"/><text x=\"14.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">x</text><line x1=\"27\" y1=\"1\" x2=\"27\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"40.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">1</text><line x1=\"53\" y1=\"1\" x2=\"53\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"66.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">2</text><line x1=\"79\" y1=\"1\" x2=\"79\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"92.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">3</text><line x1=\"105\" y1=\"1\" x2=\"105\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"118.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">4</text><line x1=\"131\" y1=\"1\" x2=\"131\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"144.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">5</text><line x1=\"157\" y1=\"1\" x2=\"157\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"170.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">6</text><line x1=\"183\" y1=\"1\" x2=\"183\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"196.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">7</text><rect x=\"1\" y=\"31\" width=\"26\" height=\"30\" fill=\"#fde7ef\"/><text x=\"14.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">y</text><line x1=\"27\" y1=\"31\" x2=\"27\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"40.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"53\" y1=\"31\" x2=\"53\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"66.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"79\" y1=\"31\" x2=\"79\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"92.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"105\" y1=\"31\" x2=\"105\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"118.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">6</text><line x1=\"131\" y1=\"31\" x2=\"131\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"144.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"157\" y1=\"31\" x2=\"157\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"170.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"183\" y1=\"31\" x2=\"183\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"196.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"1\" y1=\"31\" x2=\"209\" y2=\"31\" stroke=\"#9aa3b2\"/></svg>"
    },
    {
      "type": "invul",
      "vraag": "Voor de parabool bij y = 3x² + 18x + 33 is de tabel gemaakt rondom de top (−3, 6). Welk getal hoort in de tabel bij x = −6?",
      "antwoord": "33",
      "uitleg": "y = 3·(−6)² + 18 · (−6) + 33 = 33.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 258 62\" width=\"258\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"13\"><rect x=\"1\" y=\"1\" width=\"256\" height=\"60\" rx=\"8\" fill=\"#ffffff\" stroke=\"#9aa3b2\"/><rect x=\"1\" y=\"1\" width=\"26\" height=\"30\" fill=\"#fde7ef\"/><text x=\"14.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">x</text><line x1=\"27\" y1=\"1\" x2=\"27\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"44.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">−6</text><line x1=\"61\" y1=\"1\" x2=\"61\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"78.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">−5</text><line x1=\"95\" y1=\"1\" x2=\"95\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"112.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">−4</text><line x1=\"129\" y1=\"1\" x2=\"129\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"146.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">−3</text><line x1=\"163\" y1=\"1\" x2=\"163\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"180.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">−2</text><line x1=\"197\" y1=\"1\" x2=\"197\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"214.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">−1</text><line x1=\"231\" y1=\"1\" x2=\"231\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"244.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">0</text><rect x=\"1\" y=\"31\" width=\"26\" height=\"30\" fill=\"#fde7ef\"/><text x=\"14.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">y</text><line x1=\"27\" y1=\"31\" x2=\"27\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"44.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"61\" y1=\"31\" x2=\"61\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"78.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"95\" y1=\"31\" x2=\"95\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"112.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"129\" y1=\"31\" x2=\"129\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"146.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">6</text><line x1=\"163\" y1=\"31\" x2=\"163\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"180.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"197\" y1=\"31\" x2=\"197\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"214.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"231\" y1=\"31\" x2=\"231\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"244.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"1\" y1=\"31\" x2=\"257\" y2=\"31\" stroke=\"#9aa3b2\"/></svg>"
    }
  ]
});
