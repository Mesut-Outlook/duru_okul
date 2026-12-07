#!/usr/bin/env python3
"""Scheikunde HAVO 3 — 5 toetsen 'toetsstof H1+H2' ex-h3-sch-h2-158…162 (2026-12-07).
Bron: leerdoelenlijst van de docent (stoffen/moleculen, deeltjesmodel, atoombouw, periodiek systeem,
formuletaal, rekenen) + zwakte.py 2026-12-07.
Per toets 20 vragen, vooraan wat in h2-123…157 ontbrak of fout ging:
  1–3 massapercentage (stap voor stap), 4–5 lading atoom/ion, 6–8 periodiek systeem (groep/periode, namen
  groep 1/2/17/18), 9–10 naam↔formule; 11–16 overige leerdoelen; 17–20 herhaling (kern≠proton, neutronen,
  element≠verbinding, open).
Ionen staan niet in het boek (H2 zegt alleen: atoom verliest elektronen → positief deeltje) → alleen
'protonen − elektronen = lading'. 10 mc / 6 w-o (3 onwaar) / 3 invul / 1 open. Schrijft met mode 'x'.
"""
import importlib.util, json, os, random, re

HIER = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("basis", os.path.join(HIER, "gen_scheikunde_basis.py"))
B = importlib.util.module_from_spec(_s); _s.loader.exec_module(B)
M, W, I, O = B.M, B.W, B.I, B.O

AT = {"H": 1.008, "C": 12.01, "N": 14.01, "O": 16.00, "S": 32.07, "Cl": 35.45}
SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")


def mm(f):
    return sum(AT[s] * int(n or 1) for s, n in re.findall(r'([A-Z][a-z]?)(\d*)', f))


def u(f):  # formule in Unicode
    return f.translate(SUB)


def nl(x, d=2):
    return f"{x:.{d}f}".replace(".", ",")


def mp(f, el):
    n = dict((s, int(c or 1)) for s, c in re.findall(r'([A-Z][a-z]?)(\d*)', f))[el]
    return n, n * AT[el], 100 * n * AT[el] / mm(f)


assert nl(mm("C6H12O6")) == "180,16" and nl(mp("C6H12O6", "O")[2]) == "53,29"   # voorbeeld 3 uit het boek

NAAM = {"H2O": "water", "CO2": "koolstofdioxide", "NH3": "ammoniak", "CH4": "methaan", "SO2": "zwaveldioxide",
        "H2S": "waterstofsulfide", "C2H6O": "ethanol", "N2O": "distikstofoxide", "CS2": "koolstofdisulfide"}

# ---------- 1–3 massapercentage ----------
MP = [("H2O", "O"), ("CO2", "C"), ("NH3", "N"), ("CH4", "C"), ("SO2", "S")]
MP_ANDER = [("C2H6O", "C"), ("H2S", "S"), ("CS2", "S"), ("N2O", "N"), ("CO2", "O")]


def mp_stap1(k):
    f, el = MP[k]
    return I(f"Massapercentage stap 1: bereken eerst de molecuulmassa van {NAAM[f]} ({u(f)}). "
             f"Gebruik H = 1,008 u, C = 12,01 u, N = 14,01 u, O = 16,00 u, S = 32,07 u. Molecuulmassa = ____ u",
             nl(mm(f)), "Tel de massa's van álle atomen in het molecuul op, de index telt mee", tol=0.02)


def mp_stap2(k):   # andere stof dan stap 1, anders verraadt de vraag het antwoord van stap 1
    f, el = MP_ANDER[k]
    n, m_el, p = mp(f, el)
    M_ = mm(f)
    fout_rest = 100 - p                                    # percentage van de andere atoomsoort(en)
    zonder = sum(AT[x] for x in dict(re.findall(r'([A-Z][a-z]?)(\d*)', f)))
    fout_index = 100 * AT[el] / zonder                     # indexen vergeten
    fout_x = m_el / M_                                     # × 100% vergeten
    opts = [f"{nl(x)}%" if i < 2 else nl(x, 3) for i, x in enumerate([fout_rest, fout_index, fout_x])]
    return M(f"Stap 2: de molecuulmassa van {u(f)} is {nl(M_)} u. In één molecuul {'zitten' if n > 1 else 'zit'} {n} {el}-"
             f"{'atomen' if n > 1 else 'atoom'} ({nl(m_el)} u). Wat is het massapercentage {el} in {u(f)}?",
             f"{nl(p)}%", opts,
             f"massa {el} : molecuulmassa × 100% = {nl(m_el)} : {nl(M_)} × 100% = {nl(p)}%. "
             "Deel door de hele molecuulmassa, niet door de rest, en vergeet × 100% niet")


def mp_redeneer(k):
    return [
        W("In water (H₂O) zitten twee H-atomen en maar één O-atoom. Dus is het massapercentage H groter dan het massapercentage O.",
          False, "Het gaat om massa, niet om aantal: 2 × 1,008 = 2,016 u H tegen 16,00 u O; O is dus 88,81%"),
        W("De massapercentages van alle atoomsoorten in één verbinding zijn samen 100%.",
          True, "Samen vormen ze de hele molecuulmassa"),
        W("Het massapercentage C in CO₂ is 50%, want het molecuul bestaat uit twee atoomsoorten.",
          False, f"Je deelt de massa C door de molecuulmassa: 12,01 : 44,01 × 100% = {nl(mp('CO2', 'C')[2])}%"),
        W("Om een massapercentage te berekenen deel je de massa van de atoomsoort door de molecuulmassa en vermenigvuldig je met 100%.",
          True, "massa atoomsoort : molecuulmassa × 100% (boek, voorbeeld 3)"),
        W("Als het massapercentage N in ammoniak 82,25% is, dan is het massapercentage H 17,75%.",
          True, "100% − 82,25% = 17,75%: ammoniak bevat alleen N en H"),
    ][k]


# ---------- 4–5 lading atoom/ion ----------
ION = [("natrium", "Na", 11, 10, "1+"), ("chloor", "Cl", 17, 18, "1−"), ("magnesium", "Mg", 12, 10, "2+"),
       ("zuurstof", "O", 8, 10, "2−"), ("kalium", "K", 19, 18, "1+")]
LADING = ["0", "1+", "1−", "2+", "2−", "3+"]


def ion_mc(k):
    naam, s, p, e, lad = ION[k]
    fout = [x for x in LADING if x != lad]
    tegen = lad.replace("+", "#").replace("−", "+").replace("#", "−")
    keuze = [tegen, "0"] + [x for x in fout if x not in (tegen, "0")][:1]
    return M(f"Een {naam}deeltje heeft {p} protonen en {e} elektronen. Wat is de lading van dit deeltje?",
             lad, keuze,
             f"protonen (+) − elektronen (−) = {p} − {e} → lading {lad}. Alleen als protonen = elektronen is de lading 0")


def ion_invul(k):
    naam, s, p, e, lad = ION[(k + 2) % 5]
    return I(f"{naam.capitalize()} ({s}) heeft atoomnummer {p}. Een {naam}deeltje met lading {lad} heeft ____ elektronen.",
             str(e), f"Atoomnummer {p} = {p} protonen. Lading {lad}: "
             + ("er zijn elektronen weg" if "+" in lad else "er zijn elektronen bij") + f", dus {e} elektronen")


# ---------- 6–8 periodiek systeem ----------
PS = [("natrium", "Na", 1, 3), ("chloor", "Cl", 17, 3), ("magnesium", "Mg", 2, 3), ("neon", "Ne", 18, 2), ("kalium", "K", 1, 4)]


def ps_plaats(k):
    naam, s, g, p = PS[k]
    return M(f"Zoek {naam} ({s}) op in het periodiek systeem. In welke groep en welke periode staat {s}?",
             f"groep {g}, periode {p}", [f"groep {p}, periode {g}", f"groep {g}, periode {p + 1}", f"groep {g + 1 if g < 18 else 17}, periode {p}"],
             "Een groep is een kolom (verticaal), een periode is een rij (horizontaal)")


def ps_naam(k):
    return [
        M("Hoe heet groep 18 van het periodiek systeem?", "Edelgassen", ["Alkalimetalen", "Halogenen", "Aardalkalimetalen"],
          "Groep 1 alkalimetalen, groep 2 aardalkalimetalen, groep 17 halogenen, groep 18 edelgassen"),
        M("Welke atoomsoort is een alkalimetaal?", "Kalium (K)", ["Calcium (Ca)", "Chloor (Cl)", "Argon (Ar)"],
          "Alkalimetalen staan in groep 1: Li, Na, K …; Ca staat in groep 2, Cl in 17, Ar in 18"),
        M("Hoe heet groep 1 van het periodiek systeem?", "Alkalimetalen", ["Aardalkalimetalen", "Edelgassen", "Halogenen"],
          "Groep 1 alkalimetalen, groep 2 aardalkalimetalen, groep 17 halogenen, groep 18 edelgassen"),
        M("Welke atoomsoort is een edelgas?", "Helium (He)", ["Waterstof (H)", "Fluor (F)", "Lithium (Li)"],
          "Edelgassen staan in groep 18: He, Ne, Ar …; H en Li staan in groep 1, F in groep 17"),
        M("Fluor, chloor en broom staan in dezelfde groep. Hoe heet die groep?", "Halogenen", ["Edelgassen", "Alkalimetalen", "Aardalkalimetalen"],
          "F, Cl en Br staan in groep 17: de halogenen"),
    ][k]


def ps_wo(k):
    return [
        W("Een periode is een verticale kolom in het periodiek systeem.", False, "Een periode is een horizontale rij; een kolom is een groep"),
        W("Natrium en kalium staan in dezelfde groep, dus lijken hun eigenschappen op elkaar.", True,
          "Atoomsoorten in dezelfde groep hebben vergelijkbare eigenschappen (beide alkalimetalen)"),
        W("Het grootste deel van de atoomsoorten in het periodiek systeem is een niet-metaal.", False,
          "Het grootste deel is metaal; de rest is niet-metaal of metalloïde"),
        W("In het periodiek systeem staan de atoomsoorten op volgorde van atoomnummer.", True, "Het atoomnummer = aantal protonen"),
        W("Neon en argon staan in groep 18 en lijken daarom niet op elkaar.", False,
          "Ze staan in dezelfde groep (edelgassen) en hebben juist vergelijkbare eigenschappen"),
    ][k]


# ---------- 9–10 naam ↔ formule ----------
def naam_formule(k):
    return [
        M("Wat is de molecuulformule van difosforpentaoxide?", "P₂O₅", ["F₂O₅", "P₅O₂", "PO₅"],
          "di = 2 fosfor (P, niet F), penta = 5 zuurstof"),
        M("Wat is de molecuulformule van zwaveltrioxide?", "SO₃", ["S₃O", "SO₂", "S₃O₃"],
          "Geen voorvoegsel bij zwavel = 1 S, tri = 3 O"),
        M("Wat is de molecuulformule van stikstoftribromide?", "NBr₃", ["N₃Br", "N₃Br₃", "NBr₄"],
          "Geen voorvoegsel = 1 N, tri = 3 Br"),
        M("Wat is de molecuulformule van koolstofmono-oxide?", "CO", ["CO₂", "C₂O", "MoCO"],
          "Eén C, mono = 1 O"),
        M("Wat is de molecuulformule van dichloorheptaoxide?", "Cl₂O₇", ["Cl₇O₂", "C₂O₇", "Cl₂O₆"],
          "di = 2 Cl, hepta = 7 O"),
    ][k]


def formule_naam(k):
    return [
        M("Wat is de systematische naam van N₂O₄?", "Distikstoftetraoxide", ["Stikstoftetraoxide", "Distikstoftrioxide", "Tetrastikstofdioxide"],
          "N₂ → di-stikstof, O₄ → tetra-oxide"),
        M("Wat is de systematische naam van CCl₄?", "Koolstoftetrachloride", ["Monokoolstoftetrachloride", "Koolstoftrichloride", "Tetrakoolstofchloride"],
          "Mono schrijf je niet vóór de eerste atoomsoort"),
        M("Wat is de systematische naam van PF₃?", "Fosfortrifluoride", ["Fluortrifosfide", "Fosfortrichloride", "Trifosforfluoride"],
          "P = fosfor, F = fluor; tri = 3"),
        M("Wat is de systematische naam van SF₆?", "Zwavelhexafluoride", ["Zwavelpentafluoride", "Monozwavelhexafluoride", "Hexazwavelfluoride"],
          "hexa = 6, penta = 5; geen mono vooraan"),
        M("Wat is de systematische naam van SiO₂?", "Siliciumdioxide", ["Disiliciumoxide", "Siliciumtrioxide", "Monosiliciumdioxide"],
          "Eén Si (geen voorvoegsel), di = 2 O"),
    ][k]


# ---------- 11–16 overige leerdoelen ----------
def symbool(k):
    return [
        M("Wat is het symbool van de atoomsoort kalium?", "K", ["Ka", "Ca", "Kl"], "Kalium = K; Ca is calcium"),
        M("Welke atoomsoort heeft het symbool Fe?", "IJzer", ["Fluor", "Fosfor", "Zilver"], "Fe = ijzer; F = fluor, P = fosfor, Ag = zilver"),
        M("Wat is het symbool van de atoomsoort zilver?", "Ag", ["Zi", "Au", "Si"], "Ag = zilver; Au = goud, Si = silicium"),
        M("Welke atoomsoort heeft het symbool Pb?", "Lood", ["Fosfor", "Platina", "Kalium"], "Pb = lood; P = fosfor, Pt = platina"),
        M("Wat is het symbool van de atoomsoort natrium?", "Na", ["N", "Nt", "Ne"], "Na = natrium; N = stikstof, Ne = neon"),
    ][k]


def aflezen(k):
    f, (ns, nt) = [("C2H6O", (3, 9)), ("C6H12O6", (3, 24)), ("HNO3", (3, 5)), ("C3H8", (2, 11)), ("NH3", (2, 4))][k]
    return I(f"Hoeveel atomen bevat één molecuul {u(f)} in totaal?", str(nt),
             f"Tel alle indexen op (zonder index = 1); er zijn {ns} atoomsoorten en {nt} atomen")


def macro_micro(k):
    return [
        M("'Suiker lost op in thee.' Op welk niveau beschrijf je dit?", "Macroniveau", ["Microniveau", "Atoomniveau", "Modelniveau"],
          "Je kunt het zien gebeuren"),
        M("'De watermoleculen bewegen sneller als je water verwarmt.' Op welk niveau is dit beschreven?", "Microniveau",
          ["Macroniveau", "Allebei tegelijk", "Geen van beide"], "Moleculen kun je niet waarnemen"),
        M("Welke beschrijving is op microniveau?", "Een molecuul ammoniak bevat één N-atoom en drie H-atomen",
          ["Ammoniak ruikt scherp", "Ammoniak is een kleurloos gas", "Ammoniak lost goed op in water"], "Atomen en moleculen = microniveau"),
        M("Welke beschrijving is op macroniveau?", "IJzer roest als het nat wordt",
          ["IJzeratomen binden aan zuurstofatomen", "Een watermolecuul bestaat uit drie atomen", "Moleculen in een gas bewegen vrij"],
          "Roest zie je; atomen en moleculen niet"),
        M("'Je ruikt parfum door de hele kamer.' Op welk niveau beschrijf je dit?", "Macroniveau",
          ["Microniveau", "Atoomniveau", "Modelniveau"], "Ruiken is waarnemen met je zintuigen"),
    ][k]


def deeltjes(k):
    return [
        W("In een gas zitten de moleculen ver uit elkaar en bewegen ze vrij door de ruimte.", True, "Dat is het deeltjesmodel van een gas"),
        W("In een vaste stof staan de moleculen helemaal stil.", False, "Ze trillen op hun plaats; ze zitten dicht op elkaar en geordend"),
        W("In een vloeistof zitten de moleculen dicht op elkaar, maar ze kunnen langs elkaar bewegen.", True, "Daarom kun je een vloeistof gieten"),
        W("Als een stof verdampt, worden de moleculen zelf groter.", False, "De moleculen blijven hetzelfde; de afstand tussen de moleculen wordt groter"),
        W("Bij hogere temperatuur bewegen de moleculen sneller.", True, "Temperatuur hangt samen met de snelheid van de moleculen"),
    ][k]


def rutherford(k):
    return [
        M("Hoe ziet het atoommodel van Rutherford eruit?", "Een kleine positieve kern met elektronen eromheen",
          ["Een massieve bol zonder lading", "Een positieve bol met elektronen als krenten erin", "Alleen elektronen, zonder kern"],
          "Rutherford (1911): kleine kern, elektronen in een wolk eromheen; de krentenbol is van Thomson"),
        M("De meeste alfadeeltjes gingen recht door de goudfolie. Wat concludeerde Rutherford daaruit?", "Een atoom is grotendeels leeg",
          ["Een atoom is een massieve bol", "Goud heeft geen elektronen", "De alfadeeltjes waren te klein om te botsen"],
          "Bijna alles ging erdoorheen, dus is er veel lege ruimte"),
        M("Een paar alfadeeltjes kaatsten terug van de goudfolie. Wat bewees dat?", "Er is een kleine, zware, positieve kern",
          ["Het atoom is helemaal leeg", "Elektronen zijn positief", "Goud is een vloeistof"],
          "Alleen een kleine, zware, positieve kern kan een alfadeeltje terugkaatsen"),
        M("Waar bevinden zich de elektronen in het atoommodel van Rutherford?", "In een wolk rond de atoomkern",
          ["In de atoomkern", "Tussen de protonen in de kern", "Buiten het atoom"], "Protonen in de kern, elektronen eromheen"),
        M("Welk deeltje ontdekte Rutherford in de atoomkern?", "Het proton", ["Het elektron", "Het neutron", "Het molecuul"],
          "Thomson vond het elektron, Rutherford het proton; het neutron werd ongeveer 30 jaar later gevonden"),
    ][k]


MOL = ["SO3", "N2O", "C2H6O", "H2S", "CS2"]


def molmassa(k):
    f = MOL[k]
    n = dict((s, int(c or 1)) for s, c in re.findall(r'([A-Z][a-z]?)(\d*)', f))
    zonder = sum(AT[s] for s in n)                       # index vergeten
    keer_om = sum(AT[s] * c for s, c in zip(n, list(n.values())[::-1]))   # indexen verwisseld
    return M(f"Wat is de molecuulmassa van {u(f)}?", f"{nl(mm(f))} u",
             [f"{nl(zonder)} u", f"{nl(keer_om)} u" if abs(keer_om - mm(f)) > 0.01 else f"{nl(mm(f) + AT['H'])} u", f"{nl(mm(f) * 2)} u"],
             " + ".join(f"{c} × {nl(AT[s])}" for s, c in n.items()) + f" = {nl(mm(f))} u")


# ---------- 17–20 herhaling ----------
def kern(k):
    return [
        W("De atoomkern en het proton zijn hetzelfde deeltje.", False, "De kern bevat protonen én neutronen; een proton is maar één deeltje in de kern"),
        W("In de atoomkern zitten protonen en neutronen.", True, "De elektronen zitten in een wolk eromheen"),
        W("Een neutron heeft een positieve lading.", False, "Een neutron heeft geen lading; een proton is 1+"),
        W("Een atoom met 12 protonen en 12 elektronen heeft geen lading.", True, "12 × (+) en 12 × (−) heffen elkaar op"),
        W("Een atoom met 8 protonen heeft altijd 8 neutronen.", False, "Het aantal neutronen kan verschillen (isotopen)"),
    ][k]


def neutronen(k):
    naam, s, Z, A, goed = [("chloor", "Cl", 17, 35, True), ("zwavel", "S", 16, 34, False), ("natrium", "Na", 11, 23, True),
                           ("koolstof", "C", 6, 14, False), ("kalium", "K", 19, 39, False)][k]
    n = A - Z
    beweerd = n if goed else Z
    return W(f"Een {naam}atoom ({s}) heeft atoomnummer {Z} en massagetal {A}. Het heeft {beweerd} neutronen.", goed,
             f"neutronen = massagetal − atoomnummer = {A} − {Z} = {n}")


def element(k):
    return [
        W("Koolstofdioxide (CO₂) is een verbinding.", True, "Twee atoomsoorten: C en O"),
        W("Waterstof (H₂) is een verbinding, want er zitten twee atomen in een molecuul.", False,
          "Een verbinding bevat minstens twee verschillende atoomsoorten; H₂ heeft er maar één"),
        W("Zuurstof (O₂) is een zuivere stof die uit één atoomsoort bestaat.", True, "O₂-moleculen zijn allemaal gelijk en bevatten alleen O"),
        W("Lucht is een zuivere stof, want je ziet er maar één gas.", False, "Lucht is een mengsel van verschillende soorten moleculen (N₂, O₂, CO₂ …)"),
        W("Zout water is een mengsel: op microniveau zitten er verschillende soorten deeltjes in.", True, "In een zuivere stof zijn alle deeltjes gelijk"),
    ][k]


def open_v(k):
    return [
        O("Een natriumatoom verliest één elektron. Leg uit waarom het deeltje dan positief geladen is.",
          "meer proton/minder elektron/10 elektron", "Er zijn dan meer protonen (+) dan elektronen (−).", "11 protonen, 10 elektronen → 1+"),
        O("Leg uit waarom het massapercentage O in water groter is dan het massapercentage H, terwijl er meer H-atomen zijn.",
          "zwaar/16", "Een O-atoom is veel zwaarder (16,00 u) dan twee H-atomen samen (2,016 u).", "Massapercentage gaat over massa, niet over aantal"),
        O("Leg uit waarom natrium en kalium vergelijkbare eigenschappen hebben.",
          "groep/alkalimeta", "Ze staan in dezelfde groep (groep 1, alkalimetalen).", "Atoomsoorten in dezelfde groep lijken op elkaar"),
        O("Leg uit wat het verschil is tussen een zuivere stof en een mengsel op microniveau.",
          "molecul/soort/gelijk/verschillend", "In een zuivere stof zijn alle moleculen gelijk, in een mengsel zitten verschillende moleculen.", "Microniveau = moleculen"),
        O("Leg uit waarom een chloordeeltje met 17 protonen en 18 elektronen negatief geladen is.",
          "meer elektron/minder proton", "Er zijn meer elektronen (−) dan protonen (+).", "17 − 18 = 1−"),
    ][k]


# volgorde = opbouw van de toets (zwak vooraan); w-o-functies krijgen k
ZWAK = [mp_stap1, mp_stap2, mp_redeneer, ion_mc, ion_invul, ps_plaats, ps_naam, ps_wo, naam_formule, formule_naam]
OVERIG = [symbool, aflezen, macro_micro, deeltjes, rutherford, molmassa]
HERH = [kern, neutronen, element, open_v]
THEMA = ["A", "B", "C", "D", "E"]


def main():
    for k in range(5):
        nr = 158 + k
        vragen = [fn(k) for fn in ZWAK + OVERIG + HERH]
        types = [v["type"] for v in vragen]
        assert (types.count("mc"), types.count("waaronwaar"), types.count("invul"), types.count("open")) == (10, 6, 3, 1), (nr, types)
        nf = sum(v["type"] == "waaronwaar" and v["antwoord"] is False for v in vragen)
        assert nf == 3, (nr, nf)
        for seed in range(2000):
            rng = random.Random(f"sch_toetsstof_20261207_{nr}_{seed}")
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
        ex = {"id": f"ex-h3-sch-h2-{nr}", "titel": f"Toets {nr} — Toetsstof H1+H2 ({THEMA[k]}): massapercentage, ionen, periodiek systeem",
              "vak": "Scheikunde · HAVO 3 (H2)", "hoofdstuk": 2, "paragraaf": "mix", "icoon": "⚗️", "duurMin": 25,
              "vragen": [{"id": f"sch-h2-{nr}_v{i}", **v} for i, v in enumerate(uit, 1)]}
        with open(os.path.join(B.ROOT, f"examen_h2_{nr}.js"), "x", encoding="utf-8") as fh:
            fh.write("/* Examen conform DURU ENGINE_SPEC (HAVO 3 Scheikunde toetsstof H1+H2) — gegenereerd door tools/gen_scheikunde_toetsstof_158_162.py */\n")
            fh.write("DURU.registerExamen(" + json.dumps(ex, ensure_ascii=False, indent=2) + ");\n")
        print(f"examen_h2_{nr}.js  onwaar={nf}  langste={n_lang}/{tot}")


if __name__ == "__main__":
    main()
