#!/usr/bin/env python3
"""Natuurkunde HAVO 3 · H8 Krachten gebruiken — §8.1 Hefbomen + §8.2 Rekenen aan hefbomen (Opus, 2026-12-05).

Verzoek gebruiker: per paragraaf 10 toetsen. Bron: kitap OCR inbox/2026-2027/natuurkunde/natuurkunde_h08_krachten-gebruiken.ocr.txt
(p. 238–247). Alleen kitap-terminologie: draaipunt, arm, werklijn, aangrijpingspunt, spierkracht/werkkracht,
"kleinste kracht hoort bij grootste arm", hefboomwet (F·r)linksom = (F·r)rechtsom, evenwicht, contragewicht,
zwaartepunt, Fz = m·g (g = 9,81 N/kg), krachtenschaal. GEEN 'moment', 'Nm', 'dubbelzijdig/enkelzijdig' (niet in kitap).
Zwakte (examen_21): wip-evenwicht leeg → §8.2 hefboomwet in kleine stappen (stap 1: F·r bekende kant, stap 2: delen).

  §8.1  ex-h3-natuurkunde-123…132   §8.2  133…142   begrippentoets 143   onderwerp h8-begrippen (h8_begrippen.js)

⚠️ Niet opnieuw draaien op gepubliceerde id's (inhoud van een gemaakte toets mag niet veranderen).
Gebruik:  python3 tools/gen_natuurkunde_h8_hefbomen.py [datadir]
"""

import json
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_economie_toetsen_96_115 import M, W, I, O, plaats, langste_aandeel, kortste_aandeel  # noqa: E402
from gen_natuurkunde_h1_zwakte_86_91 import EEN_ZIN, ROOT  # noqa: E402

G = 9.81


def n(x, d=2):
    s = f"{round(x, d):.{d}f}".rstrip("0").rstrip(".") if d else str(int(round(x)))
    return s.replace(".", ",").replace("-", "−")


def ans(x, eenheid=""):
    vormen = []
    for d in (2, 1, 0):
        if d == 0 and abs(x - round(x)) > 0.051:
            continue
        v = n(x, d)
        for w in (v, v.replace(",", ".")):
            for z in ((w, f"{w} {eenheid}") if eenheid else (w,)):
                if z not in vormen:
                    vormen.append(z)
    return "|".join(vormen)


def opties_num(goed, fout, eenheid):
    """Getal-opties: unieke tekst, fout ≠ goed."""
    g = f"{goed} {eenheid}".strip()
    fs = []
    for f in fout:
        t = f"{f} {eenheid}".strip()
        if t != g and t not in fs:
            fs.append(t)
    extra = [f"{x} {eenheid}".strip() for x in ("1", "10", "100", "0,1", "1000")]
    for t in extra:
        if len(fs) >= 3:
            break
        if t != g and t not in fs:
            fs.append(t)
    return g, fs[:3]


# ---------------------------------------------------------------- figuren (geen <marker>/url(#): Safari-iframe)
def fig_hefboom(lengte, draai, krachten, maten=True, letters=None):
    """Horizontale hefboom. lengte in 'eenheden' (cm). draai = x draaipunt. krachten = [(x, 'op'|'neer', label)].
    maten: afstanden tot het draaipunt onder de balk. letters: {x: 'A'} extra punten."""
    s = 300 / lengte
    X = lambda x: 30 + x * s
    p = ['<svg viewBox="0 0 360 150" width="340" style="max-width:100%;display:block;margin:8px 0" '
         'font-size="12" fill="currentColor" stroke="currentColor">',
         f'<rect x="{X(0):.0f}" y="70" width="{300:.0f}" height="8" fill="#94a3b8" stroke="none"/>',
         f'<polygon points="{X(draai):.0f},78 {X(draai) - 10:.0f},96 {X(draai) + 10:.0f},96" fill="#16a34a" stroke="none"/>']
    for x, richting, label in krachten:
        cx = X(x)
        if richting == "neer":
            p.append(f'<line x1="{cx:.0f}" y1="22" x2="{cx:.0f}" y2="58" stroke="#dc2626" stroke-width="3"/>')
            p.append(f'<polygon points="{cx:.0f},68 {cx - 6:.0f},56 {cx + 6:.0f},56" fill="#dc2626" stroke="none"/>')
            p.append(f'<text x="{cx + 8:.0f}" y="32" stroke="none" font-weight="bold">{label}</text>')
        else:
            p.append(f'<line x1="{cx:.0f}" y1="80" x2="{cx:.0f}" y2="128" stroke="#2563eb" stroke-width="3"/>')
            p.append(f'<polygon points="{cx:.0f},70 {cx - 6:.0f},82 {cx + 6:.0f},82" fill="#2563eb" stroke="none"/>')
            p.append(f'<text x="{cx + 8:.0f}" y="124" stroke="none" font-weight="bold">{label}</text>')
    for x, t in (letters or {}).items():
        p.append(f'<text x="{X(x):.0f}" y="64" text-anchor="middle" stroke="none" font-weight="bold">{t}</text>')
    if maten:
        for x, _, _ in krachten:
            if x == draai:
                continue
            a, b = sorted((X(x), X(draai)))
            p.append(f'<line x1="{a:.0f}" y1="108" x2="{b:.0f}" y2="108" stroke-width="1" stroke-dasharray="3 2"/>')
            p.append(f'<text x="{(a + b) / 2:.0f}" y="104" text-anchor="middle" stroke="none">{n(abs(x - draai), 1)} cm</text>')
    return "".join(p) + "</svg>"


# ---------------------------------------------------------------- §8.1 gereedschap (alleen wat het boek indeelt)
# soort: 'tussen' = draaipunt tussen werk- en spierkracht (vergroot); 'eind-werk' = draaipunt aan uiteinde,
# werkkracht ertussen (vergroot); 'eind-spier' = draaipunt aan uiteinde, spierkracht ertussen (verkleint).
TOOLS = [
    ("een nijptang", "nijptang", "tussen"),
    ("een takkenschaar", "takkenschaar", "tussen"),
    ("een snoeischaar", "snoeischaar", "tussen"),
    ("een notenkraker", "notenkraker", "eind-werk"),
    ("een kruiwagen", "kruiwagen", "eind-werk"),
    ("een pincet", "pincet", "eind-spier"),
]
CONTEXT = {
    "nijptang": ["Je knipt een ijzerdraad door met een nijptang.", "Je trekt een spijkertje uit een plank met een nijptang.",
                 "Opa knipt een stuk hekwerk door met een nijptang.", "Je knijpt een draadje plat met een nijptang."],
    "takkenschaar": ["Je knipt een dikke tak door met een takkenschaar.", "De hovenier snoeit de appelboom met een takkenschaar.",
                     "Je moeder knipt de heg bij met een takkenschaar.", "Je knipt een droge struik terug met een takkenschaar."],
    "snoeischaar": ["Je knipt een roos af met een snoeischaar.", "Je knipt een dun takje door met een snoeischaar.",
                    "De tuinman knipt bloemen met een snoeischaar.", "Je knipt een tomatenplant bij met een snoeischaar."],
    "notenkraker": ["Je kraakt een walnoot met een notenkraker.", "Je kraakt een hazelnoot met een notenkraker.",
                    "Je kraakt een paranoot met een notenkraker.", "Oma kraakt een pecannoot met een notenkraker."],
    "kruiwagen": ["Je tilt een kruiwagen vol zand op.", "Je duwt een kruiwagen met zakken cement.",
                  "De stratenmaker tilt een kruiwagen met stenen op.", "Je rijdt een kruiwagen vol bladeren naar de composthoop."],
    "pincet": ["Je pakt een splinter met een pincet.", "Je klemt een haar van je wenkbrauw tussen een pincet.",
               "Een onderzoeker pakt een vlinder op met een pincet.", "Je pakt een postzegel op met een pincet."],
}


CTX_GEBRUIKT = set()


def tool(r, pincet_kans=0.0):
    for _ in range(100):
        een, naam, s = TOOLS[-1] if r.random() < pincet_kans else r.choice(TOOLS)
        ctx = r.choice(CONTEXT[naam])
        if ctx not in CTX_GEBRUIKT:
            break
    CTX_GEBRUIKT.add(ctx)
    return een, naam, s, ctx


SOORT_TXT = {
    "tussen": "Het draaipunt zit tussen de werkkracht en de spierkracht in",
    "eind-werk": "Het draaipunt zit aan het uiteinde; de werkkracht zit tussen het draaipunt en de spierkracht",
    "eind-spier": "Het draaipunt zit aan het uiteinde; de spierkracht zit tussen het draaipunt en de werkkracht",
}


def q81_soort(r):
    een, naam, s, ctx = tool(r)
    goed = SOORT_TXT[s]
    fout = [v for k, v in SOORT_TXT.items() if k != s] + ["Er is geen draaipunt; je duwt alleen met spierkracht"]
    return M(f"{ctx} Hoe liggen het draaipunt en de krachten ten opzichte van elkaar?", goed, fout[:3],
             f"Bij {een}: {goed.lower()}.")


def q81_groter(r):
    een, naam, s, ctx = tool(r, 0.35)
    verkl = s == "eind-spier"
    goed = "Spierkracht" if verkl else "Werkkracht"
    return M(f"{ctx} Welke kracht is " + r.choice(["het grootst?", "groter: de spierkracht of de werkkracht?"]), goed,
             ["Werkkracht" if verkl else "Spierkracht", "Even groot", "Ze zijn nul"],
             ("Bij een pincet is de arm van de werkkracht groter dan de arm van de spierkracht, dus de werkkracht is kleiner."
              if verkl else f"Bij {een} grijpt de spierkracht aan het lange uiteinde aan: de werkkracht wordt groter."))


def q81_vergroot(r):
    een, naam, s, ctx = tool(r, 0.35)
    verkl = s == "eind-spier"
    goed = "De kracht wordt kleiner" if verkl else "De kracht wordt groter"
    return M(f"{ctx} Wat doet de {naam} met je kracht" + r.choice(["?", " (vergroten of verkleinen)?"]), goed,
             ["De kracht wordt groter" if verkl else "De kracht wordt kleiner", "De kracht blijft gelijk",
              "De kracht wordt nul"],
             "Pincet: werkkracht kleiner dan spierkracht (voorzichtig vastpakken)." if verkl else
             f"{een[4:].capitalize()}: kleine spierkracht aan het lange uiteinde → grote werkkracht aan het korte uiteinde.")


def q81_wo_tool(r):
    een, naam, s, ctx = tool(r)
    soort2 = r.choice([k for k in SOORT_TXT])
    waar = soort2 == s
    return W(f"{ctx} {SOORT_TXT[soort2]}.", waar,
             ("Waar" if waar else "Onwaar") + f": bij {een} geldt: {SOORT_TXT[s][0].lower() + SOORT_TXT[s][1:]}.")


def q81_wo_groter(r):
    een, naam, s, ctx = tool(r)
    verkl = s == "eind-spier"
    zeg = r.choice(["werkkracht", "spierkracht"])
    waar = (zeg == "werkkracht") != verkl
    ander = "spierkracht" if zeg == "werkkracht" else "werkkracht"
    return W(f"{ctx} Daarbij is de {zeg} groter dan de {ander}.", waar,
             ("Waar" if waar else "Onwaar") + (": bij een pincet is de werkkracht kleiner (arm werkkracht is groter)."
                                               if verkl else f": bij {een} is de werkkracht groter dan de spierkracht."))


def q81_fig_draai(r):
    """Figuur met letters A/B/C: welk punt is het draaipunt?"""
    L = 10
    xs = sorted(r.sample([0, 1, 2, 5, 8, 9, 10], 3))
    rol = r.choice(["midden", "eind"])
    if rol == "midden":
        d = xs[1]
    else:
        d = r.choice([xs[0], xs[2]])
    letters = dict(zip(xs, "ABC"))
    goed = letters[d]
    obj = r.choice(["een liniaal op een pen", "een plank op een balk", "een wip", "een stok op een steen",
                    "een lat op een blokje", "een bezem op je vinger", "een slagboom", "een speelgoedwip"])
    vr = r.choice(["Bij welk punt zit het draaipunt?", "Welk punt is het draaipunt?", "Om welk punt draait de hefboom?"])
    return {"type": "mc", "vraag": f"De figuur stelt {obj} voor, met de punten A, B en C. {vr}",
            "figuur": fig_hefboom(L, d, [], maten=False, letters=letters),
            "_goed": f"Punt {goed}", "_fout": [f"Punt {t}" for t in "ABC" if t != goed],
            "uitleg": f"Het draaipunt is het punt waar de hefboom om kan draaien: het groene driehoekje, bij punt {goed}."}


def q81_fig_groter(r):
    """Figuur met twee krachten en armen in cm: welke kracht is groter bij evenwicht?"""
    while True:
        L = r.choice([20, 24, 30])
        d = r.randrange(3, L - 2)
        a1, a2 = d, L - d
        if a1 != a2 and abs(a1 - a2) >= 3:
            break
    groter = "F1" if a1 < a2 else "F2"
    return {"type": "mc", "vraag": f"De hefboom in de figuur is in evenwicht. De arm van F1 is {a1} cm en de arm van F2 is "
            f"{a2} cm. Welke kracht is het grootst?",
            "figuur": fig_hefboom(L, d, [(0, "neer", "F1"), (L, "neer", "F2")]),
            "_goed": groter, "_fout": ["F1" if groter == "F2" else "F2", "Ze zijn even groot", "Dat kun je niet weten"],
            "uitleg": f"De kleinste kracht hoort bij de grootste arm. {groter} heeft de kleinste arm "
                      f"({min(a1, a2)} cm), dus {groter} is het grootst."}


def q81_wo_arm_cijfers(r):
    a_s = r.choice([20, 24, 30, 36, 40, 45, 50, 60])
    a_w = r.choice([4, 5, 6, 8, 10, 12])
    while a_w >= a_s:
        a_w = r.choice([4, 5, 6])
    zeg = r.choice(["groter", "kleiner"])
    waar = zeg == "groter"
    return W(f"De arm van de spierkracht is {a_s} cm, de arm van de werkkracht {a_w} cm. Dan is de werkkracht {zeg} dan de spierkracht.",
             waar, ("Waar" if waar else "Onwaar") + ": de kleinste kracht hoort bij de grootste arm. De werkkracht heeft de "
             "kleinste arm, dus de werkkracht is het grootst.")


def q81_in_keer(r):
    a_w = r.choice([2, 3, 4, 5, 6, 8])
    k = r.choice([3, 4, 5, 6, 8, 10])
    a_s = a_w * k
    return I(f"Bij een hefboom is de arm van de spierkracht {a_s} cm en de arm van de werkkracht {a_w} cm. "
             f"Hoeveel keer zo groot is de arm van de spierkracht als de arm van de werkkracht?",
             ans(k), f"{a_s} : {a_w} = {k}. De arm van de spierkracht is {k} keer zo groot.")


def q81_in_arm_fig(r):
    L = r.choice([20, 24, 25, 30, 36, 40])
    d = r.randrange(4, L - 3)
    return {"type": "invul", "vraag": f"De hefboom in de figuur is {L} cm lang. F1 en F2 werken recht omlaag aan de uiteinden. "
            f"De arm van F1 is {d} cm. Hoe lang is de arm van F2 (in cm)?",
            "figuur": fig_hefboom(L, d, [(0, "neer", "F1"), (L, "neer", "F2")], maten=False),
            "antwoord": ans(L - d, "cm"),
            "uitleg": f"De arm is de afstand van het draaipunt tot de werklijn: {L} − {d} = {L - d} cm."}


# vaste vragen §8.1 (elk één keer in alle toetsen)
VAST81_MC = [
    M("Wat is een hefboom?", "Een voorwerp met een draaipunt om krachten te vergroten of te verkleinen",
      ["Een touw met katrollen waarmee je zware lasten tilt", "Een voorwerp zonder draaipunt dat alleen duwt",
       "Een gewicht dat een brug in evenwicht houdt"],
      "Hefboom: voorwerp met een draaipunt, bedoeld om krachten te vergroten of te verkleinen."),
    M("Wat is het draaipunt van een hefboom?", "Het punt waar het voorwerp om kan draaien",
      ["Het punt waar de spierkracht aangrijpt", "Het punt waar de werkkracht aangrijpt", "Het zwaarste punt van het voorwerp"],
      "Het draaipunt is het punt waar het voorwerp om kan draaien."),
    M("Wat is de werklijn van een kracht?", "De lijn waarlangs de kracht werkt",
      ["De afstand van het draaipunt tot de kracht", "De lengte van de krachtpijl", "De lijn tussen de twee handvatten"],
      "De werklijn is een denkbeeldige lijn door de krachtpijl: de lijn waarlangs de kracht werkt."),
    M("Wat is in de natuurkunde de arm van een kracht?", "De kortste afstand van het draaipunt tot de werklijn",
      ["De lengte van de krachtpijl in de tekening", "De afstand tussen de twee aangrijpingspunten",
       "De afstand van het draaipunt tot de grond"],
      "Arm = kortste (loodrechte) afstand van het draaipunt tot de werklijn van de kracht."),
    M("Hoe staat de arm van een kracht ten opzichte van de werklijn?", "Loodrecht op de werklijn",
      ["Evenwijdig aan de werklijn", "Altijd horizontaal", "Schuin, onder 45°"],
      "De arm staat altijd loodrecht op de werklijn van de kracht."),
    M("Met een takkenschaar knip je dikkere takken door dan met een snoeischaar. Waardoor komt dat?",
      "De handvatten zijn langer", ["De bekken zijn langer", "Het draaipunt zit verder van de bek",
                                    "Hij is van zwaarder metaal"],
      "De kant waarmee je knipt is gelijk; de langere handvatten maken de werkkracht groter."),
    M("Waar grijpt bij een hefboom die je kracht vergroot de spierkracht aan?", "Aan het lange uiteinde",
      ["Aan het korte uiteinde", "Precies in het draaipunt", "Halverwege het korte uiteinde"],
      "Kleine spierkracht aan de lange kant → grotere werkkracht aan de korte kant."),
    M("Je wilt met een takkenschaar zo veel mogelijk werkkracht. Waar pak je de handvatten vast?",
      "Zo ver mogelijk bij de uiteinden", ["Zo dicht mogelijk bij het draaipunt", "Precies in het midden",
                                          "Maakt niet uit, de kracht blijft gelijk"],
      "Hoe groter de afstand tussen draaipunt en spierkracht (de arm), hoe groter de werkkracht."),
    M("Waarom gebruikt een onderzoeker een pincet om een vlinder op te pakken?",
      "De werkkracht is kleiner dan de spierkracht", ["De werkkracht is groter dan de spierkracht",
                                                       "Een pincet heeft geen draaipunt", "De spierkracht wordt nul"],
      "Met een pincet maak je de werkkracht kleiner, zodat de vleugels niet beschadigen."),
    M("Bij een pincet is de arm van de werkkracht … de arm van de spierkracht.", "groter dan",
      ["kleiner dan", "gelijk aan", "half zo groot als"],
      "De spierkracht zit tussen draaipunt en werkkracht in: arm werkkracht > arm spierkracht → werkkracht kleiner."),
    M("Met welk hulpmiddel meet je in een tekening de arm van een kracht?", "Een geodriehoek",
      ["Een passer", "Een krachtmeter", "Een weegschaal"],
      "Leg de geodriehoek zo dat je de loodrechte afstand van het draaipunt tot de werklijn kunt meten."),
    M("Welke kracht hoort bij de grootste arm?", "De kleinste kracht", ["De grootste kracht", "Altijd de spierkracht",
                                                                         "Altijd de werkkracht"],
      "Bij een hefboom hoort de kleinste kracht bij de grootste arm."),
    M("Welk gereedschap gebruik je om een kracht te verkleinen?", "Een pincet",
      ["Een nijptang", "Een notenkraker", "Een takkenschaar"],
      "Bij een pincet is de werkkracht kleiner dan de spierkracht; de andere drie vergroten de kracht."),
    M("Welk voorwerp werkt níét als hefboom?", "Een plakbandrol",
      ["Een flessenopener", "Een klauwhamer", "Een notenkraker"],
      "Flessenopener, klauwhamer en notenkraker hebben een draaipunt; een plakbandrol niet."),
    M("Bij een notenkraker zit het draaipunt aan het uiteinde. Waar zit de noot?",
      "Tussen het draaipunt en je hand", ["Achter je hand, aan het andere uiteinde", "Precies in het draaipunt",
                                          "Buiten de notenkraker"],
      "Bij de notenkraker zit de werkkracht tussen het draaipunt en de spierkracht in."),
    M("Wat gebeurt er met de werkkracht als je een hefboom met een langer lang uiteinde gebruikt (zelfde spierkracht)?",
      "De werkkracht wordt groter", ["De werkkracht wordt kleiner", "De werkkracht blijft gelijk", "De werkkracht wordt nul"],
      "Hoe langer het lange uiteinde, hoe groter de werkkracht."),
    M("In het boek is het draaipunt aangegeven met een groen driehoekje. Welke kleur heeft het aangrijpingspunt van de werkkracht?",
      "Rood", ["Blauw", "Groen", "Geel"], "Draaipunt groen driehoekje, spierkracht blauw, werkkracht rood."),
    M("Een kracht werkt schuin op een hefboom. Hoe bepaal je de arm?",
      "Loodrecht van het draaipunt naar de werklijn meten",
      ["Van het draaipunt naar het aangrijpingspunt meten", "De lengte van de pijl meten", "Langs de hefboom meten"],
      "De arm is altijd de loodrechte afstand van het draaipunt tot de werklijn, ook bij een schuine kracht."),
    M("Wat heb je nodig om de werklijn van een kracht te tekenen?", "De krachtpijl: je verlengt de pijl met een lijn",
      ["Het draaipunt: je trekt een lijn naar de grond", "Alleen de massa van het voorwerp", "Een tweede krachtpijl"],
      "De werklijn is de denkbeeldige lijn die door de krachtpijl loopt."),
    M("Bij een nijptang knijp je in de handvatten. Waar is de kracht het grootst?",
      "Bij de bek, het korte uiteinde", ["Bij de handvatten, het lange uiteinde", "In het draaipunt",
                                         "Overal even groot"],
      "De grootste kracht zit bij het kortste uiteinde: de bek van de tang."),
]

VAST81_WO = [
    W("De spierkracht is bij een werktuig meestal groter dan de werkkracht.", False,
      "Onwaar: meestal gebruik je een hefboom om met een kleine spierkracht een grotere werkkracht te krijgen."),
    W("Het punt waarop een spierkracht werkt bij een hefboom, heet het draaipunt.", False,
      "Onwaar: dat is het aangrijpingspunt van de spierkracht. Het draaipunt is het punt waar de hefboom om draait."),
    W("De arm van een kracht is de loodrechte afstand van het draaipunt tot de werklijn van de kracht.", True,
      "Waar: dat is precies de definitie van de arm."),
    W("De werklijn is een denkbeeldige lijn die door de krachtpijl loopt.", True,
      "Waar: de werklijn is de lijn waarlangs de kracht werkt."),
    W("De arm van een kracht is altijd de afstand van het draaipunt tot het aangrijpingspunt.", False,
      "Onwaar: de arm is de afstand tot de werklijn, loodrecht gemeten. Bij een schuine kracht is dat iets anders."),
    W("Hoe langer het lange uiteinde van een hefboom, hoe groter de werkkracht.", True,
      "Waar: een grotere arm van de spierkracht geeft een grotere werkkracht."),
    W("Bij een hefboom hoort de kleinste kracht bij de grootste arm.", True,
      "Waar: kracht en arm horen omgekeerd bij elkaar (kleinste kracht ↔ grootste arm)."),
    W("Een pincet gebruik je om de werkkracht groter te maken dan de spierkracht.", False,
      "Onwaar: met een pincet maak je de werkkracht juist kleiner dan de spierkracht."),
    W("Een takkenschaar heeft langere handvatten dan een snoeischaar, daarom kun je er dikkere takken mee knippen.", True,
      "Waar: langere handvatten = grotere arm van de spierkracht = grotere werkkracht."),
    W("Een klauwhamer en een flessenopener werken allebei als hefboom.", True,
      "Waar: allebei hebben ze een draaipunt, een kort en een lang uiteinde."),
    W("De arm van een kracht staat altijd evenwijdig aan de werklijn.", False,
      "Onwaar: de arm staat altijd loodrecht op de werklijn."),
    W("Als je een takkenschaar dicht bij het draaipunt vastpakt, krijg je de grootste werkkracht.", False,
      "Onwaar: pak hem zo ver mogelijk bij de uiteinden vast; dan is de arm van de spierkracht het grootst."),
    W("Bij een hefboom die je kracht vergroot, grijpt de werkkracht aan het korte uiteinde aan.", True,
      "Waar: werkkracht aan het korte uiteinde, spierkracht aan het lange uiteinde."),
    W("Een hefboom heeft altijd twee draaipunten.", False,
      "Onwaar: een hefboom heeft één draaipunt."),
    W("Bij een notenkraker zit de spierkracht tussen het draaipunt en de noot in.", False,
      "Onwaar: bij de notenkraker zit de werkkracht (de noot) tussen het draaipunt en de spierkracht."),
    W("Je meet de arm van een kracht met een geodriehoek, loodrecht op de werklijn.", True,
      "Waar: zo vind je de kortste afstand van het draaipunt tot de werklijn."),
    W("Als de arm van de werkkracht groter is dan de arm van de spierkracht, verklein je de kracht.", True,
      "Waar: zoals bij een pincet — de werkkracht wordt kleiner dan de spierkracht."),
    W("Een nijptang heeft een draaipunt dat tussen de werkkracht en de spierkracht in zit.", True,
      "Waar: de grootste kracht zit bij het kortste uiteinde, de bek."),
]

OPEN81 = [
    O("Waarom heeft een takkenschaar lange handvatten?" + EEN_ZIN, ["arm/lang/langer/groter/groot", "kracht/werkkracht"], 2,
      "Een grotere arm van de spierkracht geeft een grotere werkkracht.", "Lange handvatten = grote arm → grote werkkracht."),
    O("Waarom gebruik je een pincet om een vlinder op te pakken?" + EEN_ZIN, ["kleiner/klein/verklein/minder/zacht",
                                                                             "kracht/werkkracht"], 2,
      "De werkkracht is kleiner dan de spierkracht, zo beschadig je de vleugels niet.",
      "Pincet: arm werkkracht > arm spierkracht → werkkracht kleiner."),
    O("Aan welk uiteinde grijpt de spierkracht aan bij een hefboom die je kracht vergroot?" + EEN_ZIN,
      ["lang/lange/langste/langer"], 1, "Aan het lange uiteinde.",
      "Kleine spierkracht aan het lange uiteinde → grote werkkracht aan het korte uiteinde."),
    O("Hoe meet je de arm van een kracht?" + EEN_ZIN, ["loodrecht/kortste/geodriehoek", "werklijn"], 2,
      "Loodrecht van het draaipunt tot de werklijn, met een geodriehoek.",
      "Arm = kortste (loodrechte) afstand van het draaipunt tot de werklijn."),
    O("Welke kracht hoort bij de grootste arm?" + EEN_ZIN, ["klein/kleinste/kleiner"], 1,
      "De kleinste kracht.", "Kleinste kracht ↔ grootste arm."),
    O("Waarom pak je een nijptang aan het uiteinde van de handvatten vast?" + EEN_ZIN, ["arm/lang/langer/groter",
                                                                                        "kracht/werkkracht"], 2,
      "Dan is de arm van de spierkracht groot en de werkkracht groot.", "Grote arm spierkracht → grote werkkracht."),
    O("Wat is de werklijn van een kracht?" + EEN_ZIN, ["waarlangs/langs/richting/pijl/door"], 1,
      "De lijn waarlangs de kracht werkt.", "De werklijn is de (denkbeeldige) lijn door de krachtpijl."),
    O("Noem een gereedschap dat met een hefboom werkt." + EEN_ZIN,
      ["tang/schaar/notenkraker/flessenopener/klauwhamer/hamer/pincet/kruiwagen/wip/koevoet/kurkentrekker/opener"], 1,
      "Bijvoorbeeld een nijptang.", "Nijptang, takkenschaar, notenkraker, flessenopener, klauwhamer, pincet…"),
    O("Waarom kun je met een kruiwagen een zware last optillen?" + EEN_ZIN, ["arm/lang/langer/handvat", "kracht/werkkracht/minder"], 2,
      "De handvatten zijn ver van het draaipunt (het wiel): grote arm, dus minder spierkracht nodig.",
      "Kruiwagen: draaipunt = wiel, last ertussen, spierkracht aan het lange uiteinde."),
    O("Wat doet een pincet met je kracht?" + EEN_ZIN, ["verklein/kleiner/klein/minder"], 1,
      "Hij maakt hem kleiner: de werkkracht is kleiner dan de spierkracht.", "Pincet verkleint de kracht."),
]


# ---------------------------------------------------------------- §8.2 rekenen
def q82_fz(r):
    m = r.choice([2.5, 4, 5, 7.5, 12, 15, 20, 25, 32, 45, 50, 60, 75, 80])
    fz = m * G
    g, f = opties_num(n(fz, 1), [n(m / G, 1), n(m * 10 * 10, 0), n(m, 1)], "N")
    return M(f"Bereken de zwaartekracht op een voorwerp van {n(m)} kg (g = 9,81 N/kg).", g, f,
             f"Fz = m · g = {n(m)} · 9,81 = {n(fz, 1)} N.")


def q82_fz_in(r):
    m = r.choice([0.625, 1.5, 3.2, 6, 8.5, 18, 22, 35, 48, 64, 72, 90])
    fz = m * G
    return I(f"Bereken de zwaartekracht op een voorwerp van {n(m, 3)} kg in N. Rond af op één decimaal (g = 9,81 N/kg).",
             ans(round(fz, 1), "N"), f"Fz = m · g = {n(m, 3)} · 9,81 = {n(fz, 1)} N.")


def q82_fz_gram(r):
    gram = r.choice([150, 200, 250, 358, 400, 450, 500, 600, 750, 800])
    kg = gram / 1000
    fz = kg * G
    g, f = opties_num(n(fz, 2), [n(gram * G, 0), n(fz * 10, 1), n(gram / G, 1)], "N")
    return M(f"Een bal heeft een massa van {gram} g. Hoe groot is de zwaartekracht (g = 9,81 N/kg)?", g, f,
             f"Eerst omrekenen: {gram} g = {n(kg, 3)} kg. Fz = {n(kg, 3)} · 9,81 = {n(fz, 2)} N. "
             f"{n(gram * G, 0)} N: gram niet omgerekend.")


def q82_m(r):
    m = r.choice([5, 8, 10, 15, 20, 30, 40, 50, 65, 80, 120, 250])
    fz = round(m * G, 1)
    g, f = opties_num(f"{fz / G:.1f}".replace(".", ","), [n(fz * G, 0), n(fz, 1), n(fz / 100, 2)], "kg")
    return M(f"Op een voorwerp werkt een zwaartekracht van {n(fz, 1)} N. Hoe groot is de massa (g = 9,81 N/kg)?", g, f,
             f"m = Fz / g = {n(fz, 1)} / 9,81 = {n(fz / G, 1)} kg. Vermenigvuldigen is fout: dan krijg je {n(fz * G, 0)}.")


def q82_m_in(r):
    fz = r.choice([34, 98.1, 196.2, 245, 392.4, 490.5, 588.6, 686.7, 1000, 1962])
    return I(f"De zwaartekracht op een voorwerp is {n(fz, 1)} N. Bereken de massa in kg, rond af op één decimaal (g = 9,81 N/kg).",
             ans(round(fz / G, 1), "kg"), f"m = Fz / g = {n(fz, 1)} / 9,81 = {n(fz / G, 1)} kg.")


def q82_schaal_n(r):
    per = r.choice([2, 5, 10, 20, 25, 50])
    cm = r.choice([1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6])
    F = per * cm
    g, f = opties_num(n(F, 1), [n(per / cm, 1), n(per + cm, 1), n(F * 2, 1)], "N")
    return M(f"Krachtenschaal: 1,0 cm ≙ {per} N. Een krachtpijl is {n(cm, 1)} cm lang. Hoe groot is de kracht?", g, f,
             f"Kracht = pijllengte · schaal = {n(cm, 1)} · {per} = {n(F, 1)} N.")


def q82_schaal_cm(r):
    per = r.choice([10, 20, 25, 50])
    F = per * r.choice([1.5, 2, 2.5, 3, 4, 5])
    return I(f"Je tekent een kracht van {n(F)} N met de schaal 1,0 cm ≙ {per} N. Hoe lang wordt de pijl in cm?",
             ans(F / per, "cm"), f"{n(F)} : {per} = {n(F / per, 1)} cm.")


def q82_schaal_massa(r):
    per = r.choice([2.5, 5, 10, 20])
    cm = r.choice([2, 3, 4, 5])
    F = per * cm
    m = F / G
    g, f = opties_num(n(m, 1), [n(F, 1), n(F * G, 0), n(cm, 1)], "kg")
    return M(f"De pijl van de zwaartekracht op een blok is {cm},0 cm lang (1,0 cm ≙ {n(per)} N). Hoe groot is de massa ongeveer?",
             g, f, f"F = {cm} · {n(per)} = {n(F)} N; m = F / g = {n(F)} / 9,81 ≈ {n(m, 1)} kg.")


def q82_keer(r):
    k = r.choice([2, 3, 4, 5, 6, 8])
    fs = r.choice([10, 12, 15, 20, 24, 25, 30, 40, 50, 100])
    g, f = opties_num(n(fs * k), [n(fs / k, 1), n(fs + k), n(fs)], "N")
    return M(f"De arm van de werkkracht is {k} keer zo klein als de arm van de spierkracht. De spierkracht is {fs} N. "
             f"Hoe groot is de werkkracht?", g, f,
             f"n keer zo kleine arm → n keer zo grote kracht: {k} · {fs} = {fs * k} N.")


def q82_keer_verkl(r):
    k = r.choice([2, 3, 4, 5])
    fs = r.choice([12, 18, 24, 30, 36, 48, 60])
    g, f = opties_num(n(fs / k, 1), [n(fs * k), n(fs - k), n(fs)], "N")
    return M(f"Bij een pincet is de arm van de werkkracht {k} keer zo groot als de arm van de spierkracht. "
             f"De spierkracht is {fs} N. Hoe groot is de werkkracht?", g, f,
             f"Grotere arm → kleinere kracht: {fs} : {k} = {n(fs / k, 1)} N. De werkkracht is kleiner dan de spierkracht.")


def q82_wo_keer(r):
    k = r.choice([2, 3, 4, 5, 10])
    fs = r.choice([20, 30, 40, 50])
    waar = r.random() < 0.5
    fw = fs * k if waar else r.choice([fs + k, fs // k if fs % k == 0 else fs * k * 2, fs * k * k])
    if fw == fs * k:
        waar = True
    return W(f"De arm van de spierkracht is {k} keer zo groot als de arm van de werkkracht. Bij {fs} N spierkracht is "
             f"de werkkracht {n(fw)} N.", waar,
             ("Waar" if waar else "Onwaar") + f": werkkracht = {k} · {fs} = {fs * k} N.")


def hefboom_getallen(r, eenheid="cm"):
    """F1·r1 = F2·r2 met nette getallen. F1 links bekend, r1, r2 → F2."""
    while True:
        r1 = r.choice([2, 3, 4, 5, 6, 7, 8, 10, 12, 15, 20, 25, 30])
        r2 = r.choice([2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 24, 40])
        F1 = r.choice([0.25, 0.5, 1.5, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 30, 40])
        if r1 == r2:
            continue
        F2 = F1 * r1 / r2
        if abs(F2 * 100 - round(F2 * 100)) < 1e-9 and 0.05 <= F2 <= 500:
            return F1, r1, r2, F2


def q82_wet_mc(r):
    F1, r1, r2, F2 = hefboom_getallen(r)
    g, f = opties_num(n(F2), [n(F1 * r2 / r1), n(F1 * r1 * r2), n(F1 + r1 - r2 if F1 + r1 - r2 > 0 else F1 * 2)], "N")
    return {"type": "mc", "vraag": f"De hefboom in de figuur is in evenwicht. F1 = {n(F1)} N hangt op {r1} cm van het "
            f"draaipunt, F2 op {r2} cm. Bereken F2 met de hefboomwet.",
            "figuur": fig_hefboom(r1 + r2, r1, [(0, "neer", "F1"), (r1 + r2, "neer", "F2")]),
            "_goed": g, "_fout": f,
            "uitleg": f"(F · r)linksom = (F · r)rechtsom → {n(F1)} · {r1} = F2 · {r2} → F2 = {n(F1 * r1)} / {r2} = {n(F2)} N."}


def q82_wet_in(r):
    F1, r1, r2, F2 = hefboom_getallen(r)
    return I(f"Een hefboom is in evenwicht. Links: {n(F1)} N op {r1} cm van het draaipunt. Rechts hangt een blokje op {r2} cm. "
             f"Bereken de kracht rechts in N.", ans(F2, "N"),
             f"{n(F1)} · {r1} = F · {r2} → F = {n(F1 * r1)} / {r2} = {n(F2)} N.")


def q82_stappen(r):
    """Stap 1 en stap 2 met dezelfde getallen; blijven naast elkaar staan."""
    F1, r1, r2, F2 = hefboom_getallen(r)
    a, b = r.choice(NAMEN)
    g1, f1 = opties_num(n(F1 * r1), [n(F1 / r1, 2), n(F1 + r1), n(F2 * r1)], "N·cm")
    g2, f2 = opties_num(n(F2), [n(F1 * r1 * r2), n(F1 * r1 - r2), n(r2 / (F1 * r1), 3)], "N")
    ctx = f"Een hefboom is in evenwicht. Links werkt {n(F1)} N op {r1} cm van het draaipunt; rechts hangt een blokje op {r2} cm."
    s1 = M(f"{ctx} Stap 1: hoe groot is F · r aan de linkerkant?", g1, f1,
           f"F · r = {n(F1)} · {r1} = {n(F1 * r1)} N·cm. In stap 2 deel je dit door de arm rechts.")
    s2 = M(f"{ctx} Stap 2: links is F · r = {n(F1 * r1)} N·cm. Hoe groot is de kracht op het blokje rechts?", g2, f2,
           f"Rechts moet F · r ook {n(F1 * r1)} zijn: F = {n(F1 * r1)} / {r2} = {n(F2)} N (delen door de arm).")
    s1["_paar"] = s2["_paar"] = s1["vraag"]
    s1["_stap"], s2["_stap"] = 1, 2
    return [s1, s2]


def q82_arm(r):
    F1, r1, r2, F2 = hefboom_getallen(r)
    return I(f"Een hefboom is in evenwicht. Links werkt {n(F1)} N op {r1} cm van het draaipunt. Rechts werkt {n(F2)} N. "
             f"Op hoeveel cm van het draaipunt werkt de kracht rechts?", ans(r2, "cm"),
             f"{n(F1)} · {r1} = {n(F2)} · r → r = {n(F1 * r1)} / {n(F2)} = {r2} cm.")


NAMEN = [("Mathilde", "Kevin"), ("Sara", "Daan"), ("Noor", "Ruben"), ("Lotte", "Milan"), ("Emma", "Sem"),
         ("Fleur", "Bram"), ("Yara", "Thijs"), ("Lina", "Jesse"), ("Iris", "Luuk"), ("Zoë", "Finn")]


def wip_getallen(r):
    while True:
        m1 = r.choice([24, 28, 30, 32, 35, 36, 40, 42, 45, 48])
        m2 = r.choice([40, 45, 48, 50, 54, 56, 60, 64, 70, 72, 75])
        r1 = r.choice([1.2, 1.5, 1.6, 1.8, 2.0, 2.4, 2.5, 3.0, 3.2])
        if m2 <= m1:
            continue
        r2 = m1 * r1 / m2
        if abs(r2 * 100 - round(r2 * 100)) < 1e-9:
            return m1, r1, m2, r2


def q82_wip_mc(r):
    m1, r1, m2, r2 = wip_getallen(r)
    a, b = r.choice(NAMEN)
    g, f = opties_num(n(r2), [n(m2 * r1 / m1), n(r1), n(r1 * m1 * m2 / 1000, 1)], "m")
    return M(f"{a} ({m1} kg) zit op een wip op {n(r1)} m van het draaipunt. {b} ({m2} kg) gaat aan de andere kant zitten. "
             f"Op welke afstand van het draaipunt moet {b} zitten voor evenwicht?", g, f,
             f"{m1} · 9,81 · {n(r1)} = {m2} · 9,81 · r (g valt weg) → r = {m1} · {n(r1)} / {m2} = {n(r2)} m. "
             f"De zwaarste zit het dichtst bij het draaipunt.")


def q82_wip_in(r):
    m1, r1, m2, r2 = wip_getallen(r)
    a, b = r.choice(NAMEN)
    return I(f"Op een wip zit {b} ({m2} kg) op {n(r2)} m van het draaipunt. {a} ({m1} kg) zit aan de andere kant. "
             f"Bereken op hoeveel m van het draaipunt {a} moet zitten voor evenwicht.", ans(r1, "m"),
             f"{m2} · {n(r2)} = {m1} · r → r = {n(m2 * r2)} / {m1} = {n(r1)} m.")


def q82_wip_cm(r):
    """Eenheden-valkuil: arm in m en cm door elkaar."""
    m1, r1, m2, r2 = wip_getallen(r)
    a, b = r.choice(NAMEN)
    r2cm = round(r2 * 100)
    g, f = opties_num(n(r1 * 100), [n(r1), n(m2 * r2cm / m1 / 100 * 10, 1), n(m1 * r2cm / m2)], "cm")
    return M(f"{b} ({m2} kg) zit op {r2cm} cm van het draaipunt van een wip. Waar moet {a} ({m1} kg) zitten voor evenwicht?",
             g, f, f"{m2} · {r2cm} = {m1} · r → r = {n(m2 * r2cm)} / {m1} = {n(r1 * 100)} cm (= {n(r1)} m). "
             f"Reken met dezelfde eenheid aan beide kanten.")


def q82_slagboom(r):
    while True:
        mb = r.choice([45, 60, 72, 75, 80, 90, 120])
        rb = r.choice([1.5, 1.8, 2.0, 2.4, 2.5, 3.0])
        rc = r.choice([0.3, 0.4, 0.5, 0.6, 0.75])
        mc = mb * rb / rc
        if abs(mc - round(mc)) < 1e-9:
            break
    g, f = opties_num(n(mc), [n(mb * rc / rb, 1), n(mb), n(mc * G, 0)], "kg")
    return M(f"Het beweegbare deel van een slagboom heeft een massa van {mb} kg; het zwaartepunt ligt op {n(rb)} m van het "
             f"draaipunt. Het contragewicht zit op {n(rc)} m. Hoe groot moet de massa van het contragewicht zijn voor evenwicht?",
             g, f, f"{mb} · {n(rb)} = m · {n(rc)} (g valt aan beide kanten weg) → m = {n(mb * rb)} / {n(rc)} = {n(mc)} kg.")


def q82_slagboom_afstand(r):
    while True:
        mb = r.choice([60, 72, 80, 96, 120])
        rb = r.choice([2.0, 2.4, 2.5, 3.0, 3.6])
        mc = r.choice([240, 300, 360, 400, 480])
        rc = mb * rb / mc
        if abs(rc * 100 - round(rc * 100)) < 1e-9:
            break
    return I(f"Een slagboom heeft een massa van {mb} kg; het zwaartepunt ligt op {n(rb)} m van het draaipunt. Aan de andere "
             f"kant hangt een contragewicht van {mc} kg. Bereken de afstand van het zwaartepunt van het contragewicht tot het "
             f"draaipunt in m.", ans(rc, "m"), f"{mb} · {n(rb)} = {mc} · r → r = {n(mb * rb)} / {mc} = {n(rc)} m.")


def q82_fz_slagboom(r):
    mb = r.choice([55, 65, 75, 85, 95])
    return I(f"Het beweegbare deel van een slagboom heeft een massa van {mb} kg. Bereken de zwaartekracht erop in N "
             f"(g = 9,81 N/kg), rond af op hele newtons.", ans(round(mb * G)), f"Fz = {mb} · 9,81 = {n(mb * G, 2)} ≈ {round(mb * G)} N.")


def q82_wo_wet(r):
    F1, r1, r2, F2 = hefboom_getallen(r)
    waar = r.random() < 0.5
    toon = F2 if waar else F1 * r2 / r1
    if abs(toon - F2) < 1e-9:
        waar = True
    return W(f"Evenwicht: links {n(F1)} N op {r1} cm, rechts op {r2} cm. Dan werkt rechts {n(toon)} N.", waar,
             ("Waar" if waar else "Onwaar") + f": {n(F1)} · {r1} = F · {r2} → F = {n(F2)} N.")


def q82_wo_verdubbel(r):
    k = r.choice([2, 3, 4, 5])
    km = {2: "tweemaal", 3: "driemaal", 4: "viermaal", 5: "vijfmaal"}[k]
    kant, ander = r.choice([("links", "rechts"), ("rechts", "links")])
    wat = r.choice(["kracht", "arm"])
    andere = "arm" if wat == "kracht" else "kracht"
    soort = r.choice(["goed", "kwadraat", "omgekeerd", "goed2"])
    if soort in ("goed", "goed2"):
        if soort == "goed":
            gev, waar = f"Dan moet {ander} de kracht ook {km} zo groot worden (de arm {ander} blijft gelijk)", True
        else:
            gev, waar = f"Dan moet {ander} de arm ook {km} zo groot worden (de kracht {ander} blijft gelijk)", True
    elif soort == "kwadraat":
        gev, waar = f"Dan moet {ander} de kracht {k * k} keer zo groot worden (de arm {ander} blijft gelijk)", False
    else:
        gev, waar = f"Dan moet {ander} de kracht {km} zo klein worden (de arm {ander} blijft gelijk)", False
    return W(f"Een hefboom is in evenwicht. Je maakt {kant} de {wat} {km} zo groot. {gev}.", waar,
             ("Waar" if waar else "Onwaar") + f": F · r {kant} wordt {km} zo groot, dus F · r {ander} moet ook {km} zo groot "
             f"worden: óf de kracht óf de arm {ander} {km} zo groot.")


def q82_linksom(r):
    kant = r.choice(["links", "rechts"])
    wie = r.choice(["een kind op een wip", "een moeder op een wip", "een blokje aan een hefboom", "een emmer aan een balk",
                    "het contragewicht van een slagboom", "een vader op een wip", "een gewichtje aan een liniaal"])
    goed = "Linksom" if kant == "links" else "Rechtsom"
    return M(f"De zwaartekracht op {wie} werkt {kant} van het draaipunt. In welke richting wil die kracht de hefboom laten draaien?",
             goed, ["Rechtsom" if goed == "Linksom" else "Linksom", "Hij laat de hefboom niet draaien", "Omhoog"],
             f"Een kracht omlaag {kant} van het draaipunt laat de hefboom {goed.lower()} draaien.")


VAST82_MC = [
    M("Hoe noem je het punt waar de zwaartekracht op een voorwerp aangrijpt?", "Het zwaartepunt", ["Het draaipunt", "Het steunpunt", "De werklijn"],
      "De zwaartekracht grijpt aan in het zwaartepunt."),
    M("Wanneer is een hefboom in evenwicht?", "Als (F · r) linksom gelijk is aan (F · r) rechtsom",
      ["Als de krachten links en rechts gelijk zijn", "Als de armen links en rechts gelijk zijn",
       "Als er geen krachten op werken"],
      "Hefboomwet: (F · r)linksom = (F · r)rechtsom."),
    M("Hoe noem je het zware gewicht bij een slagboom of basculebrug?", "Een contragewicht",
      ["Een zwaartepunt", "Een draaipunt", "Een krachtenschaal"],
      "Een contragewicht is een verzwaring die ervoor zorgt dat de brug of slagboom gemakkelijk open gaat."),
    M("Waarvoor dient een contragewicht bij een basculebrug?", "De brug is daardoor gemakkelijk te openen",
      ["De brug wordt daardoor zwaarder om te openen", "Het houdt de auto's tegen", "Het meet de zwaartekracht"],
      "Het contragewicht houdt het wegdek in evenwicht: je kunt de brug onder elke hoek stilzetten."),
    M("Welke waarde gebruik je in Nederland voor g?", "9,81 N/kg", ["1,0 N/kg", "98,1 N/kg", "0,981 N/kg"],
      "g = 9,81 N/kg (gemiddeld in Nederland)."),
    M("In welke eenheid staat de arm r in de hefboomwet in het boek?", "meter (m)", ["newton (N)", "kilogram (kg)", "N/kg"],
      "F in newton, r in meter. Gebruik je cm, doe dat dan aan beide kanten."),
    M("Wat betekent het teken ≙ bij een krachtenschaal?", "komt overeen met", ["is gelijk aan", "is groter dan", "is ongeveer"],
      "1,0 cm ≙ 10 N: 1 cm pijllengte komt overeen met 10 N."),
    M("Op een wip zit een zwaar en een licht kind in evenwicht. Wie zit het verst van het draaipunt?", "Het lichte kind",
      ["Het zware kind", "Allebei even ver", "Dat hangt van de lengte van de wip af"],
      "Bij de kleinste kracht hoort de grootste arm."),
    M("Bij een basculebrug zie je het contragewicht als …", "de spierkracht", ["de werkkracht", "het draaipunt", "de werklijn"],
      "Het contragewicht is de spierkracht, de zwaartekracht op het wegdek de werkkracht."),
    M("Waar ligt het zwaartepunt van het wegdek van een basculebrug ongeveer?", "In het midden van het wegdek",
      ["Bij het draaipunt", "Aan het uiteinde van het wegdek", "Onder het contragewicht"],
      "Het zwaartepunt ligt bij het wegdek en bij het contragewicht ongeveer in het midden."),
    M("Waarom valt g weg als je een wip met twee massa's uitrekent?", "Hij staat aan beide kanten van de hefboomwet",
      ["Omdat g op een wip nul is", "Omdat je g altijd mag weglaten", "Omdat kinderen geen zwaartekracht hebben"],
      "m1 · g · r1 = m2 · g · r2 → g deel je aan beide kanten weg: m1 · r1 = m2 · r2."),
    M("Wat geef je met een krachtenschaal aan?", "Hoeveel newton elke centimeter pijllengte is",
      ["Hoe zwaar een voorwerp in kg is", "Waar het draaipunt zit", "Hoe lang de arm is"],
      "Een krachtenschaal geeft aan met hoeveel newton iedere centimeter pijllengte overeenkomt."),
    M("Je wilt een kracht van 125 N naar links tekenen met 1,0 cm ≙ 50 N. Hoe lang wordt de pijl?", "2,5 cm",
      ["6,25 cm", "0,4 cm", "125 cm"], "125 : 50 = 2,5 cm."),
    M("Een blokje hangt links op 7,0 cm, een ander rechts op 3,0 cm van het draaipunt (evenwicht). Welk blokje is het zwaarst?",
      "Het rechter blokje", ["Het linker blokje", "Ze zijn even zwaar", "Dat kun je niet weten"],
      "Kleinste arm → grootste kracht: het rechter blokje (3,0 cm) is zwaarder."),
    M("Een slagboom is niet in evenwicht en zakt aan de kant van de boom omlaag. Wat helpt?",
      "Het contragewicht zwaarder maken", ["Het contragewicht lichter maken", "De boom langer maken",
                                            "Het contragewicht dichter bij het draaipunt zetten"],
      "(F · r) aan de kant van het contragewicht moet groter: zwaarder of verder weg."),
]

VAST82_WO = [
    W("Als bij een hefboom de arm van de spierkracht tweemaal zo groot wordt, wordt de werkkracht ook tweemaal zo groot.", True,
      "Waar: de krachten hebben de omgekeerde verhouding van de armen."),
    W("Als de arm van de spierkracht groter wordt, heb je minder spierkracht nodig voor dezelfde werkkracht.", True,
      "Waar: grotere arm → kleinere kracht nodig."),
    W("De zwaartekracht grijpt aan in het draaipunt.", False, "Onwaar: de zwaartekracht grijpt aan in het zwaartepunt."),
    W("Een contragewicht maakt een slagboom moeilijker te openen.", False,
      "Onwaar: een contragewicht zorgt er juist voor dat hij gemakkelijk te openen is."),
    W("Fz = m · g, met m in kilogram.", True, "Waar: m in kg, g = 9,81 N/kg, Fz in N."),
    W("Een hefboom in evenwicht noem je ook een hefboom in balans.", True, "Waar: in evenwicht = in balans."),
    W("Bij evenwicht zijn de krachten links en rechts van het draaipunt altijd even groot.", False,
      "Onwaar: F · r is links en rechts gelijk, niet de krachten zelf (behalve bij gelijke armen)."),
    W("Bij een basculebrug zit het contragewicht vaak verstopt onder het wegdek.", True, "Waar: zo staat het in het boek."),
    W("Massa en zwaartekracht meet je in dezelfde eenheid.", False, "Onwaar: massa in kg, zwaartekracht in N."),
    W("Als de arm van de werkkracht vier keer zo klein is als de arm van de spierkracht, is de werkkracht vier keer zo groot.", True,
      "Waar: n keer zo kleine arm → n keer zo grote kracht."),
    W("Met een wip in evenwicht kun je de massa van iemand berekenen als je de andere massa en beide armen kent.", True,
      "Waar: m1 · r1 = m2 · r2."),
    W("In de hefboomwet mag je links cm en rechts m gebruiken.", False,
      "Onwaar: gebruik aan beide kanten dezelfde eenheid (allebei cm of allebei m)."),
]

OPEN82 = [
    O("Waarvoor dient een contragewicht?" + EEN_ZIN, ["makkelijk/gemakkelijk/evenwicht/balans/open"], 1,
      "Zodat de slagboom of brug gemakkelijk open gaat.", "Contragewicht = verzwaring voor evenwicht → gemakkelijk openen."),
    O("Hoe heet het punt waar de zwaartekracht aangrijpt?" + EEN_ZIN, ["zwaartepunt"], 1, "Het zwaartepunt.",
      "De zwaartekracht grijpt aan in het zwaartepunt."),
    O("Wanneer is een hefboom in evenwicht?" + EEN_ZIN, ["gelijk/even groot/evenveel/=", "linksom/rechtsom/links/rechts/F"], 2,
      "Als F · r linksom gelijk is aan F · r rechtsom.", "Hefboomwet: (F · r)linksom = (F · r)rechtsom."),
    O("Een wip is in evenwicht. Eén kind doet een zware rugzak om. Wat moet dat kind doen om weer evenwicht te krijgen?" + EEN_ZIN,
      ["dichter/dichterbij/naar binnen/kleiner/korter/minder ver"], 1,
      "Dichter bij het draaipunt gaan zitten.", "Grotere kracht → kleinere arm nodig: dichter bij het draaipunt."),
    O("Wat is de eerste stap als je met de hefboomwet een kracht uitrekent?" + EEN_ZIN,
      ["keer/vermenigvuldig/F · r/F·r/maal/×/kant"], 1,
      "F keer r uitrekenen aan de kant waar je alles weet.", "Stap 1: F · r bekende kant; stap 2: delen door de andere arm."),
    O("Wat doe je eerst als een massa in gram gegeven is en je Fz wilt berekenen?" + EEN_ZIN, ["kg/kilogram/1000/omreken"], 1,
      "Omrekenen naar kilogram (delen door 1000).", "Fz = m · g met m in kg."),
    O("Met de krachtenschaal 1,0 cm ≙ 20 N teken je een pijl van 3,0 cm. Hoe groot is die kracht?" + EEN_ZIN, ["60"], 1,
      "60 N.", "3,0 · 20 = 60 N: elke cm pijllengte komt overeen met 20 N."),
    O("Hoe bereken je de massa als je de zwaartekracht weet?" + EEN_ZIN, ["delen/deel/gedeeld/:/door"], 1,
      "Zwaartekracht delen door g (9,81 N/kg).", "Fz = m · g, dus m = Fz / g."),
    O("Waarom kun je een basculebrug onder elke hoek stilzetten?" + EEN_ZIN, ["evenwicht/balans/contragewicht"], 1,
      "Het contragewicht en het wegdek houden elkaar in evenwicht.", "Contragewicht ↔ wegdek in evenwicht."),
    O("Wat gebeurt er met de werkkracht als je een hefboom verder van het draaipunt vastpakt (zelfde spierkracht)?" + EEN_ZIN,
      ["groter/groot/meer/toe/sterker"], 1,
      "De werkkracht wordt groter.", "Grotere arm van de spierkracht → grotere werkkracht."),
]

# ---------------------------------------------------------------- plannen
POOL = {
    "8.1": {"mc": [q81_soort, q81_groter, q81_vergroot, q81_fig_draai, q81_fig_groter],
            "wo": [q81_wo_tool, q81_wo_groter, q81_wo_arm_cijfers],
            "in": [q81_in_keer, q81_in_arm_fig],
            "vast_mc": VAST81_MC, "vast_wo": VAST81_WO, "open": OPEN81},
    "8.2": {"mc": [q82_fz, q82_fz_gram, q82_m, q82_schaal_n, q82_schaal_massa, q82_keer, q82_keer_verkl, q82_wet_mc,
                   q82_stappen, q82_wip_mc, q82_wip_cm, q82_slagboom, q82_linksom],
            "wo": [q82_wo_keer, q82_wo_wet, q82_wo_verdubbel],
            "in": [q82_fz_in, q82_m_in, q82_schaal_cm, q82_wet_in, q82_arm, q82_wip_in, q82_slagboom_afstand, q82_fz_slagboom],
            "vast_mc": VAST82_MC, "vast_wo": VAST82_WO, "open": OPEN82},
}

GEZIEN = set()


def uniek(maker, r, wil=None):
    for _ in range(300):
        q = maker(r)
        qs = q if isinstance(q, list) else [q]
        if wil is not None and qs[0].get("antwoord") is not wil:
            continue
        if all(x["vraag"] not in GEZIEN for x in qs):
            GEZIEN.update(x["vraag"] for x in qs)
            return q
    raise SystemExit(f"geen unieke vraag: {maker.__name__}")


def bouw(par, t, vast_mc, vast_wo):
    """10 mc · 6 w-o (3 waar/3 onwaar) · 3 invul · 1 open."""
    P = POOL[par]
    r = random.Random(f"nat-h8-{par}-{t}")
    CTX_GEBRUIKT.clear()
    vr = []
    # mc: 2 vaste (of zoveel er nog zijn) + rest gegenereerd, elke template hoogstens 1× per toets waar mogelijk
    for _ in range(2):
        if vast_mc:
            vr.append(dict(vast_mc.pop()))
    tmpl = P["mc"][:]
    r.shuffle(tmpl)
    i = 0
    while sum(v["type"] == "mc" for v in vr) < 10:
        mk = tmpl[i % len(tmpl)]
        i += 1
        if mk is q82_stappen and sum(v["type"] == "mc" for v in vr) > 8:
            continue
        q = uniek(mk, r)
        vr.extend(q if isinstance(q, list) else [q])
    # w-o: vaste waar/onwaar eerst, aangevuld met templates
    wo = []
    for wil in (True, False):
        for k in range(len(vast_wo) - 1, -1, -1):
            if sum(v["antwoord"] is wil for v in wo) >= 1:
                break
            if vast_wo[k]["antwoord"] is wil:
                wo.append(dict(vast_wo.pop(k)))
    for wil in (True, False):
        j = 0
        while sum(v["antwoord"] is wil for v in wo) < 3:
            wo.append(uniek(P["wo"][(t + j) % len(P["wo"])], r, wil))
            j += 1
    vr += wo
    ins = P["in"][:]
    r.shuffle(ins)
    for k in range(3):
        vr.append(uniek(ins[k % len(ins)], r))
    vr.append(dict(P["open"][t]))
    for v in vr:
        GEZIEN.add(v["vraag"])
    # volgorde mengen (mc-posities regelt plaats()); stap 2 direct na stap 1
    r.shuffle(vr)
    paar = [v for v in vr if v.get("_stap") == 2]
    for p2 in paar:
        vr.remove(p2)
        i1 = next(k for k, v in enumerate(vr) if v.get("_paar") == p2["_paar"])
        vr.insert(i1 + 1, p2)
    for v in vr:
        v.pop("_paar", None)
        v.pop("_stap", None)
    return vr


# ---------------------------------------------------------------- begrippen
BEGRIPPEN = [
    ("hefboom", "voorwerp met een draaipunt, bedoeld om krachten te vergroten of te verkleinen"),
    ("draaipunt", "punt waar het voorwerp om kan draaien"),
    ("werklijn", "lijn waarlangs de kracht werkt"),
    ("arm", "kortste afstand van het draaipunt tot de werklijn van de kracht"),
    ("spierkracht", "kracht die jij (met je spieren) op de hefboom uitoefent"),
    ("werkkracht", "kracht van een hefboom op een voorwerp"),
    ("aangrijpingspunt", "punt waar een kracht op een voorwerp werkt"),
    ("evenwicht", "in balans"),
    ("hefboomwet", "kracht × arm is bij een hefboom linksom en rechtsom aan elkaar gelijk"),
    ("zwaartepunt", "punt waar de zwaartekracht aangrijpt"),
    ("contragewicht", "verzwaring die ervoor zorgt dat een brug of een slagboom gemakkelijk te openen is"),
    ("krachtenschaal", "geeft aan met hoeveel newton iedere centimeter pijllengte overeenkomt"),
    ("omgekeerd evenredig verband", "als de ene grootheid n keer zo groot wordt, wordt de andere n keer zo klein"),
]

THEORIE = (
    "<h3>Begrippen §8.1 Hefbomen &amp; §8.2 Rekenen aan hefbomen</h3>"
    "<p>Uit het overzicht van Hoofdstuk 8 (Krachten gebruiken). Ken deze begrippen en formules uit je hoofd.</p>"
    "<div class='formule-box'><strong>Formules</strong><br>"
    "• F<sub>z</sub> = m · g &nbsp;(F<sub>z</sub> in N, m in kg, g = 9,81 N/kg)<br>"
    "• Hefboomwet: (F · r)<sub>linksom</sub> = (F · r)<sub>rechtsom</sub> &nbsp;(F in N, r in m — of aan beide kanten cm)</div>"
    "<table class='begrippen-tabel'><tr><th>Begrip</th><th>Omschrijving</th></tr>"
    + "".join(f"<tr><td><b>{b}</b></td><td>{o}</td></tr>" for b, o in BEGRIPPEN) + "</table>"
    "<div class='info-box let-op'><span class='kop'>Onthoud</span>"
    "Bij een hefboom hoort de kleinste kracht bij de grootste arm. Is de arm van de werkkracht n keer zo klein als de arm "
    "van de spierkracht, dan is de werkkracht n keer zo groot. Pincet: arm werkkracht groter → werkkracht kleiner.</div>"
)


TOETS_INVUL = ("krachtenschaal", "aangrijpingspunt", "zwaartepunt")


def begrip_vragen():
    """Onderwerp-oefenvragen + begrippentoets (alleen begrippen)."""
    r = random.Random("nat-h8-begrippen")
    namen = [b for b, _ in BEGRIPPEN]
    mc = []
    for b, o in BEGRIPPEN:
        pool = [x for x in namen if x != b and (b in TOETS_INVUL or x not in TOETS_INVUL)]
        fout = r.sample(pool, 3)
        mc.append(M(f"Welk begrip hoort bij: “{o}”?", b, fout, f"{b.capitalize()}: {o}."))
    wo = [
        W("Het zwaartepunt is het punt waar een hefboom om kan draaien.", False, "Onwaar: dat is het draaipunt. In het zwaartepunt grijpt de zwaartekracht aan."),
        W("De werkkracht is de kracht van een hefboom op een voorwerp.", True, "Waar: werkkracht = kracht van een hefboom op een voorwerp."),
        W("Een contragewicht is een verzwaring die een slagboom gemakkelijk te openen maakt.", True, "Waar: zo staat het contragewicht in het overzicht."),
        W("De arm is de lengte van de krachtpijl.", False, "Onwaar: de arm is de kortste afstand van het draaipunt tot de werklijn."),
        W("Evenwicht betekent: in balans.", True, "Waar: een hefboom in evenwicht is in balans."),
        W("De werklijn is de kortste afstand van het draaipunt tot de kracht.", False, "Onwaar: dat is de arm. De werklijn is de lijn waarlangs de kracht werkt."),
        W("Een krachtenschaal geeft aan hoeveel newton één centimeter pijllengte is.", True, "Waar: bijvoorbeeld 1,0 cm ≙ 10 N."),
        W("Fz = m · g geeft de zwaartekracht in newton.", True, "Waar: Fz in N, m in kg, g = 9,81 N/kg."),
        W("In Nederland is g gemiddeld 9,81 N/kg.", True, "Waar: g = 9,81 N/kg (gemiddeld in Nederland)."),
        W("De hefboomwet zegt: de krachten links en rechts zijn altijd gelijk.", False, "Onwaar: kracht × arm is linksom en rechtsom gelijk, niet de krachten zelf."),
    ]
    inv = [
        I("Hoe heet het punt waar een voorwerp om kan draaien?", "draaipunt|het draaipunt", "Draaipunt: punt waar het voorwerp om kan draaien."),
        I("Hoe heet de verzwaring bij een slagboom die zorgt dat hij gemakkelijk opengaat?", "contragewicht|het contragewicht|een contragewicht", "Contragewicht: verzwaring voor evenwicht."),
        I("Hoe heet de lijn waarlangs een kracht werkt?", "werklijn|de werklijn", "Werklijn: lijn waarlangs de kracht werkt."),
        I("Hoe heet de schaal die zegt met hoeveel newton elke centimeter pijllengte overeenkomt?", "krachtenschaal|de krachtenschaal|een krachtenschaal", "Krachtenschaal: bijvoorbeeld 1,0 cm ≙ 10 N."),
        I("Hoe heet het punt waar een kracht op een voorwerp werkt?", "aangrijpingspunt|het aangrijpingspunt", "Aangrijpingspunt: daar begint de krachtpijl."),
        I("Hoe heet het punt waarin de zwaartekracht op een voorwerp aangrijpt?", "zwaartepunt|het zwaartepunt", "Zwaartepunt: daar grijpt de zwaartekracht aan."),
        I("Hoe heet de kortste afstand van het draaipunt tot de werklijn van een kracht?", "arm|de arm", "Arm: kortste afstand draaipunt–werklijn."),
        I("Hoe heet de kracht van een hefboom op een voorwerp?", "werkkracht|de werkkracht", "Werkkracht: kracht van de hefboom op het voorwerp."),
        I("Hoe heet de kracht die jij met je spieren op een hefboom uitoefent?", "spierkracht|de spierkracht", "Spierkracht: de kracht van jouw spieren."),
    ]
    op = [
        O("Noem een gereedschap uit het boek dat als hefboom werkt." + EEN_ZIN,
          ["tang/schaar/notenkraker/flessenopener/opener/klauwhamer/hamer/pincet/kruiwagen/wip/kurkentrekker"], 1,
          "Bijvoorbeeld een nijptang of een notenkraker.", "Nijptang, takkenschaar, notenkraker, flessenopener, klauwhamer, pincet…"),
        O("Wat gebeurt er met de werkkracht als de arm van de werkkracht kleiner wordt (zelfde spierkracht en arm spierkracht)?" + EEN_ZIN,
          ["groter/groot/meer/toe/sterker"], 1,
          "De werkkracht wordt groter.", "Kleinere arm → grotere kracht (omgekeerd evenredig)."),
    ]
    return mc, wo, inv, op


def schrijf(datadir, naam, kop, functie, obj):
    with open(os.path.join(datadir, naam), "w", encoding="utf-8") as f:
        f.write(kop + f"DURU.{functie}(" + json.dumps(obj, ensure_ascii=False, indent=2) + ");\n")


def kopregel(titel):
    return (f"/* =========================================================\n   Duru's Natuurkunde (HAVO 3) — {titel}\n"
            f"   Gegenereerd door tools/gen_natuurkunde_h8_hefbomen.py\n"
            f"   ========================================================= */\n")


def check(vr, naam):
    n_lang, tot = langste_aandeel(vr)
    n_kort, _ = kortste_aandeel(vr)
    t = [v["type"] for v in vr]
    print(f"{naam}: {t.count('mc')} mc / {t.count('waaronwaar')} w-o / {t.count('invul')} invul / {t.count('open')} open · "
          f"langste {n_lang}/{tot}, kortste {n_kort}/{tot}")
    return n_lang / tot <= 0.4 and n_kort / tot <= 0.4


def main():
    datadir = sys.argv[1] if len(sys.argv) > 1 else ROOT
    rng = random.Random("natuurkunde_h8_hefbomen")
    nr = 123
    titels = {"8.1": ("§8.1 Hefbomen", "🪚"), "8.2": ("§8.2 Rekenen aan hefbomen", "⚖️")}
    for par in ("8.1", "8.2"):
        vast_mc = POOL[par]["vast_mc"][:]
        vast_wo = POOL[par]["vast_wo"][:]
        random.Random(f"vast-{par}").shuffle(vast_mc)
        random.Random(f"vast-{par}-wo").shuffle(vast_wo)
        for t in range(10):
            vr = bouw(par, t, vast_mc, vast_wo)
            assert len(vr) == 20
            for poging in range(200):
                kand = plaats([dict(v) for v in vr], rng)
                if check(kand, f"examen_{nr}") if poging == 199 else (
                        langste_aandeel(kand)[0] / 10 <= 0.4 and kortste_aandeel(kand)[0] / 10 <= 0.4):
                    break
            else:
                raise SystemExit(f"examen_{nr}: juiste optie te vaak langste/kortste")
            check(kand, f"examen_{nr}")
            titel = f"Toets {nr} — {titels[par][0]} — Toets {'ABCDEFGHIJ'[t]}"
            ex = {"id": f"ex-h3-natuurkunde-{nr}", "hoofdstuk": 8, "paragraaf": par, "titel": titel,
                  "vak": "Natuurkunde · HAVO 3 (H8)", "icoon": titels[par][1], "duurMin": 30, "vragen": kand}
            schrijf(datadir, f"examen_{nr}.js", kopregel(titel), "registerExamen", ex)
            nr += 1
        print(f"{par}: vaste mc over {len(vast_mc)}, vaste w-o over {len(vast_wo)}")

    # begrippen: onderwerp (oefenen) + begrippentoets 143
    mc, wo, inv, op = begrip_vragen()
    mc_on = [v for v, (b, _) in zip(mc, BEGRIPPEN) if b in TOETS_INVUL]
    mc_toets = [v for v, (b, _) in zip(mc, BEGRIPPEN) if b not in TOETS_INVUL]
    on = {"id": "h8-begrippen", "hoofdstuk": 8, "paragraaf": "8.0",
          "titel": "Kernbegrippen §8.1–§8.2 — Hefbomen", "korteUitleg": "Begrippen en formules van §8.1 Hefbomen en §8.2 Rekenen aan hefbomen.",
          "icoon": "🔑", "kleur": "h8-thema", "theorie": THEORIE,
          "vragen": [dict(v) for v in mc_on] + [dict(wo[i]) for i in (0, 1, 2, 4, 6)] + [
              {"type": "invoer", "vraag": v["vraag"], "antwoord": v["antwoord"], "uitleg": v["uitleg"]} for v in inv if v["antwoord"].split("|")[0] not in TOETS_INVUL][:3]}
    on["vragen"] = plaats(on["vragen"], random.Random("on"))
    schrijf(datadir, "h8_begrippen.js", kopregel("Kernbegrippen §8.1–§8.2"), "register", on)
    inv_toets = [v for v in inv if v["antwoord"].split("|")[0] in TOETS_INVUL]
    toets = mc_toets + [wo[i] for i in (7, 8, 3, 5, 9)] + inv_toets + op
    assert len(toets) == 20, len(toets)
    for _ in range(500):
        kand = plaats([dict(v) for v in toets], rng)
        if langste_aandeel(kand)[0] / max(1, langste_aandeel(kand)[1]) <= 0.4 and \
                kortste_aandeel(kand)[0] / max(1, kortste_aandeel(kand)[1]) <= 0.4:
            break
    check(kand, "examen_143")
    titel = "Toets 143 — Begrippentoets §8.1–§8.2 Hefbomen"
    ex = {"id": "ex-h3-natuurkunde-143", "hoofdstuk": 8, "paragraaf": "8.0", "titel": titel,
          "vak": "Natuurkunde · HAVO 3 (H8)", "icoon": "🔑", "duurMin": 20, "vragen": kand}
    schrijf(datadir, "examen_143.js", kopregel(titel), "registerExamen", ex)


if __name__ == "__main__":
    main()
