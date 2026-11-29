/* =========================================================
   Duru's Wiskunde (HAVO 3) — Herkansing H3 · Vraag 3 — Exponentiële groei
   Bron: herkansing-oefenwerk (artifact 4Db4r8E9C15dgs91Lg5Pyv), toetsvraag 3 met andere getallen
   Gegenereerd met tools/gen_wiskunde_herkansing_h3.py
   ========================================================= */
DURU.registerExamen({
  "id": "ex-wiskunde-herkansing-h3-3",
  "hoofdstuk": 91,
  "paragraaf": "3",
  "titel": "Herkansing H3 · Vraag 3 — Exponentiële groei",
  "vak": "Wiskunde · Herkansing H3",
  "icoon": "🔁",
  "duurMin": 20,
  "vragen": [
    {
      "type": "mc",
      "vraag": "Het aantal inwoners van een dorp neemt elk jaar met 9% af. Wat is de groeifactor per jaar?",
      "uitleg": "−9% → groeifactor 1 − 0,09 = 0,91.",
      "opties": [
        "0,91",
        "0,09",
        "1,9",
        "1,09"
      ],
      "antwoord": 0
    },
    {
      "type": "mc",
      "vraag": "Het aantal abonnees van een krant is nu 1200 en neemt elk jaar met 250 toe. Welke formule hoort bij het aantal A na t jaar?",
      "uitleg": "Er gaat elk jaar hetzelfde aantal (250) bij: lineair, A = begin + 250t.",
      "opties": [
        "A = 1200 · 250ᵗ",
        "A = 1200 + 250t",
        "A = 250 + 1200t",
        "A = 1200 · 2,5ᵗ"
      ],
      "antwoord": 1
    },
    {
      "type": "invul",
      "vraag": "Het aantal downloads van een app neemt per uur met 5% af. Om 10.00 uur zijn er 800 downloads. Bereken het aantal downloads om 14.00 uur. Rond af op een geheel getal.",
      "antwoord": "652",
      "uitleg": "Groeifactor 0,95. Na 4 uur: 800 · 0,95⁴ ≈ 651,6 → 652.",
      "tolerantie": 1
    },
    {
      "type": "invul",
      "vraag": "Het aantal muggen verandert exponentieel met groeifactor 1,2 per uur. Om 06.00 uur zijn er 1200 muggen. Hoeveel muggen waren er om 05.00 uur? Rond af op een geheel getal.",
      "antwoord": "1000",
      "uitleg": "Terug in de tijd: delen door de groeifactor. 1200 : 1,2 ≈ 1000,0 → 1000 muggen.",
      "tolerantie": 1
    },
    {
      "type": "invul",
      "vraag": "Het aantal vliegjes in een kas verandert exponentieel met groeifactor 1,1 per uur. Om 08.00 uur zijn er 3000 vliegjes. Hoeveel waren er om 06.00 uur? Rond af op een geheel getal.",
      "antwoord": "2479",
      "uitleg": "Twee uur terug: twee keer delen door 1,1, dus 3000 : 1,1² ≈ 2479,3 → 2479.",
      "tolerantie": 1
    },
    {
      "type": "invul",
      "vraag": "Het aantal verkochte cd's in een stad neemt al jaren met 10% per jaar af. In 2023 waren het er 736. Hoeveel waren het er in 2022? Rond af op een geheel getal.",
      "antwoord": "818",
      "uitleg": "Groeifactor 0,9. Een jaar terug: delen, 736 : 0,9 ≈ 817,8 → 818. (Niet 736 · 1,1!)",
      "tolerantie": 1
    },
    {
      "type": "invul",
      "vraag": "In 2016 had dorp A 1580 inwoners; het aantal groeit exponentieel met groeifactor 1,04. In 2019 had dorp B 2540 inwoners; dat aantal groeit exponentieel met 8% per jaar. Hoeveel inwoners heeft dorp B in 2024 meer dan dorp A? Rond af op een geheel getal.",
      "antwoord": "1570",
      "uitleg": "Tel de jaren per dorp vanaf zijn eigen beginjaar: A 8 jaar, B 5 jaar. Groeifactor B = 1 + 0,08 = 1,08. A: 1580 · 1,04^8 ≈ 2162,3; B: 2540 · 1,08^5 ≈ 3732,1. Verschil ≈ 1570.",
      "tolerantie": 3
    },
    {
      "type": "invul",
      "vraag": "In 2019 had dorp A 3620 inwoners; het aantal groeit exponentieel met groeifactor 1,06. In 2020 had dorp B 4680 inwoners; dat aantal groeit exponentieel met 7% per jaar. Hoeveel inwoners had dorp A in 2015? Rond af op een geheel getal.",
      "antwoord": "2867",
      "uitleg": "2015 ligt 4 jaar vóór 2019: terug in de tijd = delen. 3620 : 1,06^4 ≈ 2867.",
      "tolerantie": 1.5
    },
    {
      "type": "waaronwaar",
      "vraag": "In 2014 had dorp A 2900 inwoners; het aantal groeit exponentieel met groeifactor 1,03. In 2016 had dorp B 3260 inwoners; dat aantal groeit exponentieel met 8% per jaar. Bewering: in 2009 had dorp A meer inwoners dan dorp B.",
      "antwoord": true,
      "uitleg": "Waar. Terugrekenen (delen): A 5 jaar terug: 2900 : 1,03^5 ≈ 2502; B 7 jaar terug: 3260 : 1,08^7 ≈ 1902. Dorp A had er meer."
    },
    {
      "type": "waaronwaar",
      "vraag": "In 2017 had dorp A 1780 inwoners; het aantal groeit exponentieel met groeifactor 1,05. In 2019 had dorp B 2900 inwoners; dat aantal groeit exponentieel met 7% per jaar. Bewering: in 2014 had dorp A meer inwoners dan dorp B.",
      "antwoord": false,
      "uitleg": "Onwaar. Terugrekenen (delen): A 3 jaar terug: 1780 : 1,05^3 ≈ 1538; B 5 jaar terug: 2900 : 1,07^5 ≈ 2068. Dorp B had er meer."
    }
  ]
});
