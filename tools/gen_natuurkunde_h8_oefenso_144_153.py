#!/usr/bin/env python3
"""Natuurkunde HAVO 3 · H8 — 10 toetsen in de stijl van 'Oefen SO 8.1 en 8.2' (foto's docent, 2026-12-07).
ex-h3-natuurkunde-144…153, hoofdstuk 8, paragraaf 'mix'.

De SO: juist/onjuist (pincet-armen, arm n× → kracht, arm meten), begrippen (werklijn, arm ⟂ werklijn),
kruiwagen (Fz = m·g → hefboomwet → armen redeneren → last dichter bij het wiel), stoeptegel/koevoet (minimale arm in cm),
krachtenschaal. Duru's SO: werklijn = "denkbeeldige lijn die je nooit ziet" (onvolledig), arm = "zit zoals de
zwaartekracht in het midden" (= zwaartepunt, fout), arm meten tot aangrijpingspunt 'juist' (fout bij schuine kracht),
rekenvragen 6–11 leeg. Data dun (H8: 1 toets gemaakt) → SO-dekking, zwakke begrippen vooraan, rekenen in stappen.
Opbouw: 1–2 werklijn/arm · 3–5 juist/onjuist · 6–10 kruiwagen-context · 11 koevoet · 12 krachtenschaal ·
13–19 overige §8.1/§8.2 (generatoren uit gen_natuurkunde_h8_hefbomen) · 20 open.  10 mc / 6 w-o (3 onwaar) / 3 invul / 1 open.
Alleen boektermen (geen moment/Nm), g = 9,81 N/kg. ⚠️ Niet opnieuw draaien op gepubliceerde id's.
"""
import json, os, random, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_natuurkunde_h8_hefbomen as H  # noqa: E402
from gen_economie_toetsen_96_115 import M, W, I, O, plaats, langste_aandeel, kortste_aandeel  # noqa: E402
from gen_natuurkunde_h1_zwakte_86_91 import EEN_ZIN, ROOT  # noqa: E402

G, n, ans, opties_num = H.G, H.n, H.ans, H.opties_num

# ---------------------------------------------------------------- 1–2 werklijn / arm (20 verschillende, 2 per toets)
BEGRIP = [
    M("Wat is de werklijn van een kracht? Kies de volledige omschrijving.", "De denkbeeldige lijn door de krachtpijl, waarlangs de kracht werkt",
      ["Een lijn die je nooit ziet en die bij geen enkele kracht of krachtpijl hoort", "De afstand van het draaipunt tot de kracht",
       "De lijn tussen het draaipunt en het zwaartepunt"],
      "De werklijn is denkbeeldig, maar hij hoort bij één kracht: je verlengt de krachtpijl. Alleen 'een lijn die je nooit ziet' is niet genoeg."),
    M("Welke omschrijving van 'de arm van een kracht' is goed?", "De kortste afstand van het draaipunt tot de werklijn",
      ["Het punt in het midden waar de zwaartekracht aangrijpt", "De lengte van de krachtpijl",
       "De afstand van het draaipunt tot het zwaartepunt"],
      "Arm = kortste (loodrechte) afstand draaipunt–werklijn. Het punt waar de zwaartekracht aangrijpt is het zwaartepunt, niet de arm."),
    M("Hoe teken je de werklijn van een kracht?", "Je verlengt de krachtpijl aan beide kanten met een stippellijn",
      ["Je trekt een lijn van het draaipunt recht naar beneden, naar de grond toe", "Je tekent een lijn loodrecht op de krachtpijl",
       "Je verbindt de twee aangrijpingspunten"], "De werklijn ligt in het verlengde van de krachtpijl."),
    M("Hoe staat de arm van een kracht op de werklijn?", "Loodrecht",
      ["Evenwijdig", "In het verlengde ervan", "Onder 45°"],
      "De arm is de kortste afstand, en die meet je altijd loodrecht op de werklijn."),
    M("Een kracht werkt schuin op een hefboom. Waar meet je de arm?", "Van het draaipunt loodrecht naar de werklijn",
      ["Van het draaipunt naar het aangrijpingspunt, langs de hefboom gemeten", "Langs de hefboom tot de pijlpunt", "Van het zwaartepunt naar de werklijn"],
      "Bij een schuine kracht is de afstand tot het aangrijpingspunt groter dan de arm; meet loodrecht op de werklijn."),
    M("Wat heeft de werklijn van een kracht te maken met de krachtpijl?", "De werklijn loopt door de krachtpijl heen",
      ["De werklijn staat loodrecht op de krachtpijl", "De werklijn begint in het draaipunt", "Niets, ze staan los van elkaar"],
      "De werklijn is de lijn waarop de krachtpijl ligt."),
    M("Welk hulpmiddel gebruik je om de arm van een kracht in een tekening te meten?", "Een geodriehoek, loodrecht op de werklijn",
      ["Een passer, vanaf het zwaartepunt", "Een krachtmeter, langs de pijl", "Een liniaal, langs de hefboom tot de pijlpunt"],
      "Met de geodriehoek meet je de loodrechte afstand van het draaipunt tot de werklijn."),
    M("Duru schrijft: 'De arm zit zoals de zwaartekracht in het midden.' Welk begrip beschrijft ze eigenlijk?", "Het zwaartepunt",
      ["De werklijn", "Het draaipunt", "De krachtenschaal"],
      "Het punt (vaak in het midden) waar de zwaartekracht aangrijpt is het zwaartepunt. De arm is een afstand: draaipunt → werklijn."),
    M("Een kracht staat loodrecht op een rechte hefboom. Hoe lang is de arm dan?",
      "Even lang als de afstand van het draaipunt tot het aangrijpingspunt",
      ["Altijd nul, want de kracht staat loodrecht", "Even lang als de krachtpijl die je hebt getekend", "Altijd precies de helft van de lengte van de hefboom, gemeten vanaf het draaipunt"],
      "Staat de kracht loodrecht op de hefboom, dan valt de loodrechte afstand samen met de afstand tot het aangrijpingspunt."),
    M("Wat is het verschil tussen de werklijn en de arm?", "De werklijn is een lijn langs de kracht, de arm is een afstand vanaf het draaipunt",
      ["Er is geen verschil: het zijn gewoon twee verschillende namen voor precies hetzelfde", "De arm is een lijn langs de kracht, de werklijn een afstand",
       "De werklijn hoort bij het draaipunt, de arm bij het zwaartepunt"],
      "Werklijn: lijn waarlangs de kracht werkt. Arm: kortste afstand van het draaipunt tot die werklijn."),
    M("Je draait dezelfde kracht schuiner, maar hij grijpt op hetzelfde punt aan. Wat gebeurt er met de arm?", "De arm wordt kleiner",
      ["De arm wordt groter", "De arm blijft gelijk", "De arm wordt nul"],
      "De werklijn komt dichter bij het draaipunt te liggen, dus de loodrechte afstand wordt kleiner."),
    M("Wanneer is de arm van een kracht nul?", "Als de werklijn door het draaipunt gaat",
      ["Als de kracht heel klein is", "Als de kracht loodrecht op de hefboom staat", "Als de krachtpijl kort is"],
      "Gaat de werklijn door het draaipunt, dan is de afstand van draaipunt tot werklijn nul."),
    M("In welke eenheid geef je de arm van een kracht?", "In meter of centimeter", ["In newton of kilonewton", "In kilogram", "In N/kg"],
      "De arm is een afstand. In de hefboomwet staat r in m, of aan beide kanten in cm."),
    M("Welk woord hoort in de zin: 'De arm is de … afstand van het draaipunt tot de werklijn'?", "kortste",
      ["langste", "schuine", "gemiddelde"], "De arm is de kortste, dus loodrechte, afstand."),
    M("Waarom noem je de werklijn 'denkbeeldig'?", "Je tekent hem zelf als verlengde van de pijl; hij zit niet echt in het voorwerp",
      ["Omdat hij alleen bij de zwaartekracht hoort en bij geen enkele andere kracht in de tekening", "Omdat hij altijd door het draaipunt gaat", "Omdat je hem met een krachtmeter meet"],
      "De werklijn bestaat alleen in de tekening: het verlengde van de krachtpijl."),
    M("Een kracht werkt recht omlaag op een schuine plank. Hoe loopt de werklijn?", "Verticaal, door de krachtpijl",
      ["Langs de schuine plank", "Horizontaal, door het draaipunt", "Loodrecht op de plank"],
      "De werklijn volgt de richting van de kracht, niet die van de plank."),
    M("Bij een hefboom liggen twee werklijnen even ver van het draaipunt. Wat weet je dan van de armen?", "Ze zijn even groot, want de afstand is gelijk",
      ["De arm van de grootste kracht is het grootst", "De armen zijn allebei nul", "Dat kun je niet zeggen"],
      "Arm = afstand van het draaipunt tot de werklijn; gelijke afstand = gelijke arm."),
    M("Waar begint de krachtpijl van een kracht?", "In het aangrijpingspunt", ["In het draaipunt", "Op de werklijn van een andere kracht", "In het zwaartepunt van de hefboom"],
      "Het aangrijpingspunt is waar de kracht op het voorwerp werkt; daar begint de pijl (bij de zwaartekracht is dat het zwaartepunt)."),
    M("Je meet bij een schuine kracht van het draaipunt naar het aangrijpingspunt: 40 cm. Wat geldt voor de arm?", "De arm is kleiner dan 40 cm",
      ["De arm is precies 40 cm", "De arm is groter dan 40 cm", "De arm is 0 cm"],
      "De loodrechte afstand tot de werklijn is korter dan de schuine afstand tot het aangrijpingspunt."),
    M("Wat moet je in een tekening eerst doen voordat je de arm van een kracht kunt meten?", "De werklijn tekenen",
      ["Het zwaartepunt opzoeken", "De krachtenschaal omrekenen naar newton", "De massa berekenen"],
      "Zonder werklijn weet je niet tot waar je loodrecht moet meten."),
]

# ---------------------------------------------------------------- 3–5 juist / onjuist
ARMEN = [  # (gereedschap, arm van de werkkracht groter dan arm van de spierkracht?)
    ("een pincet", True), ("een nijptang", False), ("een takkenschaar", False), ("een notenkraker", False),
    ("een kruiwagen", False), ("een koevoet", False), ("een flessenopener", False),
]


def j_armen(k, r):
    tool, werk_groter = ARMEN[k % len(ARMEN)]
    zeg_werk = (k // len(ARMEN)) % 2 == 0
    waar = werk_groter if zeg_werk else not werk_groter
    a, b = ("werkkracht", "spierkracht") if zeg_werk else ("spierkracht", "werkkracht")
    uit = ("Bij een pincet zit de spierkracht tussen draaipunt en werkkracht: de arm van de werkkracht is groter, dus de werkkracht is kleiner."
           if tool == "een pincet" else f"Bij {tool} grijpt je hand aan het lange uiteinde aan: de arm van de spierkracht is groter, dus de werkkracht is groter.")
    return W(f"Bij {tool} is de arm van de {a} groter dan de arm van de {b}.", waar, ("Juist. " if waar else "Onjuist. ") + uit)


KEER = {2: "2 keer", 3: "3 keer", 4: "4 keer", 5: "5 keer"}


def j_keer(k, r):
    m = [2, 3, 4, 5][k % 4]
    soort = [("de spierkracht die je nodig hebt (zelfde werkkracht)", "klein", True),
             ("de werkkracht", "klein", False),
             ("de werkkracht (zelfde spierkracht)", "groot", True),
             ("de spierkracht die je nodig hebt (zelfde werkkracht)", "groot", False)][(k + k // 4) % 4]
    wat, richting, waar = soort
    return W(f"Als je de arm van de spierkracht {KEER[m]} zo groot maakt, wordt {wat} {KEER[m]} zo {richting}.", waar,
             ("Juist. " if waar else "Onjuist. ") + f"Kleinste kracht hoort bij de grootste arm: {m} keer zo grote arm van de spierkracht → "
             f"spierkracht {m} keer zo klein (zelfde werkkracht), óf werkkracht {m} keer zo groot (zelfde spierkracht). "
             "De werkkracht wordt nooit kleiner als jouw arm groter wordt.")


J_ARM = [
    W("De arm van een kracht is altijd de afstand van het draaipunt tot het aangrijpingspunt, ook bij een schuine kracht.", False,
      "Onjuist. De arm meet je van het draaipunt loodrecht tot de werklijn; bij een schuine kracht is dat korter dan de afstand tot het aangrijpingspunt."),
    W("De arm van een kracht meet je loodrecht op de werklijn.", True, "Juist. De arm is de kortste afstand, dus loodrecht."),
    W("De arm van een kracht is even lang als de krachtpijl.", False, "Onjuist. De pijllengte is de grootte van de kracht; de arm is een afstand draaipunt–werklijn."),
    W("De werklijn van een kracht loopt door de krachtpijl.", True, "Juist. De werklijn is het (denkbeeldige) verlengde van de krachtpijl."),
    W("Staat een kracht loodrecht op een rechte hefboom, dan is de arm de afstand van het draaipunt tot het aangrijpingspunt.", True,
      "Juist. Alleen dan vallen die twee afstanden samen."),
    W("De arm van een kracht staat evenwijdig aan de werklijn.", False, "Onjuist. De arm staat loodrecht op de werklijn."),
    W("De werklijn en de arm zijn twee namen voor hetzelfde.", False, "Onjuist. De werklijn is een lijn langs de kracht, de arm een afstand vanaf het draaipunt."),
    W("Gaat de werklijn van een kracht door het draaipunt, dan is de arm nul.", True, "Juist. De afstand van het draaipunt tot de werklijn is dan nul."),
    W("Een schuine kracht heeft een kleinere arm dan dezelfde kracht loodrecht op hetzelfde punt.", True,
      "Juist. De werklijn ligt dan dichter bij het draaipunt."),
    W("Het zwaartepunt van een hefboom is hetzelfde als de arm van de zwaartekracht.", False,
      "Onjuist. Het zwaartepunt is een punt (waar Fz aangrijpt); de arm is de afstand van het draaipunt tot de werklijn van Fz."),
]

# ---------------------------------------------------------------- 6–10 kruiwagen-context
ART = {'zand': 'het', 'stenen': 'de', 'aarde': 'de', 'tegels': 'de', 'grind': 'het', 'brandhout': 'het', 'compost': 'de', 'cementzakken': 'de', 'bladeren': 'de', 'bakstenen': 'de'}
CTX = [  # (wie, wat, last)
    ("Sanne", "een kruiwagen met zand", "zand"), ("Daan", "een kruiwagen met stenen", "stenen"),
    ("Noor", "een kruiwagen met aarde", "aarde"), ("Ruben", "een kruiwagen met tegels", "tegels"),
    ("Lotte", "een kruiwagen met grind", "grind"), ("Milan", "een kruiwagen met brandhout", "brandhout"),
    ("Emma", "een kruiwagen met compost", "compost"), ("Sem", "een kruiwagen met cementzakken", "cementzakken"),
    ("Fleur", "een kruiwagen met bladeren en takken", "bladeren"), ("Bram", "een kruiwagen met bakstenen", "bakstenen"),
]
KRUI = [(60, 0.40, 1.20), (75, 0.50, 1.50), (90, 0.40, 1.60), (64, 0.45, 1.35), (85, 0.30, 1.20),
        (72, 0.50, 1.25), (96, 0.35, 1.40), (55, 0.60, 1.50), (68, 0.40, 1.36), (100, 0.45, 1.50)]


def kruiwagen(k):
    wie, wat, last = CTX[k]
    lw = ART[last] + ' ' + last
    m, rz, rs = KRUI[k]
    fz = m * G
    F = fz * rz / rs
    kop = (f"{wie} tilt {wat}. Het draaipunt is de as van het wiel. De kruiwagen met {last} heeft een massa van {m} kg. "
           f"Het zwaartepunt ligt (horizontaal gemeten) {n(rz)} m van de as. {wie} tilt de handvatten recht omhoog op {n(rs)} m van de as. "
           f"De kruiwagen is in evenwicht.")
    g, f = opties_num(n(fz, 1), [n(fz / 2, 1), n(fz * 2, 1), n(m / G, 2)], "N")
    q6 = M(kop + " Bereken de zwaartekracht op de kruiwagen (g = 9,81 N/kg).", g, f,
           f"Formule: Fz = m · g. Ingevuld: Fz = {m} · 9,81. Antwoord: Fz = {n(fz, 1)} N.")
    g, f = opties_num(n(fz * rz, 1), [n(fz * rs, 1), n(fz / rz, 1), n(m * rz, 1)], "N·m")
    q7 = M(kop + f" Stap 1 van de hefboomwet: de zwaartekracht is {n(fz, 1)} N. Hoe groot is F · r van de zwaartekracht?", g, f,
           f"F · r = {n(fz, 1)} · {n(rz)} = {n(fz * rz, 1)} N·m. Gebruik de arm van de zwaartekracht ({n(rz)} m), niet die van {wie}.")
    q8 = I(kop + f" Stap 2: F · r van de zwaartekracht is {n(fz * rz, 1)} N·m. Bereken met de hefboomwet de kracht van {wie} in N.",
           ans(round(F, 1), "N"),
           f"Formule: Fz · rz = F · r. Ingevuld: {n(fz, 1)} · {n(rz)} = F · {n(rs)}. Antwoord: F = {n(fz * rz, 1)} / {n(rs)} = {n(F, 1)} N.")
    q9 = M(kop + f" Heeft {wie} minder of meer kracht nodig dan wanneer {wie} {lw} direct zou optillen?",
           f"Minder, want de arm van {wie} ({n(rs)} m) is groter dan de arm van de zwaartekracht ({n(rz)} m)",
           [f"Meer, want de arm van {wie} ({n(rs)} m) is groter dan de arm van de zwaartekracht ({n(rz)} m), dus moet {wie} harder duwen",
            f"Evenveel, want de massa van de kruiwagen met {last} blijft precies gelijk", "Minder, want het wiel draagt de hele kruiwagen"],
           f"Kleinste kracht ↔ grootste arm. {wie} heeft de grootste arm, dus een kleinere kracht dan Fz ({n(F, 1)} N < {n(fz, 1)} N).")
    q10 = M(kop + f" {wie} legt {lw} meer naar voren, dichter bij het wiel. Wat gebeurt er met de kracht die {wie} moet uitoefenen?",
            "Die wordt kleiner, want de arm van de zwaartekracht wordt kleiner",
            ["Die wordt groter, want de arm van de zwaartekracht wordt dan juist kleiner", "Die blijft gelijk, want de massa verandert niet",
             "Die wordt kleiner, want de zwaartekracht wordt kleiner"],
            "Fz blijft gelijk, maar rz wordt kleiner → Fz · rz kleiner → bij dezelfde arm van de handvatten is minder kracht nodig.")
    return [q6, q7, q8, q9, q10], F


# ---------------------------------------------------------------- 11 koevoet / stoeptegel, 12 krachtenschaal
KOEVOET = [  # (ding, wie, Fw, rw cm, Fmax)
    ("een stoeptegel optillen met een koevoet", "De stratenmaker", 1500, 6.0, 300),
    ("een putdeksel optillen met een koevoet", "De gemeentewerker", 1800, 5.0, 250),
    ("een spijker uit een balk trekken met een klauwhamer", "De timmerman", 1200, 3.0, 200),
    ("een kist openwrikken met een breekijzer", "Opa", 1600, 4.0, 320),
    ("een stoeprand optillen met een koevoet", "De stratenmaker", 2400, 5.0, 400),
    ("een dekplaat optillen met een koevoet", "De loodgieter", 2000, 6.0, 300),
    ("een spijker uit een plank trekken met een klauwhamer", "Vader", 900, 2.5, 150),
    ("een tegel losmaken met een koevoet", "De tuinman", 1400, 4.5, 350),
    ("een deksel van een verfblik wrikken met een schroevendraaier", "Moeder", 120, 0.5, 15),
    ("een betonblok optillen met een koevoet", "De bouwvakker", 3000, 4.0, 400),
]


def koevoet(k):
    ding, wie, Fw, rw, Fmax = KOEVOET[k]
    r = Fw * rw / Fmax
    return I(f"{wie} wil {ding}. Daarvoor is een werkkracht van {Fw} N nodig. De arm van de werkkracht is {n(rw, 1)} cm. "
             f"{wie} kan een kracht van maximaal {Fmax} N uitoefenen. Bereken hoe lang de arm van de spierkracht minimaal moet zijn, in cm.",
             ans(r, "cm"),
             f"Formule: Fw · rw = Fs · rs. Ingevuld: {Fw} · {n(rw, 1)} = {Fmax} · rs. Antwoord: rs = {n(Fw * rw)} / {Fmax} = {n(r, 1)} cm. "
             "Reken aan beide kanten in cm, dan komt het antwoord ook in cm.")


SCHAAL = [(2.5, 5), (4.0, 10), (1.5, 5), (6.0, 20), (3.0, 10), (5.0, 25), (0.8, 2), (12.0, 50), (2.0, 5), (7.5, 25)]


def schaal(k):
    m, per = SCHAAL[k]
    fz = m * G
    cm = fz / per
    return I(f"Een blok heeft een massa van {n(m, 1)} kg. Je tekent de zwaartekracht op het blok met de krachtenschaal 1 cm ≙ {per} N. "
             f"Bereken hoe lang de pijl wordt, in cm (één decimaal).", ans(round(cm, 1), "cm"),
             f"Eerst Fz = m · g = {n(m, 1)} · 9,81 = {n(fz, 2)} N. Dan pijllengte = {n(fz, 2)} : {per} = {n(cm, 1)} cm.")


# ---------------------------------------------------------------- 20 open
OPEN = [
    O("Omschrijf in je eigen woorden wat de werklijn van een kracht is." + EEN_ZIN, ["pijl/verleng", "langs/waarlangs/richting/door"], 1,
      "De denkbeeldige lijn door de krachtpijl, waarlangs de kracht werkt.", "Niet alleen 'denkbeeldig': hij hoort bij de krachtpijl."),
    O("Hoe staat de arm van een kracht ten opzichte van de werklijn?" + EEN_ZIN, ["loodrecht/haaks/90"], 1,
      "Loodrecht op de werklijn.", "De arm is de kortste afstand, dus loodrecht."),
    O("Op een wip zit een kind van 30 kg tegenover een kind van 50 kg. Wie moet het dichtst bij het draaipunt zitten?" + EEN_ZIN,
      ["zwaar/zwaarste/zwaarder"], 1, "Het zwaarste kind, want bij de grootste kracht hoort de kleinste arm.", "Kleinste kracht ↔ grootste arm."),
    O("Een massa staat in gram. Wat doe je eerst voordat je Fz = m · g invult?" + EEN_ZIN, ["1000/kilogram/kg"], 1,
      "Omrekenen naar kilogram: delen door 1000.", "In Fz = m · g staat m in kg."),
    O("Waarom pak je een koevoet aan het uiteinde vast?" + EEN_ZIN, ["arm/lang/ver/groot", "minder/kleiner/makkelijk/groter"], 2,
      "Dan is de arm van je spierkracht zo groot mogelijk, dus heb je minder kracht nodig.", "Grote arm spierkracht → kleine spierkracht nodig."),
    O("Hoe vind je in een tekening de arm van een schuine kracht?" + EEN_ZIN, ["werklijn/verleng", "loodrecht/haaks/geodriehoek"], 2,
      "Werklijn tekenen en dan loodrecht van het draaipunt naar de werklijn meten.", "Eerst werklijn, dan loodrecht meten."),
    O("Wat zegt de hefboomwet?" + EEN_ZIN, ["linksom/rechtsom/gelijk", "arm/r"], 2,
      "Kracht × arm linksom is gelijk aan kracht × arm rechtsom.", "(F · r)linksom = (F · r)rechtsom."),
    O("Waarom is bij een pincet de werkkracht kleiner dan de spierkracht?" + EEN_ZIN, ["arm/verder/groter", "werk/punt/top"], 2,
      "De arm van de werkkracht is groter dan de arm van de spierkracht.", "Grotere arm → kleinere kracht."),
    O("Een krachtpijl is 3 cm lang bij de schaal 1 cm ≙ 20 N. Leg uit hoe je de kracht berekent." + EEN_ZIN, ["keer/×/x/vermenigvuldig", "60"], 1,
      "Je doet 3 × 20 = 60 N.", "Kracht = pijllengte × schaal."),
    O("Wat is het verschil tussen het zwaartepunt en de arm van de zwaartekracht?" + EEN_ZIN, ["punt", "afstand/werklijn/draaipunt"], 2,
      "Het zwaartepunt is een punt waar Fz aangrijpt; de arm is de afstand van het draaipunt tot de werklijn van Fz.",
      "Punt ≠ afstand."),
]


def bestaande():
    tmp = tempfile.mktemp(suffix=".json")
    subprocess.run(["node", "tools/dump_examens.js", tmp, "havo3/natuurkunde/js/data"], check=True, capture_output=True)
    return {v["vraag"] for e in json.load(open(tmp)).values() for v in e["vragen"]}


def bouw(k):
    for poging in range(50):   # opnieuw als een invul-antwoord toevallig in een andere vraag staat
        voor = set(H.GEZIEN)
        try:
            vr = _bouw(k, poging)
        except SystemExit:
            vr = None
        if vr:
            lek = [v["antwoord"].split("|")[-1] for v in vr if v["type"] == "invul"]
            if not any(a in w["vraag"] for a in lek for w in vr if w["type"] != "invul" or a not in w["antwoord"]):
                return vr
        H.GEZIEN.clear(); H.GEZIEN.update(voor)   # afgekeurde poging telt niet als 'gezien'
    raise SystemExit(f"lek {k}")


def _bouw(k, poging):
    r = random.Random(f"nat-h8-oefenso-{k}-{poging}")
    H.CTX_GEBRUIKT.clear()
    vr = [dict(BEGRIP[2 * k]), dict(BEGRIP[2 * k + 1])]
    vr += [j_armen(k, r), j_keer(k, r), dict(J_ARM[k])]
    kw, _ = kruiwagen(k)
    vr += kw + [koevoet(k), schaal(k)]
    for x in vr:
        H.GEZIEN.add(x["vraag"])
    mcpool = [H.q81_groter, H.q81_fig_groter, H.q81_soort, H.q82_wet_mc, H.q82_wip_mc, H.q82_slagboom, H.q82_keer,
              H.q82_keer_verkl, H.q82_schaal_n, H.q81_fig_draai, H.q82_linksom]
    r.shuffle(mcpool)
    vr += [H.uniek(mk, r) for mk in mcpool[:4]]
    nf = sum(v["type"] == "waaronwaar" and v["antwoord"] is False for v in vr)
    wopool = [H.q81_wo_arm_cijfers, H.q82_wo_wet, H.q82_wo_verdubbel, H.q81_wo_groter]
    wils = [False] * (3 - nf) + [True] * nf
    vr += [H.uniek(wopool[(k + j) % 4], r, wil) for j, wil in enumerate(wils)]
    vr.append(dict(OPEN[[6, 7, 8, 4, 2, 3, 0, 1, 5, 9][k]]))   # geen overlap met vraag 1–2 en 9–10
    return vr


def main():
    H.GEZIEN.update(bestaande())
    rng = random.Random("natuurkunde_h8_oefenso")
    for k in range(10):
        nr = 144 + k
        vr = bouw(k)
        t = [v["type"] for v in vr]
        assert (len(vr), t.count("mc"), t.count("waaronwaar"), t.count("invul"), t.count("open")) == (20, 10, 6, 3, 1), (nr, t)
        assert sum(v["type"] == "waaronwaar" and v["antwoord"] is False for v in vr) == 3, nr
        for _ in range(500):
            kand = plaats([dict(v) for v in vr], rng)
            if langste_aandeel(kand)[0] / 10 <= 0.4 and kortste_aandeel(kand)[0] / 10 <= 0.4:
                break
        else:
            raise SystemExit(f"examen_{nr}: juiste optie te vaak langste/kortste")
        H.check(kand, f"examen_{nr}")
        titel = f"Toets {nr} — Oefen SO §8.1 + §8.2 — Toets {'ABCDEFGHIJ'[k]}"
        ex = {"id": f"ex-h3-natuurkunde-{nr}", "hoofdstuk": 8, "paragraaf": "mix", "titel": titel,
              "vak": "Natuurkunde · HAVO 3 (H8)", "icoon": "🛞", "duurMin": 30, "vragen": kand}
        pad = os.path.join(ROOT, f"examen_{nr}.js")
        assert not os.path.exists(pad), pad
        H.schrijf(ROOT, f"examen_{nr}.js", H.kopregel(titel).replace("gen_natuurkunde_h8_hefbomen.py", "gen_natuurkunde_h8_oefenso_144_153.py"),
                  "registerExamen", ex)


if __name__ == "__main__":
    main()
