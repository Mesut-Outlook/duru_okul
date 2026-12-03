/* Duru's Wiskunde (HAVO 3) — Herkansing H3 · Gemengd 9 — alle toetsvragen
   Gegenereerd met tools/gen_wiskunde_herkansing_h3_gemengd.py */
DURU.registerExamen({
  "id": "ex-wiskunde-herkansing-h3-18",
  "hoofdstuk": 91,
  "paragraaf": "mix",
  "titel": "Herkansing H3 · Gemengd 9 — alle toetsvragen",
  "vak": "Wiskunde · Herkansing H3",
  "icoon": "🔁",
  "duurMin": 35,
  "vragen": [
    {
      "type": "waaronwaar",
      "vraag": "De bovenkant van een korf hangt 3 meter hoog. De baan van de bal is h = −¼a² + 1,4a + 2,25, met h de hoogte in meters en a de afstand in meters vanaf de speler. De speler staat 5 meter van de korf. Bewering: op 5 meter afstand is de bal precies 3 meter hoog.",
      "antwoord": true,
      "uitleg": "Waar. a = 5: h = −0,25 · 25 + 1,4 · 5 + 2,25 = −6,25 + 7 + 2,25 = 3. Dat is precies de hoogte van de korf."
    },
    {
      "type": "invul",
      "vraag": "Het wegdek van een brug gaat van punt O naar punt P. Met h = −0,01(a − 60)² + 42 bereken je de hoogte h in meters van de boog boven het wegdek, op a meter van O. Hoeveel meter hoog is de boog op 50 meter van O?",
      "antwoord": "41",
      "uitleg": "a = 50: h = −0,01 · (50 − 60)² + 42 = −0,01 · (−10)² + 42 = −0,01 · 100 + 42 = −1 + 42 = 41. Let op: (−10)² is positief."
    },
    {
      "type": "invul",
      "vraag": "Het wegdek van een brug gaat van punt O naar punt P. Met h = −0,002(a − 60)² + 44 bereken je de hoogte h in meters van de boog boven het wegdek, op a meter van O. Schrijf de formule zonder haakjes: h = …a² + …a + …. Welk getal staat er vóór a?",
      "antwoord": "0,24",
      "uitleg": "(a − 60)² = a² − 120a + 3600. Keer −0,002: −0,002a² + 0,24a − 7,2. Dan + 44: h = −0,002a² + 0,24a + 36,8."
    },
    {
      "type": "invul",
      "vraag": "Bereken de x-coördinaat van de top van de parabool bij y = (x + 3)(x + 1).",
      "antwoord": "-2",
      "uitleg": "(x + 3)(x + 1) = 0 → x = −3 of x = −1: de snijpunten met de x-as zijn (−3, 0) en (−1, 0). De top ligt midden tussen x = −3 en x = −1: x = (−3 + (−1)) / 2 = −2. y = (−2 − (−3))(−2 − (−1)) = −1. Top (−2, −1)."
    },
    {
      "type": "invul",
      "vraag": "Bereken de y-coördinaat van de top van de parabool bij y = −(x − 5)(x + 3).",
      "antwoord": "16",
      "uitleg": "−(x − 5)(x + 3) = 0 → x = 5 of x = −3: de snijpunten met de x-as zijn (5, 0) en (−3, 0). De top ligt midden tussen x = 5 en x = −3: x = (5 + (−3)) / 2 = 1. y = −(1 − 5)(1 − (−3)) = 16. Top (1, 16)."
    },
    {
      "type": "invul",
      "vraag": "Schrijf y = 2(x − 2)(x + 8) in de vorm y = ax² + bx + c. Hoe groot is b?",
      "antwoord": "12",
      "uitleg": "(x − 2)(x + 8) = x² + 6x − 16; keer 2 geeft y = 2x² + 12x − 32, dus b = 12."
    },
    {
      "type": "invul",
      "vraag": "Gegeven is de formule y = (2x + 4)² − 2x². Schrijf de formule zonder haakjes. Welk getal staat dan voor x²?",
      "antwoord": "2",
      "uitleg": "(2x + 4)² = (2x + 4)(2x + 4) = 4x² + 16x + 16. Samen met −2x²: y = 2x² + 16x + 16. Het getal voor x² is 2, dus de grafiek is een dalparabool."
    },
    {
      "type": "mc",
      "vraag": "Het aantal inwoners van een dorp is nu 2500 en neemt elk jaar met 120 af. Welke formule hoort bij het aantal A na t jaar?",
      "uitleg": "Er gaat elk jaar hetzelfde aantal (120) af: lineair, A = begin − 120t.",
      "opties": [
        "A = 2500 · 120ᵗ",
        "A = 2500 · 1,2ᵗ",
        "A = 120 − 2500t",
        "A = 2500 − 120t"
      ],
      "antwoord": 3
    },
    {
      "type": "invul",
      "vraag": "Het aantal downloads van een app neemt per uur met 12% toe. Om 10.00 uur zijn er 3600 downloads. Bereken het aantal downloads om 12.00 uur. Rond af op een geheel getal.",
      "antwoord": "4516",
      "uitleg": "Groeifactor 1,12. Na 2 uur: 3600 · 1,12² ≈ 4515,8 → 4516.",
      "tolerantie": 1
    },
    {
      "type": "invul",
      "vraag": "In 2018 had dorp A 2720 inwoners; het aantal groeit exponentieel met groeifactor 1,02. In 2021 had dorp B 3640 inwoners; dat aantal groeit exponentieel met 8% per jaar. Hoeveel inwoners had dorp A in 2016? Rond af op een geheel getal.",
      "antwoord": "2614",
      "uitleg": "2016 ligt 2 jaar vóór 2018: terug in de tijd = delen. 2720 : 1,02^2 ≈ 2614.",
      "tolerantie": 1.5
    },
    {
      "type": "invul",
      "vraag": "De lijn y = ax + b gaat door de punten (6, 11) en (13, 25). Bereken het startgetal b.",
      "antwoord": "-1",
      "uitleg": "Eerst a = 14 / 7 = 2. Invullen van (6, 11): 11 = 2 · 6 + b, dus 11 = 12 + b en b = −1."
    },
    {
      "type": "mc",
      "vraag": "Lijn p gaat door (0, 4) en lijn q door (0, 7). De lijnen snijden elkaar buiten de figuur. Stel bij beide lijnen een formule op en bereken de coördinaten van het snijpunt.",
      "uitleg": "Lijn p: y = 0,5x + 4. Lijn q: y = 0,25x + 7. Gelijkstellen: 0,5x + 4 = 0,25x + 7 geeft x = 12 en y = 10.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 304 268\" width=\"304\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"12\"><rect x=\"0\" y=\"0\" width=\"304\" height=\"268\" rx=\"12\" fill=\"#ffffff\"/><defs><clipPath id=\"w1c1249\"><rect x=\"40.0\" y=\"30.0\" width=\"234.0\" height=\"208.0\"/></clipPath></defs><line x1=\"40.0\" y1=\"238.0\" x2=\"40.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"66.0\" y1=\"238.0\" x2=\"66.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"92.0\" y1=\"238.0\" x2=\"92.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"118.0\" y1=\"238.0\" x2=\"118.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"144.0\" y1=\"238.0\" x2=\"144.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"170.0\" y1=\"238.0\" x2=\"170.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"196.0\" y1=\"238.0\" x2=\"196.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"222.0\" y1=\"238.0\" x2=\"222.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"248.0\" y1=\"238.0\" x2=\"248.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"274.0\" y1=\"238.0\" x2=\"274.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"238.0\" x2=\"274.0\" y2=\"238.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"212.0\" x2=\"274.0\" y2=\"212.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"186.0\" x2=\"274.0\" y2=\"186.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"160.0\" x2=\"274.0\" y2=\"160.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"134.0\" x2=\"274.0\" y2=\"134.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"108.0\" x2=\"274.0\" y2=\"108.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"82.0\" x2=\"274.0\" y2=\"82.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"56.0\" x2=\"274.0\" y2=\"56.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"30.0\" x2=\"274.0\" y2=\"30.0\" stroke=\"#d6dbe4\" stroke-width=\"1\"/><line x1=\"40.0\" y1=\"212.0\" x2=\"274.0\" y2=\"212.0\" stroke=\"#222\" stroke-width=\"1.6\"/><line x1=\"66.0\" y1=\"238.0\" x2=\"66.0\" y2=\"30.0\" stroke=\"#222\" stroke-width=\"1.6\"/><text x=\"40.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">−1</text><text x=\"92.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">1</text><text x=\"118.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">2</text><text x=\"144.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">3</text><text x=\"170.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">4</text><text x=\"196.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">5</text><text x=\"222.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">6</text><text x=\"248.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">7</text><text x=\"274.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"middle\">8</text><text x=\"61.0\" y=\"242.0\" fill=\"#333\" text-anchor=\"end\">−2</text><text x=\"61.0\" y=\"190.0\" fill=\"#333\" text-anchor=\"end\">2</text><text x=\"61.0\" y=\"164.0\" fill=\"#333\" text-anchor=\"end\">4</text><text x=\"61.0\" y=\"138.0\" fill=\"#333\" text-anchor=\"end\">6</text><text x=\"61.0\" y=\"112.0\" fill=\"#333\" text-anchor=\"end\">8</text><text x=\"61.0\" y=\"86.0\" fill=\"#333\" text-anchor=\"end\">10</text><text x=\"61.0\" y=\"60.0\" fill=\"#333\" text-anchor=\"end\">12</text><text x=\"61.0\" y=\"34.0\" fill=\"#333\" text-anchor=\"end\">14</text><text x=\"61.0\" y=\"227.0\" fill=\"#333\" text-anchor=\"end\" font-style=\"italic\">O</text><text x=\"280.0\" y=\"216.0\" fill=\"#222\" font-style=\"italic\">x</text><text x=\"62.0\" y=\"20.0\" fill=\"#222\" font-style=\"italic\">y</text><line clip-path=\"url(#w1c1249)\" x1=\"14.0\" y1=\"173.0\" x2=\"300.0\" y2=\"101.5\" stroke=\"#c2185b\" stroke-width=\"2.6\"/><text x=\"264.4\" y=\"103.9\" fill=\"#c2185b\" font-weight=\"bold\" font-style=\"italic\" font-size=\"14\">p</text><line clip-path=\"url(#w1c1249)\" x1=\"14.0\" y1=\"127.5\" x2=\"300.0\" y2=\"91.8\" stroke=\"#0d9488\" stroke-width=\"2.6\"/><text x=\"264.4\" y=\"89.0\" fill=\"#0d9488\" font-weight=\"bold\" font-style=\"italic\" font-size=\"14\">q</text><circle cx=\"66.0\" cy=\"160.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"274.0\" cy=\"108.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"66.0\" cy=\"121.0\" r=\"3.5\" fill=\"#222\"/><circle cx=\"274.0\" cy=\"95.0\" r=\"3.5\" fill=\"#222\"/></svg>",
      "opties": [
        "(12, 10)",
        "(10, 12)",
        "(12, 3)",
        "(14, 11)"
      ],
      "antwoord": 0
    },
    {
      "type": "invul",
      "vraag": "Bereken de y-coördinaat van de top van de parabool bij de formule y = −2x² − 8x − 5.",
      "antwoord": "3",
      "uitleg": "1 Uit x = 0 volgt y = −5. 2 −2x² − 8x − 5 = −5 → −2x² − 8x = 0 → x(−2x − 8) = 0 → x = 0 of x = −4. 3 De x-coördinaat van de top ligt midden tussen 0 en −4: x = −2. 4 y = −2·(−2)² − 8 · (−2) − 5 = 3. 5 De top is (−2, 3)."
    },
    {
      "type": "invul",
      "vraag": "De parabool bij y = 2x² + 4x + 10 snijdt de y-as in (0, 10). Er is nog een punt op de parabool met y = 10. Bereken de x-coördinaat van dat punt.",
      "antwoord": "-2",
      "uitleg": "2x² + 4x + 10 = 10 → 2x² + 4x = 0 → x(2x + 4) = 0 → x = 0 of x = −2. Het andere punt is (−2, 10)."
    },
    {
      "type": "waaronwaar",
      "vraag": "De parabool bij y = −3x² + 2x − 1 is smaller dan de parabool bij y = x² − 7x − 7.",
      "antwoord": true,
      "uitleg": "Waar. Kijk naar het getal voor x²: −3 en 1. Hoe verder van 0, hoe smaller. −3 ligt verder van 0 dan 1, dus de eerste parabool is smaller."
    },
    {
      "type": "invul",
      "vraag": "Geef de y-coördinaat van het snijpunt van de parabool bij y = (x + 9)(x + 8) met de y-as.",
      "antwoord": "72",
      "uitleg": "Vul x = 0 in: y = (0 − (−9))(0 − (−8)) = 72. Het snijpunt is (0, 72)."
    },
    {
      "type": "waaronwaar",
      "vraag": "Als je t = 4 − 4p substitueert in h = 5t + 7, krijg je h = −4p + 27.",
      "antwoord": false,
      "uitleg": "Onwaar. h = 5(4 − 4p) + 7 = 20 − 20p + 7, dus h = −20p + 27. Zonder haakjes vergeet je 4p met 5 te vermenigvuldigen."
    },
    {
      "type": "invul",
      "vraag": "Gegeven zijn A: 4t − p = 4 en B: 2t + q = 14. Substitueer B in A en schrijf als p = … + …q. Welk getal staat er vóór q? Let op het teken.",
      "antwoord": "-2",
      "uitleg": "Maak eerst 2t vrij uit B: 2t = 14 − q. Schrijf A als p = 4t − 4. 4t = 2 · 2t = 2(14 − q) = 28 − 2q. Dus p = 28 − 2q − 4 = 24 − 2q."
    },
    {
      "type": "invul",
      "vraag": "Voor de parabool bij y = 3x² + 12x + 15 is de tabel gemaakt rondom de top (−2, 3). Welk getal hoort in de tabel bij x = 0?",
      "antwoord": "15",
      "uitleg": "y = 3·0² + 12 · 0 + 15 = 15.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 250 62\" width=\"250\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"13\"><rect x=\"1\" y=\"1\" width=\"248\" height=\"60\" rx=\"8\" fill=\"#ffffff\" stroke=\"#9aa3b2\"/><rect x=\"1\" y=\"1\" width=\"26\" height=\"30\" fill=\"#fde7ef\"/><text x=\"14.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">x</text><line x1=\"27\" y1=\"1\" x2=\"27\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"44.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">−5</text><line x1=\"61\" y1=\"1\" x2=\"61\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"78.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">−4</text><line x1=\"95\" y1=\"1\" x2=\"95\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"112.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">−3</text><line x1=\"129\" y1=\"1\" x2=\"129\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"146.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">−2</text><line x1=\"163\" y1=\"1\" x2=\"163\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"180.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">−1</text><line x1=\"197\" y1=\"1\" x2=\"197\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"210.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">0</text><line x1=\"223\" y1=\"1\" x2=\"223\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"236.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">1</text><rect x=\"1\" y=\"31\" width=\"26\" height=\"30\" fill=\"#fde7ef\"/><text x=\"14.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">y</text><line x1=\"27\" y1=\"31\" x2=\"27\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"44.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"61\" y1=\"31\" x2=\"61\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"78.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"95\" y1=\"31\" x2=\"95\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"112.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"129\" y1=\"31\" x2=\"129\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"146.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">3</text><line x1=\"163\" y1=\"31\" x2=\"163\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"180.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"197\" y1=\"31\" x2=\"197\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"210.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"223\" y1=\"31\" x2=\"223\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"236.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"1\" y1=\"31\" x2=\"249\" y2=\"31\" stroke=\"#9aa3b2\"/></svg>"
    },
    {
      "type": "invul",
      "vraag": "Voor de parabool bij y = −3x² + 12x − 8 is de tabel gemaakt rondom de top (2, 4). Welk getal hoort in de tabel bij x = 0?",
      "antwoord": "-8",
      "uitleg": "y = −3·0² + 12 · 0 − 8 = −8.",
      "figuur": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 218 62\" width=\"218\" style=\"max-width:100%;height:auto\" font-family=\"sans-serif\" font-size=\"13\"><rect x=\"1\" y=\"1\" width=\"216\" height=\"60\" rx=\"8\" fill=\"#ffffff\" stroke=\"#9aa3b2\"/><rect x=\"1\" y=\"1\" width=\"26\" height=\"30\" fill=\"#fde7ef\"/><text x=\"14.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">x</text><line x1=\"27\" y1=\"1\" x2=\"27\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"44.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">−1</text><line x1=\"61\" y1=\"1\" x2=\"61\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"74.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">0</text><line x1=\"87\" y1=\"1\" x2=\"87\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"100.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">1</text><line x1=\"113\" y1=\"1\" x2=\"113\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"126.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">2</text><line x1=\"139\" y1=\"1\" x2=\"139\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"152.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">3</text><line x1=\"165\" y1=\"1\" x2=\"165\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"178.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">4</text><line x1=\"191\" y1=\"1\" x2=\"191\" y2=\"31\" stroke=\"#9aa3b2\"/><text x=\"204.0\" y=\"21\" text-anchor=\"middle\" fill=\"#222\">5</text><rect x=\"1\" y=\"31\" width=\"26\" height=\"30\" fill=\"#fde7ef\"/><text x=\"14.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\" font-weight=\"bold\">y</text><line x1=\"27\" y1=\"31\" x2=\"27\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"44.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"61\" y1=\"31\" x2=\"61\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"74.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"87\" y1=\"31\" x2=\"87\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"100.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"113\" y1=\"31\" x2=\"113\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"126.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">4</text><line x1=\"139\" y1=\"31\" x2=\"139\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"152.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"165\" y1=\"31\" x2=\"165\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"178.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"191\" y1=\"31\" x2=\"191\" y2=\"61\" stroke=\"#9aa3b2\"/><text x=\"204.0\" y=\"51\" text-anchor=\"middle\" fill=\"#222\">…</text><line x1=\"1\" y1=\"31\" x2=\"217\" y2=\"31\" stroke=\"#9aa3b2\"/></svg>"
    }
  ]
});
