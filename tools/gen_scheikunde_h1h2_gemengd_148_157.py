#!/usr/bin/env python3
"""Scheikunde HAVO 3 — 10 gemengde H1 + H2 zwakte-toetsen ex-h3-sch-h2-148…157 (2026-12-04).
Per toets 20 vragen: 12 H2 (§2.1–§2.4, zwaar op §2.3/§2.4) + 8 H1 (§1.1/§1.3/§1.4).
Opbouw: 10 zwak (vooraan, kleine stappen) + 6 overig + 4 herhaling; 10 mc / 6 w-o (3 onwaar) / 3 invul / 1 open.
Gericht op Duru's recente fouten (zwakte.py 2026-12-04):
- H2: coëfficiënt × index (uitschrijven), naam↔formule (mono-regel, P vs F), molecuulmassa,
  gewogen gemiddelde isotopen (niet simpel middelen!), massagetal/neutronen, Rutherford 1911/Thomson/Mendelejev,
  verbinding vs niet-ontleedbaar, atoomsoorten vs totaal aantal atomen, space-filling vs ball-stick, macro/micro.
- H1: V = m/ρ (delen i.p.v. keer), g/cm³↔kg/m³ (×1000), cm³↔L↔m³, K↔°C vergelijken, smelt-/kooktraject,
  rijpen↔sublimeren, emulsie/suspensie/nevel/rook + emulgator, heldere gekleurde oplossing, pH verdunnen.
Formules/eenheden in Unicode; invul = getal of begrip, nooit een formule. Schrijft met mode 'x'.
"""
import importlib.util, json, os, random, re

HIER = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("basis", os.path.join(HIER, "gen_scheikunde_basis.py"))
B = importlib.util.module_from_spec(_s); _s.loader.exec_module(B)
M, W, I, O = B.M, B.W, B.I, B.O
ROOT = B.ROOT

# Exacte atoommassa's uit Chemie Overal HAVO 3
AT = {
    "H": 1.008, "C": 12.01, "N": 14.01, "O": 16.00,
    "F": 19.00, "P": 30.97, "S": 32.07, "Cl": 35.45,
}


def mm(formule):
    return sum(AT[s] * int(n or 1) for s, n in re.findall(r'([A-Z][a-z]?)(\d*)', formule))


def nl(x, d=2):
    return f"{x:.{d}f}".replace(".", ",")


def kortste_aandeel(vr):
    mcs = [v for v in vr if v["type"] == "mc"]
    return sum(all(len(o) > len(v["opties"][v["antwoord"]]) for i, o in enumerate(v["opties"]) if i != v["antwoord"]) for v in mcs), len(mcs)


def q(par, v):
    v["_p"] = par
    return v


T = {}


def toets(nr, titel, icoon, zwak, overig, herhaling):
    assert (len(zwak), len(overig), len(herhaling)) == (10, 6, 4), (nr, len(zwak), len(overig), len(herhaling))
    T[nr] = (titel, icoon, zwak + overig + herhaling)


# Controles op berekeningen
assert nl(mm("SO2")) == "64,07"
assert nl(mm("SO3")) == "80,07"
assert nl(mm("NO2")) == "46,01"
assert nl(mm("N2O3")) == "76,02"
assert nl(mm("CO2")) == "44,01"
assert nl(mm("NH3")) == "17,03"
assert nl(mm("H2S")) == "34,09"
assert nl(mm("CS2")) == "76,15"
assert nl(mm("C2H6")) == "30,07"
assert nl(mm("PCl3")) == "137,32"
assert nl(mm("CF4")) == "88,01"


# ==============================================================================
# TOETS 148 — Gemengd H1+H2 (A): Coëfficiënt, dichtheid & mengsels
# ==============================================================================
toets(148, "Toets 148 — Gemengd H1+H2 (A): Coëfficiënt, dichtheid & mengsels", "🧪", [
    # 10 zwak (6 H2 + 4 H1)
    q("2.3", M("Schrijf de formule 3 SO₂ eerst helemaal uit voordat je atomen telt.",
               "SO₂ + SO₂ + SO₂", ["S₃O₂", "SO₆", "S₃O₆"],
               "De 3 vóór de formule betekent drie losse moleculen SO₂")),
    q("2.3", I("In één molecuul SO₂ zitten 2 O-atomen. In 3 SO₂ zitten samen ____ O-atomen.",
               "6", "SO₂ + SO₂ + SO₂ geeft 2 + 2 + 2 = 6 O-atomen")),
    q("2.3", M("Duru telt 2 CH₄ en zegt: 'Dat zijn 7 atomen.' Welke rekenfout maakt ze hier?",
               "Ze telt 2 + 1 + 4 op in plaats van 2 × 5", ["Ze vergeet het C-atoom mee te rekenen", "Ze vermenigvuldigt 2 met 4 en vergeet de C", "Er is geen fout, want 2 CH₄ is 7"],
               "Eén CH₄ heeft 5 atomen; twee moleculen hebben 2 × 5 = 10 atomen")),
    q("2.2", I("De formule van azijnzuur is C₂H₄O₂. Hoeveel verschillende atoomsoorten bevat deze stof? ____",
               "3", "Alleen C, H en O: drie atoomsoorten; het getal 8 is het totaal aantal atomen")),
    q("2.4", M("Neon in de natuur bestaat uit 80% lichte atomen (20 u) en 20% zwaardere (22 u). Waarom ligt de gemiddelde massa niet precies op 21 u?",
               "De atomen van 20 u komen veel vaker voor", ["De atomen van 22 u zijn zwaarder en tellen dubbel", "Je moet altijd naar boven afronden", "Beide percentages moeten eerst worden opgeteld"],
               "Het gewogen gemiddelde ligt veel dichter bij 20 u: 0,80 × 20 + 0,20 × 22 = 20,4 u")),
    q("2.4", W("De massa van het lichtste isotoop telt altijd even zwaar mee als die van het zwaarste isotoop.",
               False, "Het percentage bepaalt hoe zwaar elke isotoop meetelt in het gemiddelde")),
    q("1.1", M("Een metalen staaf weegt 180 g en heeft een dichtheid van 4,5 g/cm³. Hoe vind je het volume?",
               "180 delen door 4,5 geeft 40 cm³", ["180 vermenigvuldigen met 4,5 geeft 810 cm³", "4,5 delen door 180 geeft 0,025 cm³", "180 min 4,5 geeft 175,5 cm³"],
               "Volume = massa : dichtheid = 180 : 4,5 = 40 cm³")),
    q("1.1", I("Een oliesoort heeft een dichtheid van 0,88 g/cm³. Omgerekend naar kg/m³ is dat ____.",
               "880", "Van g/cm³ naar kg/m³ vermenigvuldig je met 1000: 0,88 × 1000 = 880")),
    q("1.4", M("Een dressing van olijfolie en kruidenazijn schud je stevig door elkaar en blijft troebel. Wat ontstaat er?",
               "Een emulsie van twee vloeistoffen", ["Een suspensie van een vaste stof", "Een heldere oplossing met kleurstof", "Een nevel van druppeltjes in lucht"],
               "Twee slecht mengbare vloeistoffen vormen samen een emulsie")),
    q("1.4", W("Door een emulgator toe te voegen verandert een troebele emulsie in een heldere oplossing.",
               False, "Een emulgator voorkomt ontmengen, maar het mengsel blijft troebel")),
], [
    # 6 overig (4 H2 + 2 H1)
    q("2.3", M("Wat is de juiste systematische naam voor de stof SF₄?",
               "Zwaveltetrafluoride", ["Monozwaveltetrafluoride", "Zwavelfluoride", "Tetrazwavelfluoride"],
               "Voor de eerste atoomsoort laat je mono weg; vier keer F = tetrafluoride")),
    q("2.4", M("In de notatie ²⁷₁₃Al staat het onderste getal 13 voor een belangrijk kenmerk. Welk kenmerk?",
               "Het atoomnummer en het aantal protonen", ["Het aantal neutronen in de kern", "Het totale aantal kerndeeltjes samen", "De afgeronde massa van het molecuul"],
               "Het onderste getal is het atoomnummer (aantal protonen)")),
    q("2.2", W("De zuivere stof stikstof (N₂) is een verbinding.",
               False, "N₂ bevat maar één atoomsoort en is daarom niet-ontleedbaar, geen verbinding")),
    q("2.1", M("In welk opzicht verschilt een wetenschappelijk model van de echte wereld?",
               "Een model laat bewust bepaalde details weg", ["Een model laat altijd elk detail nauwkeurig zien", "Een model gebruik je alleen voor onzichtbare deeltjes", "Een model kun je nooit aanpassen na een ontdekking"],
               "Een model is een vereenvoudigde weergave waarmee je kunt verklaren en voorspellen")),
    q("1.3", M("Aceton kookt bij 56 °C. In welke fase bevindt aceton zich bij een temperatuur van 350 K?",
               "Gasfase, want 350 K is 77 °C", ["Vloeibare fase, want 350 K is 35 °C", "Vaste fase, want 350 K is onder nul", "Gasfase, want 350 is groter dan 56"],
               "Eerst omrekenen: 350 − 273 = 77 °C, dat is boven het kookpunt van 56 °C")),
    q("1.3", W("Een zuivere stof heeft tijdens het smelten één vaste temperatuur die constant blijft.",
               True, "Dat heet het smeltpunt; een mengsel heeft juist een smelttraject")),
], [
    # 4 herhaling (2 H2 + 2 H1)
    q("2.1", W("De moleculen van een vaste stof trillen op een vaste plek en raken elkaar.",
               True, "Ze kunnen niet langs elkaar bewegen, maar staan ook niet volledig stil")),
    q("2.4", W("Zolang een atoom elektrisch neutraal blijft, zijn het aantal protonen en het aantal elektronen aan elkaar gelijk.",
               True, "De ladingen 1+ en 1− heffen elkaar precies op")),
    q("1.1", M("Hoeveel liter vloeistof past er precies in een kubieke tank van 1,5 m³?",
               "1500 L", ["150 L", "15 L", "15 000 L"],
               "1 m³ = 1000 L, dus 1,5 × 1000 = 1500 L")),
    q("1.4", O("Waarom noem je bruine appelthee toch een oplossing?",
               "helder/doorzichtig/licht", "Een oplossing is altijd helder en mag een kleur hebben.",
               "Helderheid bepaalt of iets een oplossing is, niet of het kleurloos is")),
])


# ==============================================================================
# TOETS 149 — Gemengd H1+H2 (B): Formules, namen & kelvin
# ==============================================================================
toets(149, "Toets 149 — Gemengd H1+H2 (B): Formules, namen & kelvin", "🌡️", [
    # 10 zwak (6 H2 + 4 H1)
    q("2.3", M("Uit een slecht werkende kachel ontstaat het giftige gas CO. Welke systematische naam hoort bij deze formule?",
               "Koolstofmono-oxide", ["Monokoolstofmono-oxide", "Koolstofdioxide", "Koolstofoxide"],
               "Geen mono vooraan, maar bij de tweede atoomsoort schrijf je mono wel")),
    q("2.3", M("Een leerling schrijft voor fosforpentabromide de formule FBr₅ op. Wat klopt er niet?",
               "Het symbool van fosfor is P, dus PBr₅", ["Penta betekent vier in plaats van vijf", "Het symbool van broom is B, dus FB₅", "De 5 moet vóór de formule staan"],
               "F is fluor; fosfor heeft het symbool P")),
    q("2.3", I("Reken de molecuulmassa van SO₂ uit (S = 32,07 u; O = 16,00 u): ____ u",
               nl(mm("SO2")), "32,07 + 2 × 16,00 = 64,07 u; vergeet de index 2 bij O niet", 0.01)),
    q("2.4", M("Wanneer stelde Ernest Rutherford op basis van zijn proef met goudfolie het kernmodel voor?",
               "In 1911", ["In 1914", "In 1897", "In 1808"],
               "Rutherford kwam in 1911 met het kernmodel na zijn goudfolie-experiment")),
    q("2.4", I("Een atoomsoort heeft 70% atomen van 10 u en 30% van 11 u. Gewogen gemiddelde: ____ u",
               "10,3", "0,70 × 10 + 0,30 × 11 = 7,0 + 3,3 = 10,3 u", 0.05)),
    q("2.2", W("In het space-filling model zijn de bindingen tussen atomen getekend als losse stokjes.",
               False, "Stokjes zie je bij het ball-stickmodel; bij space-filling liggen de bollen tegen elkaar")),
    q("1.3", M("Welke van deze vier gemeten temperaturen is in werkelijkheid het laagst?",
               "265 K", ["−5 °C", "0 °C", "270 K"],
               "Reken alles om naar °C: 265 K = −8 °C en 270 K = −3 °C, dus 265 K is het koudst")),
    q("1.3", I("Vloeibare zuurstof kookt bij 90 K. Omgerekend naar graden Celsius is die temperatuur ____ °C.",
               "-183", "T(°C) = 90 − 273 = −183 °C")),
    q("1.3", M("Bij het afkoelen van een vloeistof meet je elke minuut: 64, 58, 52, 52, 52, 47 °C. Wat kun je hieruit opmaken?",
               "Het is een zuivere stof met stolpunt 52 °C", ["Het is een mengsel met stolpunt 64 °C", "Het is een zuivere stof met stolpunt 47 °C", "Het is een mengsel dat niet kan stollen"],
               "De temperatuur blijft constant op 52 °C: dat is één vast stolpunt")),
    q("1.4", W("Als je een basische oplossing zoals ammonia verdunt met water, stijgt de pH verder omhoog.",
               False, "Verdunnen brengt de pH altijd dichter bij 7, dus bij een base daalt de pH")),
], [
    # 6 overig (4 H2 + 2 H1)
    q("2.3", M("Je bekijkt 4 moleculen waterstofsulfide, geschreven als 4 H₂S. Hoeveel atomen tel je in totaal?",
               "12 atomen", ["7 atomen", "8 atomen", "9 atomen"],
               "H₂S + H₂S + H₂S + H₂S: vier keer 3 atomen = 12 atomen")),
    q("2.2", M("Welk bolletjesmodel kies je als je de bouw van een groot molecuul als suiker goed wilt laten zien?",
               "Het ball-stickmodel met stokjes", ["Het space-filling model zonder stokjes", "Het krentenbolmodel van Thomson", "Het dichte rooster van een metaal"],
               "Door de stokjes zie je overzichtelijk welke atomen aan elkaar vastzitten")),
    q("2.4", W("In het goudfolie-experiment van Rutherford vlogen de meeste alfadeeltjes dwars door het folie heen.",
               True, "Daaruit bleek dat een atoom voor het grootste deel uit lege ruimte bestaat")),
    q("2.1", W("In de gasfase botsen moleculen soms tegen elkaar en vliegen daarna weer uit elkaar.",
               True, "Ze smelten niet samen en blijven niet aan elkaar plakken")),
    q("1.1", M("Een fles bevat 1200 cm³ vloeistof. Hoeveel liter is dit volume?",
               "1,2 L", ["12 L", "120 L", "1 200 000 L"],
               "1 L = 1000 cm³, dus deel door 1000: 1200 : 1000 = 1,2 L")),
    q("1.4", W("Een suspensie bestaat uit fijne vaste deeltjes die zweven in een vloeistof.",
               True, "Zoals modderwater, scrubcrème of tandpasta")),
], [
    # 4 herhaling (2 H2 + 2 H1)
    q("2.2", W("Elke zuivere stof die in de natuur voorkomt, bestaat op microniveau uitsluitend uit moleculen.",
               False, "Metalen en edelgassen bestaan op microniveau uit losse atomen")),
    q("2.4", M("Een kern van fosfor wordt genoteerd als ³¹₁₅P. Uit hoeveel neutronen bestaat deze kern?",
               "16 neutronen", ["15 neutronen", "31 neutronen", "46 neutronen"],
               "Aantal neutronen = massagetal − atoomnummer = 31 − 15 = 16")),
    q("1.1", M("Welke van deze uitspraken over een blok van 2 kg ijzer en 2 kg katoen klopt?",
               "Ze hebben dezelfde massa, maar katoen heeft een groter volume", ["IJzer heeft een grotere massa dan katoen", "Katoen heeft een grotere dichtheid dan ijzer", "Beide blokken nemen precies evenveel ruimte in"],
               "Allebei wegen 2 kg; door de lagere dichtheid neemt katoen meer ruimte in")),
    q("1.3", O("Wat geeft de scheikundige notatie 'jood (g) → jood (s)' voor faseovergang aan?",
               "rijpen/gas naar vast", "Het rijpen van jood, van gas direct naar vast.",
               "(g) is gas en (s) is vast; vast naar gas heet sublimeren")),
])


# ==============================================================================
# TOETS 150 — Gemengd H1+H2 (C): Isotopen, gewogen gemiddelde & pH
# ==============================================================================
toets(150, "Toets 150 — Gemengd H1+H2 (C): Isotopen, gewogen gemiddelde & pH", "⚖️", [
    # 10 zwak (6 H2 + 4 H1)
    q("2.4", M("Een atoomsoort komt voor als 63 u (70%) en 65 u (30%). Welke schatting voor het gewogen gemiddelde is logisch?",
               "Dichter bij 63 u, ongeveer 63,6 u", ["Precies middenin, dus 64,0 u", "Dichter bij 65 u, ongeveer 64,4 u", "Hoger dan 65 u, ongeveer 66,0 u"],
               "0,70 × 63 + 0,30 × 65 = 44,1 + 19,5 = 63,6 u")),
    q("2.4", I("Een atoomsoort bestaat voor 60% uit 79 u en voor 40% uit 81 u. Gewogen gemiddelde: ____ u",
               "79,8", "0,60 × 79 + 0,40 × 81 = 47,4 + 32,4 = 79,8 u", 0.05)),
    q("2.4", M("Wat hebben twee isotopen van chloor (Cl-35 en Cl-37) precies met elkaar gemeen?",
               "Hetzelfde aantal protonen in de kern", ["Hetzelfde aantal neutronen in de kern", "Precies hetzelfde massagetal", "Dezelfde atoommassa in u"],
               "Isotopen zijn atomen van dezelfde atoomsoort: gelijk aantal protonen, ander aantal neutronen")),
    q("2.3", M("Wat is de systematische naam voor de verbinding N₂O₃?",
               "Distikstoftrioxide", ["Stikstoftrioxide", "Tristikstofdioxide", "Distikstofdioxide"],
               "Di = 2 stikstofatomen, tri = 3 zuurstofatomen")),
    q("2.3", I("In 5 CO₂ zitten in totaal ____ atomen (tel C én O mee).",
               "15", "Eén CO₂ heeft 1 + 2 = 3 atomen; vijf moleculen hebben 5 × 3 = 15 atomen")),
    q("2.2", W("De formule van propanol (C₃H₈O) laat zien dat dit molecuul uit twaalf verschillende atoomsoorten bestaat.",
               False, "Er zitten 3 atoomsoorten in (C, H en O) en 12 atomen in totaal")),
    q("1.4", M("Je hebt citroensap (pH 2) en regenwater (pH 5). Welke vloeistof is zuurder?",
               "Citroensap, want een lagere pH is zuurder", ["Regenwater, want 5 ligt dichter bij 7", "Allebei even zuur, want beide zijn onder 7", "Regenwater, want een hogere pH is zuurder"],
               "Hoe lager de pH onder 7, hoe sterker zuur en agressiever de oplossing")),
    q("1.4", M("Een leerling druppelt water bij een beker zeepoplossing (pH 10). Wat gebeurt er met de pH?",
               "De pH wordt lager en gaat richting 7", ["De pH wordt hoger en stijgt naar 14", "De pH blijft altijd precies op 10", "De pH schiet direct door naar 2"],
               "Door verdunnen met water wordt een base minder basisch: de pH daalt richting 7")),
    q("1.4", W("Een oplossing met pH 7 bestaat uit precies de helft zuur en de helft base.",
               False, "Een neutrale oplossing bevat geen zuur en geen base")),
    q("1.1", I("Een messing cilinder weegt 96 g bij een dichtheid van 2,4 g/cm³. Bereken het volume: ____ cm³.",
               "40", "V = m : ρ = 96 : 2,4 = 40 cm³")),
], [
    # 6 overig (4 H2 + 2 H1)
    q("2.4", M("Welke uitspraak over het periodiek systeem van Mendelejev is waar?",
               "Hij liet lege vakjes open voor nog onbekende atoomsoorten", ["Hij had alle 118 atoomsoorten zelf al ontdekt", "Hij rangschikte de stoffen op hun kleur en geur", "Hij zette alleen gassen in zijn tabel"],
               "Mendelejev voorspelde zelfs eigenschappen van nog niet ontdekte atoomsoorten")),
    q("2.2", M("In een schema staat de losse letter O (zonder index 2). Wat duidt die losse O aan?",
               "Eén enkel zuurstofatoom", ["De stof zuurstof in de lucht", "Een compleet zuurstofmolecuul", "Een verbinding van twee atomen"],
               "De stof zuurstof is O₂; de losse letter O is één atoom")),
    q("2.1", W("Met een goed scheikundig model kun je naast verklaren ook voorspellen wat er gebeurt.",
               True, "Modellen worden gebruikt om te verklaren én om te voorspellen")),
    q("2.3", M("Hoe bereken je de molecuulmassa van NO₂ (N = 14,01 u; O = 16,00 u)?",
               "14,01 + 2 × 16,00 = 46,01 u", ["2 × 14,01 + 16,00 = 44,02 u", "14,01 + 16,00 = 30,01 u", "14,01 × 16,00 × 2 = 448,32 u"],
               "De index 2 staat achter de O, dus je neemt twee O-atomen en één N-atoom")),
    q("1.3", M("Kwik smelt bij 234 K. In welke fase is kwik bij een temperatuur van −50 °C?",
               "Vast, want −50 °C is 223 K", ["Vloeibaar, want −50 is lager dan 234", "Gas, want kwik verdampt onder nul", "Vloeibaar, want 234 K is −39 °C en −50 ligt erboven"],
               "−50 + 273 = 223 K; dat is lager dan het smeltpunt 234 K, dus vast")),
    q("1.3", W("Wanneer droogijs direct van vast naar gas overgaat zonder te smelten, heet die overgang sublimeren.",
               True, "Bijvoorbeeld droogijs of ijsblokjes in de vriezer")),
], [
    # 4 herhaling (2 H2 + 2 H1)
    q("2.2", W("In het kleurenmodel voor moleculen is waterstof wit en zuurstof rood.",
               True, "De standaardkleuren zijn C zwart, H wit en O rood")),
    q("2.4", W("Alle atomen hebben altijd evenveel neutronen als protonen in de kern.",
               False, "Het aantal neutronen kan gelijk zijn, maar is vaak groter dan het aantal protonen")),
    q("1.4", M("Uit een parfumflesje komen minuscule druppeltjes vloeistof in de lucht. Welk mengsel is dat?",
               "Nevel", ["Rook", "Schuim", "Emulsie"],
               "Fijn verdeelde vloeistofdruppeltjes in een gas vormen een nevel")),
    q("1.1", O("Waarom heeft een klein stukje koper dezelfde dichtheid als een zware koperen staaf?",
               "stofeigenschap/hoeveelheid/verhouding/volume", "Dichtheid is een stofeigenschap en hangt niet van de hoeveelheid af.",
               "Bij meer massa hoort evenredig meer volume, zodat m/V gelijk blijft")),
])


# ==============================================================================
# TOETS 151 — Gemengd H1+H2 (D): Molecuulmassa, verbinding & fasen
# ==============================================================================
toets(151, "Toets 151 — Gemengd H1+H2 (D): Molecuulmassa, verbinding & fasen", "🧮", [
    # 10 zwak (6 H2 + 4 H1)
    q("2.3", M("Een fabriek stoot het gas zwaveltrioxide (SO₃) uit. Bereken de molecuulmassa (S = 32,07 u; O = 16,00 u).",
               nl(mm("SO3")) + " u", ["48,07 u", "64,07 u", "112,21 u"],
               "32,07 + 3 × 16,00 = 80,07 u")),
    q("2.3", I("Bereken de molecuulmassa van H₂S (H = 1,008 u; S = 32,07 u): ____ u",
               nl(mm("H2S")), "2 × 1,008 + 32,07 = 34,086 ≈ 34,09 u", 0.01)),
    q("2.3", M("Hoeveel H-atomen zitten er samen in 3 moleculen ammoniak (3 NH₃)?",
               "9 H-atomen", ["3 H-atomen", "6 H-atomen", "12 H-atomen"],
               "NH₃ + NH₃ + NH₃: drie keer 3 H = 9 H-atomen (en 12 atomen in totaal)")),
    q("2.2", M("Kies uit de onderstaande vier voorbeelden de enige echte verbinding.",
               "Methaan (CH₄)", ["Waterstof (H₂)", "Helium (He)", "Koper (Cu)"],
               "Een verbinding bestaat uit twee of meer verschillende atoomsoorten")),
    q("2.2", W("De stof chloor (Cl₂) is een verbinding omdat er twee atomen in elk molecuul zitten.",
               False, "Beide atomen zijn van dezelfde atoomsoort (Cl), dus het is geen verbinding")),
    q("2.4", M("In de vergelijking van het atoom met een voetbalstadion stelt een mug op de middenstip iets voor. Wat?",
               "De kleine atoomkern in het midden", ["Eén elektron aan de rand van het stadion", "Een volledig molecuul water", "De hele elektronenwolk om de kern"],
               "De kern is extreem klein vergeleken met de totale grootte van het atoom")),
    q("1.3", M("Benzine kookt over een gebied van 40 °C tot 180 °C. Wat weet je daardoor zeker?",
               "Benzine is een mengsel met een kooktraject", ["Benzine is een zuivere stof met twee kookpunten", "Benzine kan niet verdampen onder 180 °C", "Benzine heeft geen moleculen"],
               "Een kooktraject hoort bij een mengsel; een zuivere stof heeft één kookpunt")),
    q("1.3", I("Op een zomerdag geeft de buitenthermometer 27 °C aan. Hoeveel kelvin is dat? ____ K",
               "300", "T(K) = 27 + 273 = 300 K")),
    q("1.1", M("Een kunststof blok heeft een dichtheid van 1150 kg/m³. Hoeveel g/cm³ is dat?",
               "1,15 g/cm³", ["11,5 g/cm³", "115 g/cm³", "0,115 g/cm³"],
               "Van kg/m³ naar g/cm³ deel je door 1000: 1150 : 1000 = 1,15")),
    q("1.4", W("Tandpasta en scrubcrème zijn voorbeelden van een suspensie.",
               True, "Ze bevatten fijne vaste deeltjes verdeeld in een vloeistof")),
], [
    # 6 overig (4 H2 + 2 H1)
    q("2.4", I("Fluor-19 staat op plaats 9 in het periodiek systeem. Vul het aantal neutronen in: ____.",
               "10", "19 − 9 = 10 neutronen")),
    q("2.4", W("Thomson vergeleek het atoom met een krentenbol waarin negatieve elektronen als krenten zitten.",
               True, "Dat was het atoommodel van Thomson uit 1897")),
    q("2.1", M("Je ziet witte damp boven een pan kokend water. Op welk niveau beschrijf je deze waarneming?",
               "Op macroniveau", ["Op microniveau", "Op atoomniveau", "Op kernniveau"],
               "Alles wat je met je zintuigen waarneemt, hoort bij het macroniveau")),
    q("2.2", W("Edelgassen zoals argon bestaan op microniveau uit losse atomen.",
               True, "Net als metalen vormen edelgassen geen moleculen")),
    q("1.1", M("Je schenkt 250 mL spiritus (dichtheid 0,80 g/mL) in een maatcilinder. Wat is de massa van deze hoeveelheid?",
               "200 g", ["312,5 g", "250,8 g", "0,0032 g"],
               "m = ρ × V = 0,80 × 250 = 200 g")),
    q("1.4", W("Rook is een voorbeeld van kleine vloeistofdruppeltjes in een gas.",
               False, "Rook bestaat uit vaste deeltjes in een gas; vloeistofdruppeltjes in gas heten nevel")),
], [
    # 4 herhaling (2 H2 + 2 H1)
    q("2.3", M("In de industrie ontstaat zwaveltrioxide. Met welke scheikundige formule noteer je deze stof?",
               "SO₃", ["S₃O", "SO₂", "S₂O₃"],
               "Geen voorvoegsel vooraan = één S; tri = drie O")),
    q("2.1", W("In een vloeistof zitten de moleculen ver van elkaar op grote afstand.",
               False, "In een vloeistof raken de moleculen elkaar nog steeds, maar ze bewegen langs elkaar")),
    q("1.3", M("Welke pijlnotatie past bij het condenseren van waterdamp op een koude spiegel?",
               "water (g) → water (l)", ["water (l) → water (g)", "water (g) → water (s)", "water (s) → water (l)"],
               "Condenseren is de overgang van gas (g) naar vloeistof (l)")),
    q("1.4", O("Wat is de taak van eigeel als emulgator in mayonaise?",
               "gemengd/ontmeng/bij elkaar/lagen", "Het zorgt ervoor dat de olie en het water gemengd blijven.",
               "Zonder emulgator scheiden de twee vloeistoffen zich weer in aparte lagen")),
])


# ==============================================================================
# TOETS 152 — Gemengd H1+H2 (E): Atoommodellen, eenheden & trajecten
# ==============================================================================
toets(152, "Toets 152 — Gemengd H1+H2 (E): Atoommodellen, eenheden & trajecten", "🔭", [
    # 10 zwak (6 H2 + 4 H1)
    q("2.4", M("Welk atoommodel hoort bij de ontdekking van een kleine, positief geladen atoomkern?",
               "Het model van Rutherford uit 1911", ["Het krentenbolmodel van Thomson", "Het bolletjesmodel van Dalton", "De tabel van Mendelejev"],
               "Rutherford ontdekte de kern in 1911 met goudfolie")),
    q("2.4", W("De beroemde goudfolieproef van Rutherford leverde destijds het bewijs voor het bestaan van elektronen.",
               False, "Thomson ontdekte de elektronen; Rutherford ontdekte de atoomkern")),
    q("2.4", M("Een zwavelatoom is elektrisch neutraal en telt 16 protonen plus 18 neutronen. Hoeveel elektronen horen daarbij?",
               "16 elektronen", ["18 elektronen", "34 elektronen", "2 elektronen"],
               "In een neutraal atoom is het aantal elektronen gelijk aan het aantal protonen")),
    q("2.3", M("Wat betekent het cijfer 4 in de schrijfwijze 4 H₂O?",
               "Er zijn vier watermoleculen", ["Er zitten vier H-atomen in één molecuul", "Er zitten vier O-atomen in één molecuul", "Het molecuul heeft massa 4 u"],
               "De coëfficiënt vóór de formule telt het aantal moleculen")),
    q("2.3", I("Reken de molecuulmassa van CS₂ uit (C = 12,01 u; S = 32,07 u): ____ u",
               nl(mm("CS2")), "12,01 + 2 × 32,07 = 76,15 u", 0.01)),
    q("2.1", M("Behalve voor heel kleine deeltjes gebruik je modellen ook voor heel grote verschijnselen. Welk voorbeeld past daarbij?",
               "Een model van het weer of het zonnestelsel", ["Een foto van een plastic bekerglas", "Een thermometer in kokend water", "Een weegschaal in het klaslokaal"],
               "Modellen helpen bij zaken die te klein of te groot zijn om direct te overzien")),
    q("1.1", M("Een jerrycan heeft een inhoud van 3500 cm³. Hoeveel liter past er precies in deze jerrycan?",
               "3,5 L", ["35 L", "350 L", "3 500 000 L"],
               "1 L = 1000 cm³, dus 3500 : 1000 = 3,5 L")),
    q("1.1", I("Een tank bevat 2500 L diesel met dichtheid 840 kg/m³. Eerst omrekenen: 2500 L = ____ m³.",
               "2,5", "1 m³ = 1000 L, dus 2500 : 1000 = 2,5 m³", 0.01)),
    q("1.3", M("Een blokje kaarsvet begint zacht te worden bij 48 °C en is pas bij 55 °C helemaal vloeibaar. Wat is kaarsvet?",
               "Een mengsel, want het heeft een smelttraject", ["Een zuivere stof met twee smeltpunten", "Een verbinding van één atoomsoort", "Een vaste oplossing zonder smeltpunt"],
               "Smelten over een temperatuurbereik heet een smelttraject en wijst op een mengsel")),
    q("1.4", W("Een heldere blauwe vloeistof kan nooit een oplossing zijn, want oplossingen zijn altijd kleurloos.",
               False, "Een oplossing is helder, maar hoeft niet kleurloos te zijn")),
], [
    # 6 overig (4 H2 + 2 H1)
    q("2.3", M("Op een etiket in het lab staat de formule PCl₃. Welke officiële systematische naam geef je aan dit molecuul?",
               "Fosfortrichloride", ["Monofosfortrichloride", "Fosforchloride", "Trifosforchloride"],
               "Geen mono vooraan; drie keer Cl = trichloride")),
    q("2.2", I("Hoeveel verschillende atoomsoorten bevat een mengsel van O₂-gas en N₂-gas? ____",
               "2", "Zuurstof (O) en stikstof (N): twee atoomsoorten")),
    q("2.2", W("In het kleurenmodel voor atomen wordt koolstof zwart weergegeven.",
               True, "C = zwart, H = wit, O = rood")),
    q("2.4", W("In het goudfolie-experiment kaatste slechts een heel klein deel van de deeltjes terug.",
               True, "Alleen de deeltjes die de kleine kern raakten, kaatsten terug")),
    q("1.3", M("Op een koude winterochtend zit er rijp op het gras: waterdamp werd direct ijs. Hoe heet die overgang?",
               "Rijpen", ["Sublimeren", "Stollen", "Condenseren"],
               "Gas direct naar vast heet rijpen")),
    q("1.4", W("Zoutzuur (pH 1) is agressiever dan azijn (pH 3).",
               True, "Een lagere pH betekent een sterker zuur")),
], [
    # 4 herhaling (2 H2 + 2 H1)
    q("2.1", M("Wat gebeurt er op microniveau als een suikerklontje oplost in thee?",
               "De suikermoleculen verdelen zich los tussen de watermoleculen", ["De suikermoleculen veranderen in watermoleculen", "De suikermoleculen verdwijnen uit het kopje", "De suikermoleculen vormen samen een vaste laag"],
               "De moleculen blijven bestaan, maar zitten los verdeeld tussen het water")),
    q("2.2", W("Het symbool Fe staat voor de atoomsoort fluor.",
               False, "Fe is ijzer; fluor heeft het symbool F")),
    q("1.1", M("Een steen van 150 g heeft een volume van 60 cm³. Wat is de dichtheid van de steen?",
               "2,5 g/cm³", ["0,4 g/cm³", "9000 g/cm³", "90 g/cm³"],
               "ρ = m : V = 150 : 60 = 2,5 g/cm³")),
    q("1.3", O("Waarom kun je 300 K en 30 °C niet zomaar vergelijken zonder om te rekenen?",
               "schaal/eenhed/273/omreken", "Het zijn verschillende eenheden; eerst moet je 300 K omrekenen naar 27 °C.",
               "300 K = 27 °C, wat lager is dan 30 °C")),
])


# ==============================================================================
# TOETS 153 — Gemengd H1+H2 (F): Atomen tellen, V = m/ρ & emulsies
# ==============================================================================
toets(153, "Toets 153 — Gemengd H1+H2 (F): Atomen tellen, V = m/ρ & emulsies", "🧩", [
    # 10 zwak (6 H2 + 4 H1)
    q("2.3", M("In 2 C₂H₆O (twee moleculen alcohol) tel je eerst de atomen in één molecuul (9). Hoeveel atomen zijn er in 2 C₂H₆O?",
               "18 atomen", ["11 atomen", "9 atomen", "12 atomen"],
               "C₂H₆O + C₂H₆O: 9 + 9 = 18 atomen")),
    q("2.3", I("In 3 N₂O₅ zitten samen ____ O-atomen.",
               "15", "N₂O₅ + N₂O₅ + N₂O₅: drie keer 5 O-atomen = 15")),
    q("2.3", W("De juiste naam van CCl₄ is monokoolstoftetrachloride.",
               False, "Voor de eerste atoomsoort laat je mono weg: koolstoftetrachloride")),
    q("2.4", M("In een monster zitten 90% lichte atomen van 20 u en 10% zwaardere van 22 u. Welke gewogen massa hoort daarbij?",
               "20,2 u", ["21,0 u", "21,8 u", "20,0 u"],
               "0,90 × 20 + 0,10 × 22 = 18,0 + 2,2 = 20,2 u")),
    q("2.4", I("Calcium-40 heeft als atoomnummer 20. Hoeveel neutronen bevinden zich in één kern? ____",
               "20", "40 − 20 = 20 neutronen")),
    q("2.2", W("De zuivere stof H₂ (waterstof) is een verbinding.",
               False, "H₂ bestaat uit één atoomsoort en is niet-ontleedbaar")),
    q("1.1", M("Een blok hout weegt 210 g en heeft een dichtheid van 0,70 g/cm³. Wat is het volume?",
               "300 cm³", ["147 cm³", "0,0033 cm³", "210,7 cm³"],
               "V = m : ρ = 210 : 0,70 = 300 cm³; vermenigvuldigen geeft 147 en dat is fout")),
    q("1.1", M("Het voorvoegsel 'milli' in milliliter (mL) betekent welk getal?",
               "Een duizendste (0,001)", ["Duizend (1000)", "Een honderdste (0,01)", "Een miljoenste"],
               "1 mL = 0,001 L, dus 1000 mL = 1 L")),
    q("1.4", M("Na het staan van een geschudde fles olie (0,92 g/cm³) en water (1,00 g/cm³) vormen zich twee lagen. Welke ligt onderop?",
               "Het water, door de grotere dichtheid", ["De olie, omdat die stroperiger is", "Het water, door de kleinere dichtheid", "De lagen blijven altijd gemengd"],
               "De vloeistof met de grootste dichtheid zakt naar beneden")),
    q("1.4", W("Een suspensie kun je herkennen aan het feit dat hij altijd volledig helder en kleurloos is.",
               False, "Een suspensie is troebel en gekleurd of wit, nooit helder")),
], [
    # 6 overig (4 H2 + 2 H1)
    q("2.4", M("Welke deeltjes in het atoom hebben een lading van 1+?",
               "Protonen in de kern", ["Neutronen in de kern", "Elektronen in de wolk", "Alle deeltjes in de kern"],
               "Protonen zijn 1+, elektronen zijn 1− en neutronen zijn neutraal (0)")),
    q("2.2", M("In welk model liggen de atoombollen direct tegen elkaar aan, zonder zichtbare stokjes?",
               "Het space-filling model", ["Het ball-stickmodel", "Het krentenbolmodel", "Het kernmodel"],
               "Space-filling laat zien hoeveel ruimte de atomen innemen")),
    q("2.1", W("Alle afzonderlijke moleculen binnen één zuivere stof zijn volledig aan elkaar gelijk.",
               True, "Een zuivere stof bestaat uit één soort moleculen")),
    q("2.3", M("Kwartszand bestaat grotendeels uit siliciumdioxide. Welke molecuulformule past bij die naam?",
               "SiO₂", ["SO₂", "Si₂O", "SiO"],
               "Silicium = Si (één atoom), dioxide = twee O-atomen")),
    q("1.3", I("Een stof wordt verwarmd en je meet: 15, 28, 42, 42, 42, 55 °C. Het smeltpunt is ____ °C.",
               "42", "De temperatuur blijft tijdens het smelten constant op 42 °C")),
    q("1.3", W("Het absolute nulpunt van 0 K komt overeen met −273 °C.",
               True, "Lager dan 0 K (−273 °C) kan een temperatuur niet worden")),
], [
    # 4 herhaling (2 H2 + 2 H1)
    q("2.4", W("In de notatie ³⁵₁₇Cl geeft het getal 35 het massagetal aan.",
               True, "Boven staat het massagetal (p + n), onder het atoomnummer (p)")),
    q("2.1", M("Hoe komt het dat je de geur van versgebakken brood door de hele keuken ruikt?",
               "Geurmoleculen bewegen vrij door de lucht", ["De lucht staat stil rond de oven", "Brood verandert in een vloeistof", "Moleculen in lucht raken elkaar steeds"],
               "In een gas bewegen de moleculen vrij en snel door de ruimte")),
    q("1.4", M("Welke van deze mengsels is een voorbeeld van schuim?",
               "Slagroom of de schuimkraag op frisdrank", ["Mist boven een sloot", "Zwarte rook uit een schoorsteen", "Zout opgelost in warm water"],
               "Schuim is gas fijn verdeeld in een vloeistof of vaste stof")),
    q("1.1", O("Wat moet je doen om een dichtheid van g/cm³ om te rekenen naar kg/m³?",
               "1000/duizend", "Je vermenigvuldigt het getal met 1000.",
               "Bijvoorbeeld: water is 1,0 g/cm³ = 1000 kg/m³")),
])


# ==============================================================================
# TOETS 154 — Gemengd H1+H2 (G): Naamgeving, kernen & faseovergangen
# ==============================================================================
toets(154, "Toets 154 — Gemengd H1+H2 (G): Naamgeving, kernen & faseovergangen", "✍️", [
    # 10 zwak (6 H2 + 4 H1)
    q("2.3", M("Koolstoftetrafluoride (CF₄) is een sterk broeikasgas. Hoeveel losse atomen vormen samen één molecuul?",
               "5 atomen", ["4 atomen", "2 atomen", "8 atomen"],
               "1 C-atoom + 4 F-atomen = 5 atomen")),
    q("2.3", M("Lachgas heeft de molecuulformule N₂O. Welke systematische naam gebruik je in de scheikunde?",
               "Distikstofmono-oxide", ["Stikstofdioxide", "Distikstofoxide", "Monostikstofdioxide"],
               "Di = twee N; bij de tweede atoomsoort noem je mono wel")),
    q("2.3", I("Reken de molecuulmassa van N₂O₃ uit (N = 14,01 u; O = 16,00 u): ____ u",
               nl(mm("N2O3")), "2 × 14,01 + 3 × 16,00 = 28,02 + 48,00 = 76,02 u", 0.01)),
    q("2.4", M("Een zuurstof-18-atoom heeft atoomnummer 8. Hoe is de kern van dit atoom opgebouwd?",
               "8 protonen en 10 neutronen", ["8 protonen en 18 neutronen", "10 protonen en 8 neutronen", "8 protonen en 8 neutronen"],
               "Protonen = 8; neutronen = 18 − 8 = 10")),
    q("2.4", W("De begrippen 'atoomkern' en 'proton' zijn twee namen voor precies hetzelfde deeltje.",
               False, "De atoomkern bevat zowel protonen als neutronen")),
    q("2.2", M("Waarom kun je de stof water (H₂O) wél ontleden, maar de stof zuurstof (O₂) niet?",
               "Water bevat twee atoomsoorten en zuurstof maar één", ["Water is een vloeistof en zuurstof een gas", "Water heeft grotere moleculen dan elke andere stof", "Zuurstof bestaat helemaal niet uit atomen"],
               "Alleen verbindingen (≥ 2 atoomsoorten) zijn ontleedbaar")),
    q("1.3", M("Ethanol smelt bij −114 °C en kookt bij 78 °C. In welke fase is ethanol bij 20 °C?",
               "Vloeibaar", ["Vast", "Gasvormig", "Half vast en half gas"],
               "20 °C ligt tussen het smeltpunt (−114 °C) en het kookpunt (78 °C)")),
    q("1.3", I("Als waterdamp in vrieskou zonder vloeibare tussenstap verandert in ijskristallen, heet dat ____.",
               "rijpen|rijping|het rijpen", "Gas → vast is rijpen; andersom is sublimeren")),
    q("1.1", M("Een metalen cilinder van 50 cm³ weegt 445 g. De dichtheid is 8,9 g/cm³. Welk metaal is het?",
               "Koper (8,9 g/cm³)", ["IJzer (7,9 g/cm³)", "Aluminium (2,7 g/cm³)", "Lood (11,3 g/cm³)"],
               "445 : 50 = 8,9 g/cm³, dat is de stofeigenschap van koper")),
    q("1.4", W("Als de zon op ochtendmist schijnt, verdampen de waterdruppeltjes en wordt de lucht helder.",
               True, "Mist is een nevel van waterdruppeltjes in lucht")),
], [
    # 6 overig (4 H2 + 2 H1)
    q("2.3", M("In 6 NH₃ zitten hoeveel N-atomen?",
               "6 N-atomen", ["18 N-atomen", "1 N-atoom", "24 N-atomen"],
               "Elk molecuul NH₃ bevat 1 N-atoom; zes moleculen dus 6 N-atomen")),
    q("2.4", I("Het kernmodel van Rutherford werd gepubliceerd in het jaartal ____.",
               "1911", "Onthoud: Rutherford = 1911 (goudfolie-experiment)", 0)),
    q("2.2", W("De atoomsoorten in groep 18 van het periodiek systeem heten de edelgassen.",
               True, "Zoals helium, neon en argon")),
    q("2.1", W("Op microniveau kun je losse moleculen met een gewone schoolmicroscoop bekijken.",
               False, "Moleculen zijn veel te klein voor een gewone microscoop")),
    q("1.1", M("Je hebt een kleine en een grote staaf van puur ijzer. Welke grootheid is voor beide staven gelijk?",
               "De dichtheid", ["De massa", "Het volume", "De lengte"],
               "Dichtheid is een stofeigenschap en hangt niet van de grootte af")),
    q("1.4", M("Welk huishoudmiddel is basisch (pH boven 7)?",
               "Ammonia of zeepoplossing", ["Citroensap", "Schoonmaakazijn", "Gedestilleerd water"],
               "Zuren hebben pH < 7, water pH 7 en basen zoals ammonia hebben pH > 7")),
], [
    # 4 herhaling (2 H2 + 2 H1)
    q("2.2", W("Een verbinding heeft altijd minstens twee verschillende atoomsoorten in elk molecuul.",
               True, "Anders is het een niet-ontleedbare stof")),
    q("2.4", M("Welk deeltje heeft een massa van ongeveer 1 u en geen elektrische lading?",
               "Een neutron", ["Een proton", "Een elektron", "Een molecuul"],
               "Proton (1+, 1 u), neutron (0, 1 u), elektron (1−, vrijwel 0 u)")),
    q("1.3", W("Tijdens het koken van een mengsel blijft de temperatuur op één vaste waarde steken.",
               False, "Een mengsel heeft een kooktraject: de temperatuur blijft stijgen")),
    q("1.4", O("Wat is het verschil tussen rook en nevel?",
               "vast/vloeistof/druppel", "Rook bevat vaste deeltjes in een gas en nevel bevat vloeistofdruppeltjes in een gas.",
               "Beide zijn troebele mengsels in een gas, maar de verdeelde stof verschilt")),
])


# ==============================================================================
# TOETS 155 — Gemengd H1+H2 (H): Modellen, gewogen massa & oplossingen
# ==============================================================================
toets(155, "Toets 155 — Gemengd H1+H2 (H): Modellen, gewogen massa & oplossingen", "🫧", [
    # 10 zwak (6 H2 + 4 H1)
    q("2.4", M("Chloor in zeewater bestaat uit 75% atomen van 35 u en 25% van 37 u. Bereken het gewogen gemiddelde.",
               "35,5 u", ["36,0 u", "36,5 u", "35,0 u"],
               "0,75 × 35 + 0,25 × 37 = 26,25 + 9,25 = 35,5 u")),
    q("2.4", I("Een atoomsoort heeft 80% atomen van 11 u en 20% van 10 u. Gemiddelde massa: ____ u",
               "10,8", "0,80 × 11 + 0,20 × 10 = 8,8 + 2,0 = 10,8 u", 0.05)),
    q("2.3", M("Wat is de systematische naam van de stof P₂O₅?",
               "Difosforpentaoxide", ["Fosforpentaoxide", "Pentafosfordioxide", "Difosforoxide"],
               "Di = 2 fosforatomen, penta = 5 zuurstofatomen")),
    q("2.3", I("Bereken de molecuulmassa van C₂H₆ (C = 12,01 u; H = 1,008 u): ____ u",
               nl(mm("C2H6")), "2 × 12,01 + 6 × 1,008 = 24,02 + 6,048 = 30,068 ≈ 30,07 u", 0.01)),
    q("2.1", M("In het verhaal over de honden met een blauwe vacht werd een wit poeder blauw door water. Welke stof was dat?",
               "Kopersulfaat", ["Keukenzout", "Krijtpoeder", "Suiker"],
               "Wit kopersulfaat kleurt blauw zodra het in contact komt met water")),
    q("2.2", W("De formule 3 O₂ stelt drie losse zuurstofatomen voor.",
               False, "3 O₂ zijn drie zuurstofmoleculen, en dat zijn samen 6 zuurstofatomen")),
    q("1.1", M("Een kubus heeft zijden van 2,0 cm, 3,0 cm en 5,0 cm en weegt 75 g. Wat is de dichtheid?",
               "2,5 g/cm³", ["7,5 g/cm³", "0,4 g/cm³", "2250 g/cm³"],
               "Volume = 2,0 × 3,0 × 5,0 = 30 cm³; dichtheid = 75 : 30 = 2,5 g/cm³")),
    q("1.1", M("Een vliegtuig gebruikt 2000 L kerosine (ρ = 800 kg/m³). Hoeveel kilogram kerosine is dat?",
               "1600 kg", ["1 600 000 kg", "400 kg", "2,5 kg"],
               "Eerst 2000 L = 2,0 m³; dan m = 800 × 2,0 = 1600 kg")),
    q("1.4", W("Schoonmaakazijn met pH 3 is zwakker zuur dan regenwater met pH 5.",
               False, "Hoe lager de pH, hoe zuurder: pH 3 is dus zuurder dan pH 5")),
    q("1.3", I("Een laboratoriumoven staat ingesteld op 320 K. Op de Celsiusschaal is dat ____ °C.",
               "47", "320 − 273 = 47 °C")),
], [
    # 6 overig (4 H2 + 2 H1)
    q("2.1", W("In een gas blijven moleculen na een botsing aan elkaar vastzitten.",
               False, "Na een botsing kaatsen gasmoleculen weer uit elkaar")),
    q("2.2", M("In het Miller-Urey-experiment bootste men de jonge aarde na. Welke belangrijke bouwstenen ontstonden daarbij?",
               "Onder andere suikers en aminozuren", ["Alleen losse edelgassen", "Zuiver ijzer en koper", "Alleen water en zand"],
               "Door vonken in het gasmengsel ontstonden eenvoudige bouwstenen zoals aminozuren")),
    q("2.4", W("Elektronen bewegen in een grote wolk om de atoomkern heen.",
               True, "Protonen en neutronen zitten in de kern, elektronen in de wolk")),
    q("2.3", M("Hoeveel atomen tel je in totaal in 4 moleculen methaan (4 CH₄)?",
               "20 atomen", ["9 atomen", "16 atomen", "5 atomen"],
               "Eén CH₄ heeft 5 atomen; 4 × 5 = 20 atomen")),
    q("1.3", M("Zwaveldioxide heeft een kookpunt van 263 K. Bij 25 °C (298 K) koel je het langzaam af. Bij welke temperatuur condenseert het?",
               "Bij 263 K", ["Bij 298 K", "Bij 273 K", "Bij 0 K"],
               "Het condensatiepunt is gelijk aan het kookpunt: 263 K")),
    q("1.4", W("Mayonaise blijft gemengd door een emulgator, maar blijft een troebele emulsie.",
               True, "Een emulgator maakt van een emulsie geen heldere oplossing")),
], [
    # 4 herhaling (2 H2 + 2 H1)
    q("2.2", M("Welke kleur krijgt een koolstofatoom volgens de afspraak in molecuulmodellen?",
               "Zwart", ["Wit", "Rood", "Geel"],
               "C = zwart, H = wit, O = rood")),
    q("2.4", W("Mendelejev ordende atoomsoorten met vergelijkbare eigenschappen onder elkaar in groepen.",
               True, "Een verticale kolom in het periodiek systeem heet een groep")),
    q("1.1", M("Een voorwerp met dichtheid 0,85 g/cm³ leg je in een bak water (1,0 g/cm³). Wat gebeurt er?",
               "Het blijft drijven", ["Het zinkt naar de bodem", "Het lost direct op", "Het blijft in het midden hangen"],
               "Een kleinere dichtheid dan water betekent drijven")),
    q("1.3", O("Waaraan herken je aan een temperatuurmeting tijdens het smelten dat je een zuivere stof hebt?",
               "constant/gelijk/stijgt niet/één", "De temperatuur blijft tijdens het smelten constant op één waarde.",
               "Bij een mengsel stijgt de temperatuur tijdens het smelten (smelttraject)")),
])


# ==============================================================================
# TOETS 156 — Gemengd H1+H2 (I): Rekenen in H1 en H2 (proefwerkstijl)
# ==============================================================================
toets(156, "Toets 156 — Gemengd H1+H2 (I): Rekenen in H1 en H2 (proefwerkstijl)", "📊", [
    # 10 zwak (6 H2 + 4 H1)
    q("2.3", M("Een leerling berekent de molecuulmassa van CO₂ als 12,01 + 16,00 = 28,01 u. Welke fout is gemaakt?",
               "De index 2 achter de O is vergeten", ["De atoommassa van C is verkeerd gekozen", "De massa van O moet door 2 gedeeld worden", "De uitkomst is goed voor CO₂"],
               "CO₂ heeft twee O-atomen: 12,01 + 2 × 16,00 = 44,01 u")),
    q("2.3", I("Reken de molecuulmassa van CF₄ uit (C = 12,01 u; F = 19,00 u): ____ u",
               nl(mm("CF4")), "12,01 + 4 × 19,00 = 12,01 + 76,00 = 88,01 u", 0.01)),
    q("2.3", M("Hoeveel O-atomen zitten er in 3 moleculen glucose (3 C₆H₁₂O₆)?",
               "18 O-atomen", ["6 O-atomen", "9 O-atomen", "72 O-atomen"],
               "Eén molecuul heeft 6 O-atomen; drie moleculen hebben 3 × 6 = 18 O-atomen")),
    q("2.4", I("Zilver bestaat voor precies de helft uit atomen van 107 u en voor de helft uit 109 u. Gewogen massa: ____ u",
               "108", "Bij gelijke percentages (50/50) ligt het gemiddelde precies middenin: 108 u", 0.05)),
    q("2.4", M("Een neutraal zwavel-34-atoom heeft atoomnummer 16. Welke aantallen deeltjes kloppen?",
               "16 protonen, 18 neutronen, 16 elektronen", ["16 protonen, 16 neutronen, 18 elektronen", "18 protonen, 16 neutronen, 18 elektronen", "16 protonen, 34 neutronen, 16 elektronen"],
               "Protonen = 16, elektronen = 16 (neutraal), neutronen = 34 − 16 = 18")),
    q("2.2", W("De schrijfwijze 2 NH₃ laat zien dat er zes verschillende soorten atomen aanwezig zijn.",
               False, "Er zitten maar 2 atoomsoorten in (N en H); het totaal aantal atomen is 8")),
    q("1.1", M("Een fles bevat 480 g van een vloeistof met dichtheid 1,2 g/mL. Hoeveel mL zit er in de fles?",
               "400 mL", ["576 mL", "0,0025 mL", "481,2 mL"],
               "V = m : ρ = 480 : 1,2 = 400 mL")),
    q("1.1", I("Reken om: 0,65 g/cm³ = ____ kg/m³.",
               "650", "0,65 × 1000 = 650 kg/m³")),
    q("1.3", M("Welke temperatuur ligt het dichtst bij het kookpunt van water (100 °C)?",
               "370 K", ["270 K", "100 K", "450 K"],
               "Water kookt bij 100 + 273 = 373 K; 370 K (97 °C) zit daar vlakbij")),
    q("1.4", W("Als je zoutzuur (pH 2) verdunt met veel water, gaat de pH omhoog richting 7.",
               True, "Een zuur wordt minder zuur door te verdunnen, dus de pH stijgt richting 7")),
], [
    # 6 overig (4 H2 + 2 H1)
    q("2.3", M("Wat is de formule van de stof fosforpentachloride?",
               "PCl₅", ["FCl₅", "P₅Cl", "PCl₃"],
               "Fosfor = P, penta = 5, chloride = Cl")),
    q("2.4", M("Welk atoommodel stelde het atoom voor als een massief, ondeelbaar bolletje?",
               "Het atoommodel van Dalton", ["Het krentenbolmodel van Thomson", "Het kernmodel van Rutherford", "Het ball-stickmodel"],
               "Dalton dacht aan ondeelbare bolletjes; later kwamen elektronen en de kern")),
    q("2.2", W("Metalen zoals koper en aluminium bestaan op microniveau uit losse moleculen van twee atomen.",
               False, "Metalen en edelgassen bestaan op microniveau uit losse atomen, geen moleculen")),
    q("2.1", W("De geur, kleur en het smeltpunt van een stof zijn eigenschappen op macroniveau.",
               True, "Je kunt ze direct waarnemen of meten")),
    q("1.3", W("Bij stollen gaat een vaste stof over in een vloeistof.",
               False, "Stollen is vloeistof naar vast; vast naar vloeistof heet smelten")),
    q("1.4", M("Waarom kun je met geconcentreerd zoutzuur wél kalkcementresten weghalen, maar met azijn niet goed?",
               "Zoutzuur heeft een veel lagere pH en is agressiever", ["Azijn heeft een lagere pH dan zoutzuur", "Zoutzuur is een sterke base met pH 14", "Azijn is neutraal en heeft pH 7"],
               "Geconcentreerd zoutzuur (pH ≈ 0) is veel zuurder dan azijn (pH ≈ 3)")),
], [
    # 4 herhaling (2 H2 + 2 H1)
    q("2.4", W("Twee atomen met hetzelfde atoomnummer maar een ander massagetal zijn isotopen.",
               True, "Ze hebben evenveel protonen, maar een verschillend aantal neutronen")),
    q("2.1", M("Waarom kun je door een gas zoals lucht heen kijken zonder de moleculen te zien?",
               "De gasmoleculen zitten ver uit elkaar en zijn extreem klein", ["Lucht bevat helemaal geen moleculen", "Luchtmoleculen bewegen niet", "Lucht is een zuivere stof met één kleur"],
               "Door de grote tussenruimte en kleine afmeting zie je de losse moleculen niet")),
    q("1.1", M("Hoeveel kubieke decimeter (dm³) past er in precies 1 m³?",
               "1000 dm³", ["100 dm³", "10 dm³", "1 000 000 dm³"],
               "1 m³ = 1000 dm³ = 1000 L")),
    q("1.4", O("Wat betekent het als een oplossing neutraal is (pH 7)?",
               "geen zuur/geen base/niet zuur", "De oplossing bevat geen zuur en geen base.",
               "Neutraal betekent niet half zuur en half base, maar geen van beide")),
])


# ==============================================================================
# TOETS 157 — Gemengd H1+H2 (J): Grote eindtoets H1 + H2
# ==============================================================================
toets(157, "Toets 157 — Gemengd H1+H2 (J): Grote eindtoets H1 + H2", "🎯", [
    # 10 zwak (6 H2 + 4 H1)
    q("2.3", M("Hoeveel atomen tel je in totaal bij 3 moleculen zwaveldioxide (3 SO₂)?",
               "9 atomen", ["6 atomen", "5 atomen", "12 atomen"],
               "SO₂ + SO₂ + SO₂: drie keer 3 atomen = 9 atomen")),
    q("2.3", M("Welke formule hoort bij de systematische naam zwavelhexafluoride?",
               "SF₆", ["S₆F", "SF₄", "SiF₆"],
               "Zwavel = S, hexa = 6, fluoride = F")),
    q("2.3", I("Reken de molecuulmassa van PCl₃ uit (P = 30,97 u; Cl = 35,45 u): ____ u",
               nl(mm("PCl3")), "30,97 + 3 × 35,45 = 30,97 + 106,35 = 137,32 u", 0.01)),
    q("2.4", M("Gallium komt in de natuur voor als 60% Ga-69 (69 u) en 40% Ga-71 (71 u). Wat is de gemiddelde atoommassa?",
               "69,8 u", ["70,0 u", "70,2 u", "69,0 u"],
               "0,60 × 69 + 0,40 × 71 = 41,4 + 28,4 = 69,8 u")),
    q("2.4", I("In een ²⁴₁₂Mg-atoom zitten 12 protonen. Het aantal neutronen is ____.",
               "12", "24 − 12 = 12 neutronen; het onderste getal is het atoomnummer")),
    q("2.2", M("Welke stof bestaat op microniveau uit losse atomen in plaats van moleculen?",
               "Neon (Ne)", ["Water (H₂O)", "Ammoniak (NH₃)", "Zuurstof (O₂)"],
               "Neon is een edelgas en bestaat uit losse atomen")),
    q("1.1", M("Een stuk kunststof weegt 72 g en de dichtheid bedraagt 1,8 g/cm³. Welk volume hoort daarbij?",
               "40 cm³", ["129,6 cm³", "0,025 cm³", "70,2 cm³"],
               "V = m : ρ = 72 : 1,8 = 40 cm³")),
    q("1.3", M("Water heeft een kookpunt van 100 °C. In welke fase is water bij 350 K?",
               "Vloeibaar, want 350 K is 77 °C", ["Gas, want 350 is groter dan 100", "Vast, want 350 K ligt onder 0 °C", "Gas, want 350 K is 127 °C"],
               "350 − 273 = 77 °C, tussen 0 °C en 100 °C dus vloeibaar")),
    q("1.4", M("Wat voor soort mengsel is sinaasappelsap mét vruchtvlees (vaste stukjes in vloeistof, troebel)?",
               "Een suspensie", ["Een emulsie", "Een oplossing", "Een nevel"],
               "Vaste deeltjes verdeeld in een vloeistof vormen een suspensie")),
    q("1.4", W("Een oplossing met pH 11 wordt door verdunnen met water steeds basischer (hogere pH).",
               False, "Verdunnen brengt de pH altijd dichter bij 7, dus omlaag")),
], [
    # 6 overig (4 H2 + 2 H1)
    q("2.4", W("In 1911 stelde Rutherford op basis van zijn goudfolie-experiment het kernmodel voor.",
               True, "Kleine positieve kern met daaromheen een grote elektronenwolk")),
    q("2.2", W("De stof O₃ (ozon) is een verbinding omdat er drie atomen in één molecuul zitten.",
               False, "O₃ heeft maar één atoomsoort (O) en is daarom geen verbinding")),
    q("2.1", M("Welke uitspraak beschrijft het gedrag van moleculen in een vaste stof het best?",
               "Ze zitten dicht bij elkaar en trillen op hun plek", ["Ze staan volledig stil op een vaste plaats", "Ze bewegen snel en botsen zelden", "Ze glijden vrij langs elkaar heen"],
               "In een vaste stof trillen de moleculen rond hun vaste plaats")),
    q("2.2", I("Hoeveel verschillende atoomsoorten zitten er in een molecuul ethanol (C₂H₆O)? ____",
               "3", "Koolstof (C), waterstof (H) en zuurstof (O): 3 atoomsoorten")),
    q("1.1", W("De dichtheid van water is 1,0 g/cm³, en dat is gelijk aan 1000 kg/m³.",
               True, "Van g/cm³ naar kg/m³ vermenigvuldig je met 1000")),
    q("1.3", W("Als een vloeistof kookt tussen 82 °C en 94 °C, gaat het om een zuivere stof.",
               False, "Een kooktraject betekent dat de vloeistof een mengsel is")),
], [
    # 4 herhaling (2 H2 + 2 H1)
    q("2.1", W("Een scheikundig model laat altijd bepaalde details van de werkelijkheid weg.",
               True, "Anders was het geen vereenvoudigd model meer")),
    q("2.3", M("Bij verbranding in een motor ontstaat het gas NO. Hoe luidt de systematische naam?",
               "Stikstofmono-oxide", ["Monostikstofmono-oxide", "Stikstofdioxide", "Distikstofoxide"],
               "Geen mono vooraan, wél mono bij de tweede atoomsoort")),
    q("1.3", M("Welke faseovergang hoort bij de notatie: koolstofdioxide (s) → koolstofdioxide (g)?",
               "Sublimeren", ["Rijpen", "Verdampen", "Smelten"],
               "Direct van vast (s) naar gas (g) heet sublimeren")),
    q("1.4", O("Leg in één zin uit waarom groene limonade wel een oplossing is, maar melk niet.",
               "helder/troebel/doorzichtig", "Limonade is helder en melk is troebel (een emulsie).",
               "Een oplossing is altijd helder; melk is troebel omdat vetdruppeltjes het licht tegenhouden")),
])


def main():
    assert list(sorted(T.keys())) == list(range(148, 158))
    for nr, (titel, icoon, vragen) in T.items():
        types = [v["type"] for v in vragen]
        assert len(vragen) == 20, (nr, len(vragen))
        assert (types.count("mc"), types.count("waaronwaar"), types.count("invul"), types.count("open")) == (10, 6, 3, 1), (nr, types)
        assert sum(v["type"] == "waaronwaar" and v["antwoord"] is False for v in vragen) == 3, nr
        h2_cnt = sum(1 for v in vragen if v["_p"].startswith("2"))
        h1_cnt = sum(1 for v in vragen if v["_p"].startswith("1"))
        assert (h2_cnt, h1_cnt) == (12, 8), (nr, h2_cnt, h1_cnt)

        # Plaats MC-opties met evenwichtige antwoordposities (zonder volgorde van vragen te veranderen: zwak blijft vooraan!)
        for seed in range(500):
            rng = random.Random(f"sch_h1h2_gem_20261204_{nr}_{seed}")
            uit = []
            for v in vragen:
                d = dict(v)
                if d["type"] == "mc":
                    opties = [d.pop("_goed")] + list(d.pop("_fout"))
                    goed = opties[0]
                    rng.shuffle(opties)
                    d["opties"] = opties
                    d["antwoord"] = opties.index(goed)
                uit.append(d)
            # Check spreiding van mc-antwoorden en lengte-bias
            mcs = [v for v in uit if v["type"] == "mc"]
            pos = [v["antwoord"] for v in mcs]
            if max(pos.count(i) for i in range(4)) > 4 or min(pos.count(i) for i in range(4)) < 1:
                continue
            n_lang, tot = B.langste_aandeel(uit)
            n_kort, _ = kortste_aandeel(uit)
            if n_lang / tot <= 0.4 and n_kort / tot <= 0.4:
                break
        else:
            raise SystemExit(f"Geen geldige MC-plaatsing voor {nr}: lang={n_lang}/{tot}, kort={n_kort}/{tot}")

        verdeling = {}
        for v in uit:
            p = v.pop("_p")
            verdeling[p] = verdeling.get(p, 0) + 1
        final_vragen = [{"id": f"sch-h2-{nr}_v{i}", **v} for i, v in enumerate(uit, 1)]
        ex = {
            "id": f"ex-h3-sch-h2-{nr}",
            "titel": titel,
            "vak": "Scheikunde · HAVO 3 (H2)",
            "hoofdstuk": 2,
            "paragraaf": "mix",
            "icoon": icoon,
            "duurMin": 25,
            "vragen": final_vragen,
        }
        pad = os.path.join(ROOT, f"examen_h2_{nr}.js")
        with open(pad, "x", encoding="utf-8") as f:
            f.write("/* Examen conform DURU ENGINE_SPEC (HAVO 3 Scheikunde H1+H2 gemengd) — gegenereerd door tools/gen_scheikunde_h1h2_gemengd_148_157.py */\n")
            f.write("DURU.registerExamen(" + json.dumps(ex, ensure_ascii=False, indent=2) + ");\n")
        print(f"examen_h2_{nr}.js: langste={n_lang}/{tot}, kortste={n_kort}/{tot}, §={dict(sorted(verdeling.items()))}")


if __name__ == "__main__":
    main()
