/* Duru's Wiskunde (HAVO 3) — Herkansing H3 · Gemengd 1 — alle toetsvragen
   Gegenereerd met tools/gen_wiskunde_herkansing_h3_gemengd.py */
DURU.registerExamen({
  "id": "ex-wiskunde-herkansing-h3-10",
  "hoofdstuk": 91,
  "paragraaf": "mix",
  "titel": "Herkansing H3 · Gemengd 1 — alle toetsvragen",
  "vak": "Wiskunde · Herkansing H3",
  "icoon": "🔁",
  "duurMin": 35,
  "vragen": [
    {
      "type": "waaronwaar",
      "vraag": "De bovenkant van een korf hangt 3 meter hoog. De baan van de bal is h = −½a² + 2,25a + 2, met h de hoogte in meters en a de afstand in meters vanaf de speler. De speler staat 4 meter van de korf. Bewering: op 4 meter afstand is de bal precies 3 meter hoog.",
      "antwoord": true,
      "uitleg": "Waar. a = 4: h = −0,5 · 16 + 2,25 · 4 + 2 = −8 + 9 + 2 = 3. Dat is precies de hoogte van de korf."
    },
    {
      "type": "invul",
      "vraag": "Het wegdek van een brug gaat van punt O naar punt P. Met h = −0,004(a − 30)² + 35 bereken je de hoogte h in meters van de boog boven het wegdek, op a meter van O. Hoeveel meter hoog is de boog op 10 meter van O?",
      "antwoord": "33,4",
      "uitleg": "a = 10: h = −0,004 · (10 − 30)² + 35 = −0,004 · (−20)² + 35 = −0,004 · 400 + 35 = −1,6 + 35 = 33,4. Let op: (−20)² is positief."
    },
    {
      "type": "invul",
      "vraag": "Een hangmat hangt volgens h = 0,25(a − 2)² + 0,6 (h en a in meters, a vanaf de linkerboom, symmetrisch tussen de bomen). Hoeveel meter staan de bomen uit elkaar?",
      "antwoord": "4",
      "uitleg": "Het laagste punt is de top (a = 2): h = 0,6 m = 60 cm. Bij de boom (a = 0): h = 0,25 · 2² + 0,6 = 1,6 m. De andere boom staat even ver aan de andere kant: a = 4 m."
    },
    {
      "type": "invul",
      "vraag": "De formule h = 6a − 0,5a² hoort bij de hoogte van een tunnelboog (h in meters, a in meters vanaf de linkermuur). Hoeveel meter hoog is de tunnel in het midden?",
      "antwoord": "18",
      "uitleg": "6a − 0,5a² = 0 → a(6 − 0,5a) = 0 → a = 0 of a = 6 / 0,5 = 12. De tunnel is 12 m breed. Midden: a = 6, h = 6 · 6 − 0,5 · 6² = 18 m."
    },
    {
      "type": "invul",
      "vraag": "Bereken de x-coördinaat van de top van de parabool bij y = −(x − 2)(x + 2).",
      "antwoord": "0",
      "uitleg": "−(x − 2)(x + 2) = 0 → x = 2 of x = −2: de snijpunten met de x-as zijn (2, 0) en (−2, 0). De top ligt midden tussen x = 2 en x = −2: x = (2 + (−2)) / 2 = 0. y = −(0 − 2)(0 − (−2)) = 4. Top (0, 4)."
    },
    {
      "type": "waaronwaar",
      "vraag": "De grafiek bij de formule y = (8 − x)(8 + x) + 2x² is een bergparabool.",
      "antwoord": false,
      "uitleg": "Onwaar. (8 − x)(8 + x) = −x² + 64. Samen met 2x²: y = x² + 64. Het getal voor x² is 1: een dalparabool."
    },
    {
      "type": "mc",
      "vraag": "Wat voor grafiek hoort bij de formule y = (7 − x)(7 + x) − 3x²?",
      "uitleg": "(7 − x)(7 + x) = −x² + 49. Samen met −3x²: y = −4x² + 49.",
      "opties": [
        "een dalparabool, want na haakjes wegwerken staat er 4x²",
        "een dalparabool, want de formule begint met een plusteken",
        "een bergparabool, want na haakjes wegwerken staat er −4x²",
        "een rechte lijn, want er staan haakjes in de formule"
      ],
      "antwoord": 2
    },
    {
      "type": "invul",
      "vraag": "Het aantal vliegjes in een kas verandert exponentieel met groeifactor 1,1 per uur. Om 08.00 uur zijn er 6000 vliegjes. Hoeveel waren er om 06.00 uur? Rond af op een geheel getal.",
      "antwoord": "4959",
      "uitleg": "Twee uur terug: twee keer delen door 1,1, dus 6000 : 1,1² ≈ 4958,7 → 4959.",
      "tolerantie": 1
    },
    {
      "type": "waaronwaar",
      "vraag": "In 2019 had dorp A 4080 inwoners; het aantal groeit exponentieel met groeifactor 1,05. In 2022 had dorp B 4840 inwoners; dat aantal groeit exponentieel met 10% per jaar. Bewering: in 2016 had dorp B meer inwoners dan dorp A.",
      "antwoord": false,
      "uitleg": "Onwaar. Terugrekenen (delen): A 3 jaar terug: 4080 : 1,05^3 ≈ 3524; B 6 jaar terug: 4840 : 1,1^6 ≈ 2732. Dorp A had er meer."
    },
    {
      "type": "invul",
      "vraag": "In 2018 had dorp A 2100 inwoners; het aantal groeit exponentieel met groeifactor 1,02. In 2020 had dorp B 2820 inwoners; dat aantal groeit exponentieel met 8% per jaar. Hoeveel inwoners heeft dorp B in 2028 meer dan dorp A? Rond af op een geheel getal.",
      "antwoord": "2660",
      "uitleg": "Tel de jaren per dorp vanaf zijn eigen beginjaar: A 10 jaar, B 8 jaar. Groeifactor B = 1 + 0,08 = 1,08. A: 2100 · 1,02^10 ≈ 2559,9; B: 2820 · 1,08^8 ≈ 5219,6. Verschil ≈ 2660.",
      "tolerantie": 3
    },
    {
      "type": "invul",
      "vraag": "De lijn y = ax + b gaat door de punten (−6, 4) en (−4, 5). Bereken het startgetal b.",
      "antwoord": "7",
      "uitleg": "Eerst a = 1 / 2 = 0,5. Invullen van (−6, 4): 4 = 0,5 · (−6) + b, dus 4 = −3 + b en b = 7."
    },
    {
      "type": "invul",
      "vraag": "Bereken de y-coördinaat van het snijpunt van de lijnen y = 3x − 1 en y = 7x − 25.",
      "antwoord": "17",
      "uitleg": "3x − 1 = 7x − 25 geeft x = 6. Invullen: y = 3 · 6 − 1 = 17. Controle in de andere formule: 17."
    },
    {
      "type": "invul",
      "vraag": "Bereken de y-coördinaat van de top van de parabool bij de formule y = x² − 4x − 4.",
      "antwoord": "-8",
      "uitleg": "1 Uit x = 0 volgt y = −4. 2 x² − 4x − 4 = −4 → x² − 4x = 0 → x(x − 4) = 0 → x = 0 of x = 4. 3 De x-coördinaat van de top ligt midden tussen 0 en 4: x = 2. 4 y = 2² − 4 · 2 − 4 = −8. 5 De top is (2, −8)."
    },
    {
      "type": "invul",
      "vraag": "Bereken de x-coördinaat van de top van de parabool bij de formule y = ½x² − 2x + 6.",
      "antwoord": "2",
      "uitleg": "1 Uit x = 0 volgt y = 6. 2 ½x² − 2x + 6 = 6 → ½x² − 2x = 0 → x(½x − 2) = 0 → x = 0 of x = 4. 3 De x-coördinaat van de top ligt midden tussen 0 en 4: x = 2. 4 y = ½·2² − 2 · 2 + 6 = 4. 5 De top is (2, 4)."
    },
    {
      "type": "waaronwaar",
      "vraag": "Uit de formule y = −½x² − 7x − 8 volgt dat de grafiek een dalparabool is.",
      "antwoord": false,
      "uitleg": "Onwaar. a = −½ is negatief → bergparabool."
    },
    {
      "type": "invul",
      "vraag": "Geef de y-coördinaat van het snijpunt van de parabool bij y = (x + 6)(x + 4) met de y-as.",
      "antwoord": "24",
      "uitleg": "Vul x = 0 in: y = (0 − (−6))(0 − (−4)) = 24. Het snijpunt is (0, 24)."
    },
    {
      "type": "mc",
      "vraag": "Gegeven zijn A: 12t − p = 7 en B: 4t + q = 16. Substitueer formule B in formule A en druk p uit in q.",
      "uitleg": "Maak eerst 4t vrij uit B: 4t = 16 − q. Schrijf A als p = 12t − 7. 12t = 3 · 4t = 3(16 − q) = 48 − 3q. Dus p = 48 − 3q − 7 = 41 − 3q.",
      "opties": [
        "p = 41 + 3q",
        "p = 9 − 3q",
        "p = 55 − 3q",
        "p = 41 − 3q"
      ],
      "antwoord": 3
    },
    {
      "type": "mc",
      "vraag": "Gegeven zijn de formules A: w = 11s + 9 en B: s = −3r + 15. Substitueer formule B in formule A en vereenvoudig het resultaat.",
      "uitleg": "w = 11(−3r + 15) + 9 = −33r + 165 + 9, dus w = −33r + 174. Let op de haakjes: alles binnen de haakjes wordt met 11 vermenigvuldigd.",
      "opties": [
        "w = 8r + 24",
        "w = −33r + 174",
        "w = −33r + 156",
        "w = −33r + 24"
      ],
      "antwoord": 1
    },
    {
      "type": "invul",
      "vraag": "De parabool bij y = −x² − 6x − 6 heeft als top (−3, 3). Bij x = −4 hoort y = 2. Bij welke andere x-waarde hoort ook y = 2?",
      "antwoord": "-2",
      "uitleg": "De parabool is symmetrisch in de lijn x = −3. x = −4 ligt 1 links van de symmetrieas, dus ook 1 rechts: x = −2."
    },
    {
      "type": "waaronwaar",
      "vraag": "Bij de formule y = 3x² + 12x + 15 hoort het punt (−4, 19).",
      "antwoord": false,
      "uitleg": "Onwaar. x = −4 invullen: y = 3·(−4)² + 12 · (−4) + 15 = 15."
    }
  ]
});
