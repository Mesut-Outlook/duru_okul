#!/usr/bin/env python3
"""Scheikunde HAVO 3 — 5 toetsen 'isotopen + gewogen gemiddelde' ex-h3-sch-h2-163…167 (2026-12-08).
Bron: boek §2.4 (isotopen, massagetal, relatieve atoommassa = gewogen gemiddelde, Cl 0,75×35 + 0,25×37)
+ zwakte.py 2026-12-08: Duru neemt bij gewogen gemiddelde steeds het gewone midden (36, 64, 21, 10,5, 70 …)
en denkt nog dat neutronen = protonen. Die middens staan hier als afleider.
Opbouw: 1–10 gewogen gemiddelde in kleine stappen (waar ligt het → aandeel × massa → optellen → Sems fout →
schatten → omgekeerd), 11–16 isotopen/notatie/massagetal, 17–20 herhaling + open.
10 mc / 6 w-o (3 onwaar) / 3 invul / 1 open. Schrijft met mode 'x'.
"""
import importlib.util, json, os, random

HIER = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("basis", os.path.join(HIER, "gen_scheikunde_basis.py"))
B = importlib.util.module_from_spec(_s); _s.loader.exec_module(B)
M, W, I, O = B.M, B.W, B.I, B.O


def nl(x):
    s = f"{x:.2f}".rstrip("0").rstrip(".")
    return s.replace(".", ",")


def hoofd(t):
    return t[0].upper() + t[1:]


def f(p):   # aandeel als decimaal getal, zoals in het boek (0,75 / 0,60)
    return f"{p / 100:.2f}".replace(".", ",")


def gem(p1, m1, m2):
    return round(p1 / 100 * m1 + (100 - p1) / 100 * m2, 4)


# (naam, symbool, % isotoop 1, massa 1, massa 2) — isotoop 1 komt het meest voor
A = [("chloor", "Cl", 75, 35, 37), ("koper", "Cu", 70, 63, 65), ("boor", "B", 80, 11, 10),
     ("gallium", "Ga", 60, 69, 71), ("neon", "Ne", 90, 20, 22)]
assert nl(gem(75, 35, 37)) == "35,5"   # voorbeeld uit het boek


def iso(a, i):
    naam, s, p, m1, m2 = a
    return (f"{s}-{m1}", m1, p) if i == 1 else (f"{s}-{m2}", m2, 100 - p)


def zin(a):
    naam, s, p, m1, m2 = a
    return f"{naam} bestaat voor {p}% uit {s}-{m1} ({m1} u) en voor {100 - p}% uit {s}-{m2} ({m2} u)"


# 1 · waar ligt het gemiddelde?
def q_ligt(k):
    naam, s, p, m1, m2 = A[k]
    lo, hi = min(m1, m2), max(m1, m2)
    mid = nl((lo + hi) / 2)
    onder = f"Tussen {lo} en {mid} u, dichter bij {lo} u"
    boven = f"Tussen {mid} en {hi} u, dichter bij {hi} u"
    return M(f"{hoofd(zin(A[k]))}. Waar ligt de gemiddelde atoommassa van {naam}?",
             onder if m1 == lo else boven,
             [f"Precies in het midden, op {mid} u", boven if m1 == lo else onder, f"Boven {hi} u, want je telt de massa's op"],
             f"{s}-{m1} komt veel vaker voor ({p}%), dus het gemiddelde ligt dichter bij {m1} u. Het midden ({mid} u) klopt "
             "alleen als beide isotopen even vaak voorkomen (50% / 50%)")


# 2 · rest-percentage (invul)
REST = [("iridium", "Ir-191", "Ir-193", 37), ("antimoon", "Sb-121", "Sb-123", 57), ("zilver", "Ag-107", "Ag-109", 52),
        ("rubidium", "Rb-85", "Rb-87", 72), ("magnesium", "Mg-24", "Mg-25 en Mg-26 samen", 79)]


def q_rest(k):
    naam, i1, i2, p = REST[k]
    return I(f"Van alle {naam}atomen in de natuur is {p}% {i1}. De rest is {i2}. Hoeveel procent is dat? ____%",
             str(100 - p), f"Samen is het altijd 100%: 100 − {p} = {100 - p}")


# 3 · stap 1: aandeel × massa
def q_stap1(k):
    a = A[k]; naam, s, p, m1, m2 = a
    goed = p / 100 * m1
    return M(f"{hoofd(zin(a))}. Stap 1: reken het deel van {s}-{m1} uit. Wat is {f(p)} × {m1}?",
             nl(goed), [nl(p * m1), nl((100 - p) / 100 * m1), nl(m1 + p / 100)],
             f"{p}% = {f(p)} (deel door 100). {f(p)} × {m1} = {nl(goed)}")


# 4 · stap 2: optellen (andere atoomsoort dan stap 1, anders verraadt de vraag stap 1)
def q_stap2(k):
    a = A[(k + 3) % 5]; naam, s, p, m1, m2 = a
    d1, d2 = p / 100 * m1, (100 - p) / 100 * m2
    g = gem(p, m1, m2)
    return M(f"Bij {naam} ({p}% {s}-{m1}, {100 - p}% {s}-{m2}) heeft Duru al gerekend: {f(p)} × {m1} = {nl(d1)} en "
             f"{f(100 - p)} × {m2} = {nl(d2)}. Wat is nu de gemiddelde atoommassa van {naam}?",
             f"{nl(g)} u", [f"{nl((m1 + m2) / 2)} u", f"{nl(g / 2)} u", f"{nl(m1 + m2)} u"],
             f"Laatste stap: tel de twee delen op: {nl(d1)} + {nl(d2)} = {nl(g)} u. Niet nog eens door 2 delen")


# 5 · Sems fout = Duru's eigen fout (het midden)
def q_sem(k):
    a = A[(k + 1) % 5]; naam, s, p, m1, m2 = a
    return M(f"Sem rekent de gemiddelde atoommassa van {naam} ({p}% {s}-{m1}, {100 - p}% {s}-{m2}) zo uit: "
             f"({m1} + {m2}) : 2 = {nl((m1 + m2) / 2)} u. Wat gaat er mis?",
             f"Hij doet alsof beide isotopen even vaak voorkomen",
             ["Hij had de twee massa's met elkaar moeten vermenigvuldigen", "Hij had door 100 moeten delen in plaats van door 2",
              "Er gaat niets mis, het gemiddelde ligt altijd in het midden"],
             f"{s}-{m1} komt {p}% voor en telt dus zwaarder mee: {f(p)} × {m1} + {f(100 - p)} × {m2} = {nl(gem(p, m1, m2))} u")


# 6 · schatten zonder rekenen
SCHAT = [("antimoon", "Sb", 60, 121, 123), ("europium", "Eu", 50, 151, 153), ("thallium", "Tl", 70, 205, 203),
         ("broom", "Br", 50, 79, 81), ("lithium", "Li", 90, 7, 6)]


def q_schat(k):
    a = SCHAT[k]; naam, s, p, m1, m2 = a
    g = gem(p, m1, m2)
    mid = (m1 + m2) / 2
    spiegel = 2 * mid - g
    fout = [f"{nl(mid)} u" if g != mid else f"{nl(mid - 0.5)} u",
            f"{nl(spiegel)} u" if g != mid else f"{nl(mid + 0.5)} u",
            f"{nl(max(m1, m2) + 1)} u"]
    return M(f"{hoofd(zin(a))}. Welke gemiddelde atoommassa past hierbij? Je hoeft niet te rekenen.",
             f"{nl(g)} u", fout,
             ("Bij 50% / 50% tellen beide even zwaar: dan ligt het gemiddelde precies in het midden"
              if p == 50 else f"Het gemiddelde ligt dichter bij {m1} u, want {s}-{m1} komt het meest voor ({p}%)")
             + f". Uitrekenen: {f(p)} × {m1} + {f(100 - p)} × {m2} = {nl(g)} u")


# 10 · omgekeerd: uit de atoommassa afleiden welke isotoop het meest voorkomt
OMG = [("koolstof", "C", 12, 13, "12,01", 0), ("broom", "Br", 79, 81, "79,90", 1), ("koper", "Cu", 63, 65, "63,55", 0),
       ("gallium", "Ga", 69, 71, "69,72", 0), ("lithium", "Li", 6, 7, "6,94", 2)]   # 0 = meer a1, 1 = evenveel, 2 = meer a2


def q_omg(k):
    naam, s, a1, a2, m, w = OMG[k]
    opts = [f"Er is meer {s}-{a1} dan {s}-{a2}", f"Er is ongeveer evenveel {s}-{a1} als {s}-{a2}",
            f"Er is meer {s}-{a2} dan {s}-{a1}"]
    goed = opts[w]
    return M(f"{naam.capitalize()} heeft de isotopen {s}-{a1} en {s}-{a2}. In het periodiek systeem staat {m} u. Wat kun je daaruit afleiden?",
             goed, [o for o in opts if o != goed] + ["Niets, de atoommassa zegt niets over de isotopen"],
             f"{m} u ligt " + ("vrijwel in het midden, dus komen ze ongeveer even vaak voor" if w == 1 else
                               f"dicht bij {a1 if w == 0 else a2} u, dus die isotoop komt het meest voor"))


# 9 · invul: hele berekening, andere atoomsoort
VOL = [("magnesium", "Mg", 80, 24, 26), ("lithium", "Li", 90, 7, 6), ("rubidium", "Rb", 70, 85, 87),
       ("iridium", "Ir", 60, 193, 191), ("kalium", "K", 90, 39, 41)]


def q_vol(k):
    a = VOL[k]; naam, s, p, m1, m2 = a
    g = gem(p, m1, m2)
    return I(f"Reken uit: {zin(a)}. Gemiddelde atoommassa = ____ u",
             nl(g), f"{f(p)} × {m1} + {f(100 - p)} × {m2} = {nl(p / 100 * m1)} + {nl((100 - p) / 100 * m2)} = {nl(g)} u")


# 7, 8 · waar/onwaar gewogen gemiddelde
WO_GEM = [
    W("Het gewogen gemiddelde van 20 u (90%) en 22 u (10%) is 21 u.", False, "21 u is het midden; 0,90 × 20 + 0,10 × 22 = 20,2 u"),
    W("Als 80% van de atomen 11 u weegt en 20% 10 u, ligt het gemiddelde dichter bij 11 u.", True, "De isotoop die het meest voorkomt telt het zwaarst"),
    W("Bij een gewogen gemiddelde tellen alle isotopen even zwaar mee.", False, "Een isotoop die vaker voorkomt telt zwaarder mee"),
    W("Bij 50% X-107 en 50% X-109 is het gewogen gemiddelde precies 108 u.", True, "Bij 50% / 50% ligt het gemiddelde in het midden"),
    W("Het gewogen gemiddelde ligt altijd precies in het midden tussen de twee massa's.", False, "Alleen bij 50% / 50%; anders ligt het dichter bij de isotoop die het meest voorkomt"),
]
WO_REKEN = [
    W("Bij een gewogen gemiddelde vermenigvuldig je elke massa met zijn aandeel (als decimaal getal) en tel je de uitkomsten op.", True,
      "Zoals bij chloor: 0,75 × 35 + 0,25 × 37 = 35,5 u"),
    W("75% schrijf je als decimaal getal als 7,5.", False, "75% = 75 : 100 = 0,75"),
    W("Het gemiddelde ligt altijd dichter bij de isotoop die het meest voorkomt.", True, "Die isotoop telt het zwaarst mee"),
    W("Het gewogen gemiddelde kan groter zijn dan de massa van de zwaarste isotoop.", False, "Het ligt altijd tussen de lichtste en de zwaarste isotoop in"),
    W("60% schrijf je als decimaal getal als 0,60.", True, "60 : 100 = 0,60"),
]


# 11 · wat zijn isotopen
def q_iso(k):
    return [
        M("Hoe noem je atomen die isotopen van elkaar zijn? Kies de juiste omschrijving.", "Atomen van dezelfde atoomsoort met een verschillend aantal neutronen",
          ["Atomen van dezelfde atoomsoort met een verschillend aantal protonen", "Atomen van verschillende atoomsoorten met hetzelfde massagetal",
           "Atomen van dezelfde atoomsoort met een verschillend aantal elektronen"], "Het aantal protonen (atoomnummer) blijft gelijk"),
        M("Welke eigenschap is bij alle isotopen van één atoomsoort hetzelfde?", "Het aantal protonen (het atoomnummer)",
          ["Het aantal neutronen in de kern", "Het massagetal van de kern", "De massa van het hele atoom"], "Alleen het aantal neutronen verschilt"),
        M("Waarin verschillen Cl-35 en Cl-37?", "In het aantal neutronen", ["In het aantal protonen", "In het aantal elektronen", "In het symbool"],
          "Allebei 17 protonen; Cl-35 heeft 18 neutronen, Cl-37 heeft 20"),
        M("Waarom hebben isotopen van één atoomsoort hetzelfde symbool?", "Ze hebben hetzelfde atoomnummer",
          ["Ze hebben hetzelfde massagetal", "Ze hebben evenveel neutronen", "Ze zijn precies even zwaar"], "Het symbool hoort bij het aantal protonen"),
        M("Wat is het massagetal van een atoom?", "Het aantal protonen plus het aantal neutronen",
          ["Alleen het aantal protonen in de kern", "Alleen het aantal neutronen in de kern", "Het aantal protonen plus elektronen"],
          "Massagetal = protonen + neutronen; elektronen tellen niet mee (≈ 0 u)"),
    ][k]


# 12 · notatie
def q_not(k):
    return [
        M("In de notatie [24,12]Mg: wat betekent het getal 24?", "Het massagetal", ["Het atoomnummer", "Het aantal neutronen", "Het aantal elektronen"],
          "Linksboven het massagetal, linksonder het atoomnummer"),
        M("Hoe schrijf je [37,17]Cl in de andere notatie?", "Cl-37", ["Cl-17", "Cl-20", "Cl-54"], "Symbool, streepje, massagetal"),
        M("Welke notatie hoort bij een koolstofatoom met 6 protonen en 7 neutronen?", "[13,6]C", ["[7,6]C", "[6,13]C", "[13,7]C"],
          "Massagetal = 6 + 7 = 13 linksboven, atoomnummer 6 linksonder"),
        M("In de notatie [34,16]S: wat betekent het getal 16?", "Het atoomnummer", ["Het massagetal", "Het aantal neutronen", "De molecuulmassa"],
          "Linksonder staat het atoomnummer (16 protonen); neutronen = 34 − 16 = 18"),
        M("Welke notatie hoort bij O-18 (atoomnummer 8)?", "[18,8]O", ["[8,18]O", "[10,8]O", "[18,10]O"],
          "Massagetal 18 linksboven, atoomnummer 8 linksonder"),
    ][k]


# 13 · welk paar zijn isotopen
PAAR = [
    ("P: 6 protonen, 6 neutronen · Q: 6 protonen, 8 neutronen · R: 7 protonen, 7 neutronen · S: 8 protonen, 6 neutronen", "P en Q", ["P en R", "R en S", "Q en S"]),
    ("P: 17 protonen, 18 neutronen · Q: 18 protonen, 17 neutronen · R: 17 protonen, 20 neutronen · S: 19 protonen, 18 neutronen", "P en R", ["P en Q", "Q en R", "R en S"]),
    ("P: 11 protonen, 12 neutronen · Q: 12 protonen, 11 neutronen · R: 12 protonen, 12 neutronen · S: 13 protonen, 12 neutronen", "Q en R", ["P en Q", "P en S", "R en S"]),
    ("P: 8 protonen, 8 neutronen · Q: 7 protonen, 8 neutronen · R: 9 protonen, 8 neutronen · S: 8 protonen, 10 neutronen", "P en S", ["P en Q", "Q en R", "R en S"]),
    ("P: 1 proton, 0 neutronen · Q: 2 protonen, 1 neutron · R: 3 protonen, 2 neutronen · S: 1 proton, 2 neutronen", "P en S", ["P en Q", "P en R", "Q en S"]),
]


def q_paar(k):
    tekst, goed, fout = PAAR[k]
    return M(f"Welke twee atomen zijn isotopen van elkaar? {tekst}", goed, fout,
             "Isotopen: hetzelfde aantal protonen, een verschillend aantal neutronen")


WO_ISO = [
    W("C-12 en C-14 hebben hetzelfde aantal protonen.", True, "Allebei koolstof: 6 protonen"),
    W("Isotopen van één atoomsoort hebben een verschillend atoomnummer.", False, "Isotopen hebben hetzelfde atoomnummer; alleen het aantal neutronen verschilt"),
    W("Cl-35 en Cl-37 verschillen twee neutronen.", True, "37 − 35 = 2; het aantal protonen (17) is gelijk"),
    W("Isotopen hebben hetzelfde aantal neutronen maar een verschillend aantal protonen.", False, "Andersom: zelfde aantal protonen, ander aantal neutronen"),
    W("H-2 (deuterium) en H-3 (tritium) zijn isotopen van waterstof.", True, "Allebei 1 proton; 1 en 2 neutronen"),
]
WO_PS = [
    W("De atoommassa's in het periodiek systeem zijn bijna nooit ronde getallen, omdat het gewogen gemiddelden zijn.", True,
      "Het is het gemiddelde van alle isotopen die in de natuur voorkomen"),
    W("Protonen en neutronen hebben allebei een massa van ongeveer 1 u.", True, "Elektronen hebben een massa van afgerond 0 u"),
    W("Een massagetal kan nooit een kommagetal zijn, want je telt hele deeltjes.", True, "Het massagetal = aantal protonen + neutronen: altijd een heel getal"),
    W("Er bestaat geen atoom met massagetal 31,5.", True, "Een half neutron bestaat niet; het massagetal is altijd heel"),
    W("De relatieve atoommassa van chloor is 35,45 u, omdat één chlooratoom 35,45 u weegt.", False,
      "Geen enkel chlooratoom weegt 35,45 u: het is het gemiddelde van Cl-35 en Cl-37"),
]

# 16 · invul neutronen
NEUT = [("ijzer", "Fe", 26, 56), ("koper", "Cu", 29, 65), ("boor", "B", 5, 11), ("gallium", "Ga", 31, 71), ("lithium", "Li", 3, 7)]


def q_neut(k):
    naam, s, Z, A_ = NEUT[k]
    return I(f"Een atoom {s}-{A_} ({naam}) heeft atoomnummer {Z}. Aantal neutronen: ____", str(A_ - Z),
             f"neutronen = massagetal − atoomnummer = {A_} − {Z} = {A_ - Z}")


# 17 · neutronen = protonen? (Duru's hardnekkige fout)
WO_NP = [
    W("Een magnesiumatoom heeft 12 protonen, dus heeft het altijd 12 neutronen.", False, "Mg-25 heeft er 13 en Mg-26 heeft er 14: het aantal neutronen kan verschillen"),
    W("Elk chlooratoom heeft evenveel neutronen als protonen.", False, "Cl-35 heeft 17 protonen en 18 neutronen; Cl-37 heeft 20 neutronen"),
    W("Als je het atoomnummer weet, weet je ook hoeveel neutronen een atoom heeft.", False, "Daarvoor heb je ook het massagetal nodig: neutronen = massagetal − atoomnummer"),
    W("Een koolstofatoom met 6 protonen heeft altijd 6 neutronen.", False, "C-13 heeft 7 en C-14 heeft 8 neutronen"),
    W("Een natriumatoom (11 protonen) heeft altijd ook 11 neutronen.", False, "Na-23 heeft 23 − 11 = 12 neutronen"),
]
# 18 · neutronen-bewering
WO_NB = [
    W("Een atoom C-14 (atoomnummer 6) heeft 6 neutronen.", False, "14 − 6 = 8 neutronen; 6 is het aantal protonen"),
    W("Een atoom Cl-37 (atoomnummer 17) heeft 20 neutronen.", True, "37 − 17 = 20"),
    W("Een atoom Br-81 (atoomnummer 35) heeft 81 neutronen.", False, "81 is het massagetal: neutronen = 81 − 35 = 46"),
    W("Een atoom Na-23 (atoomnummer 11) heeft 12 neutronen.", True, "23 − 11 = 12"),
    W("Een atoom Ne-22 (atoomnummer 10) heeft 12 neutronen.", True, "22 − 10 = 12"),
]


# 19 · herhaling
def q_herh(k):
    return [
        M("Broom komt voor als Br-79 en Br-81. Hoeveel verschillende molecuulmassa's kan een broommolecuul (Br₂) hebben?", "3",
          ["2", "4", "1"], "79 + 79 = 158 u, 79 + 81 = 160 u, 81 + 81 = 162 u (boek, opgave 58)"),
        M("Wat is deuterium (D)?", "Een waterstofatoom met 1 proton en 1 neutron",
          ["Een waterstofatoom met 2 protonen", "Een heliumatoom met 2 neutronen", "Een waterstofmolecuul H₂"], "Deuterium = H-2"),
        M("Koolstof heeft een gemiddelde atoommassa van 12,01 u. Waarom zijn bijna alle koolstofatomen dus C-12?",
          "Het gemiddelde ligt heel dicht bij 12 u",
          ["Koolstof heeft maar één isotoop", "12,01 is het massagetal van C-12", "Het gemiddelde ligt in het midden van 12 en 14"],
          "Als er veel C-13 of C-14 was, lag het gemiddelde verder boven 12 u (boek, opgave 57)"),
        M("Wat is de molecuulmassa van HCl? Gebruik de atoommassa's uit het periodiek systeem (H = 1,008 u; Cl = 35,45 u).", "36,46 u",
          ["36,00 u", "72,90 u", "34,44 u"], "1,008 + 35,45 = 36,46 u; reken met de gemiddelde atoommassa, niet met één isotoop"),
        M("Hoeveel protonen, neutronen en elektronen heeft een atoom tritium (H-3)?", "1 proton, 2 neutronen, 1 elektron",
          ["1 proton, 1 neutron, 1 elektron", "3 protonen, 0 neutronen, 3 elektronen", "1 proton, 3 neutronen, 1 elektron"],
          "Waterstof heeft altijd 1 proton; 3 − 1 = 2 neutronen; neutraal → 1 elektron"),
    ][k]


def q_open(k):
    return [
        O("Leg uit waarom de gemiddelde atoommassa van chloor (35,45 u) dichter bij 35 u ligt dan bij 37 u.",
          "meer/vaker/meest/75", "Er is veel meer Cl-35 (75%) dan Cl-37.", "De isotoop die het meest voorkomt telt het zwaarst"),
        O("Koper: 70% Cu-63 en 30% Cu-65. Leg uit waarom (63 + 65) : 2 = 64 u niet de gemiddelde atoommassa is.",
          "vaker/meer/procent/aandeel/even veel", "Cu-63 komt vaker voor en telt dus zwaarder mee.", "Juist: 0,70 × 63 + 0,30 × 65 = 63,6 u"),
        O("Leg uit wat isotopen zijn.", "neutron", "Atomen van dezelfde atoomsoort met een verschillend aantal neutronen.", "Zelfde aantal protonen"),
        O("Leg uit waarom atoommassa's in het periodiek systeem bijna nooit ronde getallen zijn.",
          "gemiddeld/isotop", "Het is het gemiddelde van de massa's van alle isotopen.", "Een gewogen gemiddelde"),
        O("Leg uit waarom C-12 en C-14 hetzelfde symbool hebben.", "proton/atoomnummer",
          "Ze hebben allebei 6 protonen (hetzelfde atoomnummer).", "Het symbool hoort bij het aantal protonen"),
    ][k]


def vragen_voor(k):
    return [q_ligt(k), q_rest(k), q_stap1(k), q_stap2(k), q_sem(k), q_schat(k), WO_GEM[k], WO_REKEN[k], q_vol(k), q_omg(k),
            q_iso(k), q_not(k), q_paar(k), WO_ISO[k], WO_PS[k], q_neut(k),
            WO_NP[k], WO_NB[k], q_herh(k), q_open(k)]


THEMA = ["A", "B", "C", "D", "E"]


def main():
    for k in range(5):
        nr = 163 + k
        vragen = vragen_voor(k)
        types = [v["type"] for v in vragen]
        assert (types.count("mc"), types.count("waaronwaar"), types.count("invul"), types.count("open")) == (10, 6, 3, 1), (nr, types)
        nf = sum(v["type"] == "waaronwaar" and v["antwoord"] is False for v in vragen)
        assert nf == 3, (nr, nf)
        for seed in range(2000):
            rng = random.Random(f"sch_isotopen_20261208_{nr}_{seed}")
            uit = []
            for v in vragen:
                d = dict(v)
                if d["type"] == "mc":
                    opts = [d.pop("_goed")] + list(d.pop("_fout"))
                    assert len(set(opts)) == 4, opts
                    goed = opts[0]; rng.shuffle(opts)
                    d["opties"], d["antwoord"] = opts, opts.index(goed)
                uit.append(d)
            pos = [v["antwoord"] for v in uit if v["type"] == "mc"]
            if max(pos.count(i) for i in range(4)) > 4 or min(pos.count(i) for i in range(4)) < 1:
                continue
            if any(pos[i:i + 4] == [0, 1, 2, 3] for i in range(len(pos) - 3)):
                continue
            n_lang, tot = B.langste_aandeel(uit)
            if n_lang / tot <= 0.4:
                break
        else:
            raise SystemExit(f"geen plaatsing {nr}")
        ex = {"id": f"ex-h3-sch-h2-{nr}", "titel": f"Toets {nr} — Isotopen en gewogen gemiddelde ({THEMA[k]})",
              "vak": "Scheikunde · HAVO 3 (H2)", "hoofdstuk": 2, "paragraaf": "2.4", "icoon": "⚛️", "duurMin": 25,
              "vragen": [{"id": f"sch-h2-{nr}_v{i}", **v} for i, v in enumerate(uit, 1)]}
        with open(os.path.join(B.ROOT, f"examen_h2_{nr}.js"), "x", encoding="utf-8") as fh:
            fh.write("/* Examen conform DURU ENGINE_SPEC (HAVO 3 Scheikunde §2.4 isotopen) — gegenereerd door tools/gen_scheikunde_isotopen_163_167.py */\n")
            fh.write("DURU.registerExamen(" + json.dumps(ex, ensure_ascii=False, indent=2) + ");\n")
        print(f"examen_h2_{nr}.js  onwaar={nf}  langste={n_lang}/{tot}")


if __name__ == "__main__":
    main()
