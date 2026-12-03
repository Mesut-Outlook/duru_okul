/* Duru's Wiskunde (HAVO 3) — Herkansing H3 · Gemengd 6 — alle toetsvragen
   Gegenereerd met tools/gen_wiskunde_herkansing_h3_gemengd.py */
DURU.registerExamen({
  "id": "ex-wiskunde-herkansing-h3-15",
  "hoofdstuk": 91,
  "paragraaf": "mix",
  "titel": "Herkansing H3 · Gemengd 6 — alle toetsvragen",
  "vak": "Wiskunde · Herkansing H3",
  "icoon": "🔁",
  "duurMin": 35,
  "vragen": [
    {
      "type": "waaronwaar",
      "vraag": "De bovenkant van een korf hangt 3 meter hoog. De baan van de bal is h = −¼a² + 1,25a + 2, met h de hoogte in meters en a de afstand in meters vanaf de speler. De speler staat 4 meter van de korf. Bewering: op 4 meter afstand is de bal precies 3 meter hoog.",
      "antwoord": true,
      "uitleg": "Waar. a = 4: h = −0,25 · 16 + 1,25 · 4 + 2 = −4 + 5 + 2 = 3. Dat is precies de hoogte van de korf."
    },
    {
      "type": "invul",
      "vraag": "Het wegdek van een brug gaat van punt O naar punt P. Met h = −0,004(a − 40)² + 41 bereken je de hoogte h in meters van de boog boven het wegdek, op a meter van O. Hoeveel meter hoog is de boog op 20 meter van O?",
      "antwoord": "39,4",
      "uitleg": "a = 20: h = −0,004 · (20 − 40)² + 41 = −0,004 · (−20)² + 41 = −0,004 · 400 + 41 = −1,6 + 41 = 39,4. Let op: (−20)² is positief."
    },
    {
      "type": "mc",
      "vraag": "Schrijf de formule y = 3(x − 6)² + 7 zonder haakjes.",
      "uitleg": "(x − 6)² = (x − 6)(x − 6) = x² − 12x + 36 (niet x² + 36!). Keer 3: 3x² − 36x + 108. Daarna + 7: y = 3x² − 36x + 115.",
      "opties": [
        "y = 3x² − 36x + 115",
        "y = 3x² − 36x + 108",
        "y = 3x² − 36x + 129",
        "y = 3x² + 115"
      ],
      "antwoord": 0
    },
    {
      "type": "mc",
      "vraag": "Wat zijn de snijpunten van de parabool bij y = −(x + 7)(x − 5) met de x-as?",
      "uitleg": "Los −(x + 7)(x − 5) = 0 op: (x + 7) = 0 of (x − 5) = 0, dus x = −7 of x = 5. Let op het teken: bij (x + 7) hoort x = −7.",
      "opties": [
        "(7, 0) en (−5, 0)",
        "(0, −7) en (0, 5)",
        "(−7, 0) en (5, 0)",
        "(−7, 0) en (−5, 0)"
      ],
      "antwoord": 2
    },
    {
      "type": "invul",
      "vraag": "Bereken de x-coördinaat van de top van de parabool bij y = −(x + 8)(x − 2).",
      "antwoord": "-3",
      "uitleg": "−(x + 8)(x − 2) = 0 → x = −8 of x = 2: de snijpunten met de x-as zijn (−8, 0) en (2, 0). De top ligt midden tussen x = −8 en x = 2: x = (−8 + 2) / 2 = −3. y = −(−3 − (−8))(−3 − 2) = 25. Top (−3, 25)."
    },
    {
      "type": "invul",
      "vraag": "Schrijf y = −(x − 4)(x + 8) in de vorm y = ax² + bx + c. Hoe groot is b?",
      "antwoord": "-4",
      "uitleg": "(x − 4)(x + 8) = x² + 4x − 32; keer −1 geeft y = −x² − 4x + 32, dus b = −4."
    },
    {
      "type": "invul",
      "vraag": "Gegeven is de formule y = x(6 − 2x) − 6x². Schrijf de formule zonder haakjes. Welk getal staat dan voor x²?",
      "antwoord": "-8",
      "uitleg": "x(6 − 2x) = −2x² + 6x. Samen met −6x²: y = −8x² + 6x. Het getal voor x² is −8, dus de grafiek is een bergparabool."
    },
    {
      "type": "invul",
      "vraag": "Het aantal downloads van een app neemt per uur met 5% af. Om 10.00 uur zijn er 800 downloads. Bereken het aantal downloads om 13.00 uur. Rond af op een geheel getal.",
      "antwoord": "686",
      "uitleg": "Groeifactor 0,95. Na 3 uur: 800 · 0,95³ ≈ 685,9 → 686.",
      "tolerantie": 1
    },
    {
      "type": "invul",
      "vraag": "Het aantal klachten bij een bedrijf in een stad neemt al jaren met 20% per jaar toe. In 2024 waren het er 736. Hoeveel waren het er in 2023? Rond af op een geheel getal.",
      "antwoord": "613",
      "uitleg": "Groeifactor 1,2. Een jaar terug: delen, 736 : 1,2 ≈ 613,3 → 613. (Niet 736 · 0,8!)",
      "tolerantie": 1
    },
    {
      "type": "mc",
      "vraag": "Het aantal volgers van een vlog is nu 800 en neemt elk jaar met 8% toe. Welke formule hoort bij het aantal A na t jaar?",
      "uitleg": "Elk jaar een vast percentage: exponentieel met groeifactor 1,08 (108%). A = begin · 1,08ᵗ.",
      "opties": [
        "A = 800 + 8t",
        "A = 800 · 0,08ᵗ",
        "A = 800 · 1,08ᵗ",
        "A = 800 · 0,92ᵗ"
      ],
      "antwoord": 2
    },
    {
      "type": "invul",
      "vraag": "De lijn y = ax + b gaat door de punten (−1, 7) en (7, −33). Bereken het startgetal b.",
      "antwoord": "2",
      "uitleg": "Eerst a = −40 / 8 = −5. Invullen van (−1, 7): 7 = −5 · (−1) + b, dus 7 = 5 + b en b = 2."
    },
    {
      "type": "invul",
      "vraag": "Bereken de y-coördinaat van het snijpunt van de lijnen y = −5x − 29 en y = 2x + 13.",
      "antwoord": "1",
      "uitleg": "−5x − 29 = 2x + 13 geeft x = −6. Invullen: y = −5 · (−6) − 29 = 1. Controle in de andere formule: 1."
    },
    {
      "type": "mc",
      "vraag": "Wat zijn de coördinaten van de top van de parabool bij y = ½x² + 2x + 9?",
      "uitleg": "1 Uit x = 0 volgt y = 9. 2 ½x² + 2x + 9 = 9 → ½x² + 2x = 0 → x(½x + 2) = 0 → x = 0 of x = −4. 3 De x-coördinaat van de top ligt midden tussen 0 en −4: x = −2. 4 y = ½·(−2)² + 2 · (−2) + 9 = 7. 5 De top is (−2, 7).",
      "opties": [
        "(−2, 7)",
        "(−2, 9)",
        "(−2, 15)",
        "(2, 7)"
      ],
      "antwoord": 0
    },
    {
      "type": "invul",
      "vraag": "Bereken de x-coördinaat van de top van de parabool bij de formule y = 2x² + 4x + 6.",
      "antwoord": "-1",
      "uitleg": "1 Uit x = 0 volgt y = 6. 2 2x² + 4x + 6 = 6 → 2x² + 4x = 0 → x(2x + 4) = 0 → x = 0 of x = −2. 3 De x-coördinaat van de top ligt midden tussen 0 en −2: x = −1. 4 y = 2·(−1)² + 4 · (−1) + 6 = 4. 5 De top is (−1, 4)."
    },
    {
      "type": "invul",
      "vraag": "Geef de y-coördinaat van het snijpunt van de parabool bij y = 2(x + 5)(x − 1) met de y-as.",
      "antwoord": "-10",
      "uitleg": "Vul x = 0 in: y = 2 · (0 − (−5))(0 − 1) = −10. Het snijpunt is (0, −10)."
    },
    {
      "type": "waaronwaar",
      "vraag": "De parabool bij y = 3x² − 2x + 4 is smaller dan de parabool bij y = −½x² − 5x − 1.",
      "antwoord": true,
      "uitleg": "Waar. Kijk naar het getal voor x²: 3 en −½. Hoe verder van 0, hoe smaller. 3 ligt verder van 0 dan −½, dus de eerste parabool is smaller."
    },
    {
      "type": "mc",
      "vraag": "Gegeven zijn A: 4t − p = 1 en B: 2t + q = 17. Substitueer formule B in formule A en druk p uit in q.",
      "uitleg": "Maak eerst 2t vrij uit B: 2t = 17 − q. Schrijf A als p = 4t − 1. 4t = 2 · 2t = 2(17 − q) = 34 − 2q. Dus p = 34 − 2q − 1 = 33 − 2q.",
      "opties": [
        "p = 33 + 2q",
        "p = 33 − 2q",
        "p = 35 − 2q",
        "p = 16 − 2q"
      ],
      "antwoord": 1
    },
    {
      "type": "invul",
      "vraag": "Substitueer t = 3p + 29 in b = 3t − 13. Je krijgt b = …p + 74. Welk getal staat er vóór p?",
      "antwoord": "9",
      "uitleg": "b = 3(3p + 29) − 13. Vóór p: 3 · 3 = 9."
    },
    {
      "type": "invul",
      "vraag": "De parabool bij y = −2x² − 16x − 23 heeft als top (−4, 9). Bij x = −7 hoort y = −9. Bij welke andere x-waarde hoort ook y = −9?",
      "antwoord": "-1",
      "uitleg": "De parabool is symmetrisch in de lijn x = −4. x = −7 ligt 3 links van de symmetrieas, dus ook 3 rechts: x = −1."
    },
    {
      "type": "waaronwaar",
      "vraag": "Bij de formule y = −x² − 2x + 4 hoort het punt (−2, 2).",
      "antwoord": false,
      "uitleg": "Onwaar. x = −2 invullen: y = −(−2)² − 2 · (−2) + 4 = 4."
    }
  ]
});
