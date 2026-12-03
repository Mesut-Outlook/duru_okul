/* Duru's Wiskunde (HAVO 3) — Herkansing H3 · Gemengd 8 — alle toetsvragen
   Gegenereerd met tools/gen_wiskunde_herkansing_h3_gemengd.py */
DURU.registerExamen({
  "id": "ex-wiskunde-herkansing-h3-17",
  "hoofdstuk": 91,
  "paragraaf": "mix",
  "titel": "Herkansing H3 · Gemengd 8 — alle toetsvragen",
  "vak": "Wiskunde · Herkansing H3",
  "icoon": "🔁",
  "duurMin": 35,
  "vragen": [
    {
      "type": "mc",
      "vraag": "Schrijf de formule y = 2(x − 5)² + 15 zonder haakjes.",
      "uitleg": "(x − 5)² = (x − 5)(x − 5) = x² − 10x + 25 (niet x² + 25!). Keer 2: 2x² − 20x + 50. Daarna + 15: y = 2x² − 20x + 65.",
      "opties": [
        "y = 2x² − 20x + 50",
        "y = 2x² − 20x + 65",
        "y = 2x² − 20x + 80",
        "y = 2x² + 65"
      ],
      "antwoord": 1
    },
    {
      "type": "invul",
      "vraag": "Het wegdek van een brug gaat van punt O naar punt P. Met h = −0,004(a − 80)² + 26 bereken je de hoogte h in meters van de boog boven het wegdek, op a meter van O. Hoeveel meter hoog is de boog op 60 meter van O?",
      "antwoord": "24,4",
      "uitleg": "a = 60: h = −0,004 · (60 − 80)² + 26 = −0,004 · (−20)² + 26 = −0,004 · 400 + 26 = −1,6 + 26 = 24,4. Let op: (−20)² is positief."
    },
    {
      "type": "invul",
      "vraag": "Een bal wordt weggeschoten volgens h = −0,4a² + 1,6a + ½. Hierin is h de hoogte in meters en a de horizontale afstand in meters. Stap 1: vul a = 0 in. Op welke hoogte in meters begint de bal?",
      "antwoord": "0,5",
      "uitleg": "a = 0 invullen: h = −0,4 · 0² + 1,6 · 0 + 0,5 = 0,5. Het getal c is dus de beginhoogte: 0,5 m."
    },
    {
      "type": "invul",
      "vraag": "De formule h = 3,2a − 0,8a² hoort bij de hoogte van een tunnelboog (h in meters, a in meters vanaf de linkermuur). Hoeveel meter hoog is de tunnel in het midden?",
      "antwoord": "3,2",
      "uitleg": "3,2a − 0,8a² = 0 → a(3,2 − 0,8a) = 0 → a = 0 of a = 3,2 / 0,8 = 4. De tunnel is 4 m breed. Midden: a = 2, h = 3,2 · 2 − 0,8 · 2² = 3,2 m."
    },
    {
      "type": "mc",
      "vraag": "Wat zijn de snijpunten van de parabool bij y = ½(x + 9)(x − 9) met de x-as?",
      "uitleg": "Los ½(x + 9)(x − 9) = 0 op: (x + 9) = 0 of (x − 9) = 0, dus x = −9 of x = 9. Let op het teken: bij (x + 9) hoort x = −9.",
      "opties": [
        "(−9, 0) en (9, 0)",
        "(9, 0) en (−9, 0)",
        "(−9, 0) en (−9, 0)",
        "(0, −9) en (0, 9)"
      ],
      "antwoord": 0
    },
    {
      "type": "invul",
      "vraag": "Gegeven is de formule y = (−x + 2)(−2 − 2x) + x². Schrijf de formule zonder haakjes. Welk getal staat dan voor x²?",
      "antwoord": "3",
      "uitleg": "(−x + 2)(−2 − 2x) = 2x² − 2x − 4. Samen met x²: y = 3x² − 2x − 4. Het getal voor x² is 3, dus de grafiek is een dalparabool."
    },
    {
      "type": "invul",
      "vraag": "Schrijf y = −½(x + 1)(x + 7) in de vorm y = ax² + bx + c. Hoe groot is b?",
      "antwoord": "-4",
      "uitleg": "(x + 1)(x + 7) = x² + 8x + 7; keer −0,5 geeft y = −½x² − 4x − 3,5, dus b = −4."
    },
    {
      "type": "mc",
      "vraag": "Het aantal volgers van een vlog is nu 15.000 en neemt elk jaar met 8% af. Welke formule hoort bij het aantal A na t jaar?",
      "uitleg": "Elk jaar een vast percentage: exponentieel met groeifactor 0,92 (92%). A = begin · 0,92ᵗ.",
      "opties": [
        "A = 15.000 · 1,08ᵗ",
        "A = 15.000 · 0,08ᵗ",
        "A = 15.000 · 0,92ᵗ",
        "A = 15.000 − 8t"
      ],
      "antwoord": 2
    },
    {
      "type": "mc",
      "vraag": "Het aantal inwoners van een dorp neemt elk jaar met 3% toe. Wat is de groeifactor per jaar?",
      "uitleg": "+3% → groeifactor 1 + 0,03 = 1,03.",
      "opties": [
        "0,97",
        "1,03",
        "0,03",
        "1,3"
      ],
      "antwoord": 1
    },
    {
      "type": "waaronwaar",
      "vraag": "In 2018 had dorp A 3480 inwoners; het aantal groeit exponentieel met groeifactor 1,04. In 2021 had dorp B 4280 inwoners; dat aantal groeit exponentieel met 6% per jaar. Bewering: in 2012 had dorp A meer inwoners dan dorp B.",
      "antwoord": true,
      "uitleg": "Waar. Terugrekenen (delen): A 6 jaar terug: 3480 : 1,04^6 ≈ 2750; B 9 jaar terug: 4280 : 1,06^9 ≈ 2533. Dorp A had er meer."
    },
    {
      "type": "invul",
      "vraag": "De lijn y = ax + b gaat door de punten (−2, −1) en (6, −25). Bereken het startgetal b.",
      "antwoord": "-7",
      "uitleg": "Eerst a = −24 / 8 = −3. Invullen van (−2, −1): −1 = −3 · (−2) + b, dus −1 = 6 + b en b = −7."
    },
    {
      "type": "mc",
      "vraag": "Lijn l in de figuur gaat onder andere door het punt (2, −4). Welke formule hoort bij lijn l?",
      "uitleg": "Lijn l snijdt de y-as in (0, −1), dus het startgetal is −1. Tussen de stippen (0, −1) en (2, −4): rc = −3 / 2 = −1,5. Dus y = −1,5x − 1.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 284 340\" width=\"284\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"12\"><rect x=\"0\" y=\"0\" width=\"284\" height=\"340\" rx=\"12\" fill=\"#ffffff\"/><defs><clipPath id=\"w1c1248\"><rect x=\"30.0\" y=\"30.0\" width=\"224.0\" height=\"280.0\"/></clipPath></defs><line x1=\"30.0\" y1=\"310.0\" x2=\"30.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"58.0\" y1=\"310.0\" x2=\"58.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"86.0\" y1=\"310.0\" x2=\"86.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"114.0\" y1=\"310.0\" x2=\"114.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"142.0\" y1=\"310.0\" x2=\"142.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"170.0\" y1=\"310.0\" x2=\"170.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"198.0\" y1=\"310.0\" x2=\"198.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"226.0\" y1=\"310.0\" x2=\"226.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"254.0\" y1=\"310.0\" x2=\"254.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"310.0\" x2=\"254.0\" y2=\"310.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"282.0\" x2=\"254.0\" y2=\"282.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"254.0\" x2=\"254.0\" y2=\"254.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"226.0\" x2=\"254.0\" y2=\"226.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"198.0\" x2=\"254.0\" y2=\"198.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"170.0\" x2=\"254.0\" y2=\"170.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"142.0\" x2=\"254.0\" y2=\"142.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"114.0\" x2=\"254.0\" y2=\"114.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"86.0\" x2=\"254.0\" y2=\"86.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"58.0\" x2=\"254.0\" y2=\"58.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"30.0\" x2=\"254.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"30.0\" y1=\"198.0\" x2=\"254.0\" y2=\"198.0\" stroke=\"#222\" stroke-width=\"1.6\"/><line x1=\"58.0\" y1=\"310.0\" x2=\"58.0\" y2=\"30.0\" stroke=\"#222\" stroke-width=\"1.6\"/><text x=\"30.0\" y=\"213.0\" fill=\"#333\" text-anchor=\"middle\">−1</text><text x=\"86.0\" y=\"213.0\" fill=\"#333\" text-anchor=\"middle\">1</text><text x=\"114.0\" y=\"213.0\" fill=\"#333\" text-anchor=\"middle\">2</text><text x=\"142.0\" y=\"213.0\" fill=\"#333\" text-anchor=\"middle\">3</text><text x=\"170.0\" y=\"213.0\" fill=\"#333\" text-anchor=\"middle\">4</text><text x=\"198.0\" y=\"213.0\" fill=\"#333\" text-anchor=\"middle\">5</text><text x=\"226.0\" y=\"213.0\" fill=\"#333\" text-anchor=\"middle\">6</text><text x=\"254.0\" y=\"213.0\" fill=\"#333\" text-anchor=\"middle\">7</text><text x=\"53.0\" y=\"314.0\" fill=\"#333\" text-anchor=\"end\">−4</text><text x=\"53.0\" y=\"286.0\" fill=\"#333\" text-anchor=\"end\">−3</text><text x=\"53.0\" y=\"258.0\" fill=\"#333\" text-anchor=\"end\">−2</text><text x=\"53.0\" y=\"230.0\" fill=\"#333\" text-anchor=\"end\">−1</text><text x=\"53.0\" y=\"174.0\" fill=\"#333\" text-anchor=\"end\">1</text><text x=\"53.0\" y=\"146.0\" fill=\"#333\" text-anchor=\"end\">2</text><text x=\"53.0\" y=\"118.0\" fill=\"#333\" text-anchor=\"end\">3</text><text x=\"53.0\" y=\"90.0\" fill=\"#333\" text-anchor=\"end\">4</text><text x=\"53.0\" y=\"62.0\" fill=\"#333\" text-anchor=\"end\">5</text><text x=\"53.0\" y=\"34.0\" fill=\"#333\" text-anchor=\"end\">6</text><text x=\"53.0\" y=\"213.0\" fill=\"#333\" text-anchor=\"end\" font-style=\"italic\">O</text><text x=\"260.0\" y=\"202.0\" fill=\"#222\" font-style=\"italic\">x</text><text x=\"54.0\" y=\"20.0\" fill=\"#222\" font-style=\"italic\">y</text><line clip-path=\"url(#w1c1248)\" x1=\"2.0\" y1=\"142.0\" x2=\"282.0\" y2=\"562.0\" stroke=\"#c2185b\" stroke-width=\"2.6\"/><text x=\"103.2\" y=\"276.8\" fill=\"#c2185b\" font-weight=\"bold\" font-style=\"italic\" font-size=\"14\">l</text><circle cx=\"58.0\" cy=\"226.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"114.0\" cy=\"310.0\" r=\"3.5\" fill=\"#222\"/></svg>",
      "opties": [
        "y = 1,5x − 1",
        "y = −1,5x + 1",
        "y = −2/3x − 1",
        "y = −1,5x − 1"
      ],
      "antwoord": 3
    },
    {
      "type": "invul",
      "vraag": "Bij een hangbrug hoort de formule h = 0,02a² − 0,6a + 27. Hierin is h de hoogte boven de grond in meters en a de afstand in meters vanaf punt P (a = 0). Hoeveel meter hangt de brug minimaal boven de grond?",
      "antwoord": "22,5",
      "uitleg": "P ligt op hoogte 27. Zelfde hoogte: 0,02a² − 0,6a = 0 → a = 0 of a = 0,6 / 0,02 = 30. Laagste punt in het midden: a = 15, h = 22,5 m."
    },
    {
      "type": "invul",
      "vraag": "Bereken de x-coördinaat van de top van de parabool bij de formule y = −2x² + 16x − 39.",
      "antwoord": "4",
      "uitleg": "1 Uit x = 0 volgt y = −39. 2 −2x² + 16x − 39 = −39 → −2x² + 16x = 0 → x(−2x + 16) = 0 → x = 0 of x = 8. 3 De x-coördinaat van de top ligt midden tussen 0 en 8: x = 4. 4 y = −2·4² + 16 · 4 − 39 = −7. 5 De top is (4, −7)."
    },
    {
      "type": "waaronwaar",
      "vraag": "De parabool bij y = −4x² − 9x + 5 is smaller dan de parabool bij y = −x² + 4x + 5.",
      "antwoord": true,
      "uitleg": "Waar. Kijk naar het getal voor x²: −4 en −1. Hoe verder van 0, hoe smaller. −4 ligt verder van 0 dan −1, dus de eerste parabool is smaller."
    },
    {
      "type": "mc",
      "vraag": "Gegeven zijn de formules y = −2x² + x − 8, y = −4x² + 2, y = −2x² + 3x + 8 en y = ½x² − 3x + 7. Bij welke formule ligt de top van de parabool op de y-as?",
      "uitleg": "Ligt de top op de y-as, dan is b = 0: de formule heeft de vorm y = ax² + c. Dat is y = −4x² + 2.",
      "opties": [
        "y = −4x² + 2",
        "y = −2x² + x − 8",
        "y = −2x² + 3x + 8",
        "y = ½x² − 3x + 7"
      ],
      "antwoord": 0
    },
    {
      "type": "invul",
      "vraag": "Substitueer t = 8x + 17 in y = −4t + 25. Je krijgt y = …x − 43. Welk getal staat er vóór x?",
      "antwoord": "-32",
      "uitleg": "y = −4(8x + 17) + 25. Vóór x: −4 · 8 = −32."
    },
    {
      "type": "mc",
      "vraag": "Substitueer de formule 5a + 5q = 10 in de formule w = 5q + 8 en vereenvoudig. (Herleid eerst de eerste formule naar q = …)",
      "uitleg": "5q = 10 − 5a, dus q = −a + 2. Invullen: w = 5(−a + 2) + 8 = −5a + 18.",
      "opties": [
        "w = 5a + 18",
        "w = −a + 18",
        "w = −5a + 18",
        "w = −5a + 10"
      ],
      "antwoord": 2
    },
    {
      "type": "invul",
      "vraag": "De parabool bij y = 2x² + 12x + 10 heeft als top (−3, −8). Bij x = −6 hoort y = 10. Bij welke andere x-waarde hoort ook y = 10?",
      "antwoord": "0",
      "uitleg": "De parabool is symmetrisch in de lijn x = −3. x = −6 ligt 3 links van de symmetrieas, dus ook 3 rechts: x = 0."
    },
    {
      "type": "invul",
      "vraag": "De parabool bij y = x² + 6x + 17 heeft als top (−3, 8). Bij x = −4 hoort y = 9. Bij welke andere x-waarde hoort ook y = 9?",
      "antwoord": "-2",
      "uitleg": "De parabool is symmetrisch in de lijn x = −3. x = −4 ligt 1 links van de symmetrieas, dus ook 1 rechts: x = −2."
    }
  ]
});
