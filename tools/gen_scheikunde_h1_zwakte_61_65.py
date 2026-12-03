#!/usr/bin/env python3
"""Scheikunde H1: 5 zwakte-toetsen ex-h3-sch-h1-61…65 (2026-12-02), uit Duru's actuele fouten.
61 §1.1 dichtheid (V = m/ρ, g/cm³→kg/m³, L↔m³), 62 §1.3 fasen/temperatuur (K↔°C, meetreeks, punt/traject),
63 §1.4 mengsels (emulsie/suspensie/nevel/rook, emulgator, mist), 64 §1.4 oplossing/zuur-base + §1.1, 65 gemengd H1 (mix).
Per toets 10 zwak (vooraan, kleine stappen) / 6 overig / 4 herhaling; 10 mc, 6 w-o (3 onwaar), 3 invul, 1 open.
Formules/eenheden in Unicode; invul = getal of begrip, nooit een formule. Schrijft met mode 'x': nooit overschrijven.
"""
import importlib.util, json, os, random

_s = importlib.util.spec_from_file_location("basis", os.path.join(os.path.dirname(os.path.abspath(__file__)), "gen_scheikunde_basis.py"))
B = importlib.util.module_from_spec(_s); _s.loader.exec_module(B)
M, W, I, O = B.M, B.W, B.I, B.O
T = {}


def toets(nr, par, titel, icoon, zwak, overig, herhaling):
    assert (len(zwak), len(overig), len(herhaling)) == (10, 6, 4), (nr, len(zwak), len(overig), len(herhaling))
    T[nr] = (par, titel, icoon, zwak + overig + herhaling)


toets(61, "1.1", "§1.1 Dichtheid: delen, omrekenen, stap voor stap", "⚖️", [
M("Stap 1: je kent de massa en de dichtheid en zoekt het volume. Welke formule gebruik je?", "V = m / ρ", ["V = m × ρ", "V = ρ / m", "V = m + ρ"], "Volume = massa gedeeld door dichtheid. Wie vermenigvuldigt, krijgt een veel te groot volume"),
M("Stap 2: een blokje heeft een massa van 60 g en een dichtheid van 3,0 g/cm³. Welke berekening geeft het volume?", "60 : 3,0", ["60 × 3,0", "3,0 : 60", "60 + 3,0"], "Massa gedeeld door dichtheid"),
I("Stap 3: reken uit. Het volume van het blokje is ____ cm³.", "20", "60 : 3,0 = 20 cm³. Wie 180 invult, heeft 60 × 3,0 gedaan: dat is vermenigvuldigen in plaats van delen"),
M("Sam rekent: 90 g bij een dichtheid van 1,5 g/cm³ geeft V = 90 × 1,5 = 135 cm³. Wat klopt er niet?", "Delen: 90 : 1,5 = 60 cm³", ["Optellen: 90 + 1,5 = 91,5 cm³", "Het klopt, want V = m × ρ", "De dichtheid door de massa delen"], "Volume = m : ρ. Vermenigvuldigen geeft een getal dat nergens op slaat"),
M("Benzine heeft een dichtheid van 0,85 g/cm³. Hoeveel is dat in kg/m³?", "850 kg/m³", ["8,5 kg/m³", "85 kg/m³", "0,00085 kg/m³"], "Van g/cm³ naar kg/m³ vermenigvuldig je met 1000, niet met 10: 0,85 × 1000 = 850"),
I("Alcohol heeft een dichtheid van 0,79 g/cm³. In kg/m³ is dat ____.", "790", "0,79 × 1000 = 790 kg/m³. Water: 1,0 g/cm³ = 1000 kg/m³"),
W("In een volume van 1 m³ passen 1000 flessen van 1 L.", True, "1 m³ = 1000 dm³ = 1000 L"),
M("Een tank bevat 4000 L kerosine met een dichtheid van 800 kg/m³. Wat doe je eerst?", "4000 L omrekenen naar 4,0 m³", ["4000 × 800 uitrekenen", "800 delen door 1000", "4000 delen door 800"], "De dichtheid staat per m³, dus eerst liter naar m³: 4000 L = 4,0 m³"),
I("Vervolg: 4,0 m³ kerosine met een dichtheid van 800 kg/m³ heeft een massa van ____ kg.", "3200", "m = ρ × V = 800 × 4,0 = 3200 kg"),
O("Een blok lood van 1 kg en een blok lood van 5 kg hebben dezelfde dichtheid. Waarom?", "volume", "Bij meer massa hoort evenredig meer volume.", "Dichtheid = massa per volume, dus de verhouding blijft gelijk"),
], [
M("Een blokje van 54 g heeft een volume van 20 cm³. Van welk metaal is het gemaakt?", "Aluminium (2,7 g/cm³)", ["IJzer (7,9 g/cm³)", "Koper (8,9 g/cm³)", "Lood (11,3 g/cm³)"], "ρ = 54 : 20 = 2,7 g/cm³"),
W("Een zak van 1 kg veren heeft minder massa dan een blok van 1 kg lood.", False, "Allebei wegen 1 kg. Veren nemen alleen veel meer ruimte in: een kleinere dichtheid"),
W("Twee voorwerpen met dezelfde dichtheid hebben altijd dezelfde massa.", False, "De dichtheid zegt niets over de hoeveelheid. Een groot en een klein stuk van dezelfde stof hebben dezelfde dichtheid, maar niet dezelfde massa"),
M("Een voorwerp heeft een dichtheid van 1,3 g/cm³. Wat doet het in water (1,0 g/cm³)?", "Zinken", ["Drijven", "Blijven zweven", "Oplossen"], "Dichtheid groter dan die van de vloeistof: zinken"),
W("Dichtheid is een stofeigenschap.", True, "Dichtheid hangt niet van de hoeveelheid af"),
M("Hoeveel cm³ is 2,0 L?", "2000 cm³", ["20 cm³", "200 cm³", "2,0 cm³"], "1 L = 1000 cm³"),
], [
W("Een emulgator maakt van olie en azijn een heldere oplossing.", False, "Een emulgator houdt een emulsie gemengd, maar het blijft een troebele emulsie"),
W("De pH van gedestilleerd water is 7.", True, "Zuiver water bevat geen zuur of base: neutraal"),
M("Reken 20 °C om naar kelvin.", "293 K", ["253 K", "20 K", "−253 K"], "20 + 273 = 293 K"),
M("IJs in de vriezer wordt kleiner zonder te smelten: het gaat direct van vast naar gas. Hoe heet dat?", "Sublimeren", ["Rijpen", "Verdampen", "Condenseren"], "Rijpen is gas naar vast"),
])

toets(62, "1.3", "§1.3 Kelvin, Celsius en zuiver of mengsel", "🌡️", [
M("Stap 1: je hebt een temperatuur in kelvin en wilt graden Celsius. Wat doe je?", "273 aftrekken", ["273 erbij optellen", "Delen door 273", "100 aftrekken"], "T(°C) = T(K) − 273"),
M("Water heeft een temperatuur van 400 K. In welke fase is het? (Water kookt bij 100 °C.)", "Gas", ["Vloeistof", "Vast", "Half vast, half vloeibaar"], "400 K = 127 °C. Dat is boven het kookpunt, dus waterdamp. Vergelijk nooit 400 K met 100 °C zonder om te rekenen"),
I("Stap 2: 400 K is ____ °C.", "127", "400 − 273 = 127"),
M("Kamfer smelt bij 453 K. In welke fase is kamfer bij 450 K?", "Vast", ["Vloeibaar", "Gas", "Smeltend en kokend tegelijk"], "Beide in kelvin: 450 is lager dan 453, dus onder het smeltpunt"),
I("Reken het smeltpunt van kamfer om: 453 K = ____ °C.", "180", "453 − 273 = 180 °C"),
M("Vier temperaturen: welke is de hoogste?", "40 °C", ["300 K", "30 °C", "310 K"], "Reken alles om naar °C: 300 K = 27 °C, 310 K = 37 °C. Dan is 40 °C het hoogst"),
M("Je verwarmt ijs en meet elke minuut de temperatuur: −6, −2, 0, 0, 0, 4, 9 °C. Wat is het smeltpunt?", "0 °C", ["−6 °C", "4 °C", "9 °C"], "Tijdens het smelten blijft de temperatuur constant: dat is het smeltpunt"),
W("Een vaste stof die smelt tussen 52 en 56 °C is een zuivere stof.", False, "Een smelttraject betekent een mengsel. Een zuivere stof heeft één smeltpunt"),
M("Tijdens het koken blijft de temperatuur van een vloeistof constant op 118 °C. Wat volgt hieruit?", "Het is een zuivere stof", ["Het is een mengsel", "Het is een emulsie", "Er is niets over te zeggen"], "Constante kooktemperatuur = kookpunt = zuivere stof"),
O("Wat is het kookpunt van een stof?", "temperatuur", "De temperatuur waarbij de vloeistof kookt en gas wordt.", "Per zuivere stof een vaste temperatuur"),
], [
I("Vloeibare lucht heeft een temperatuur van −173 °C. Dat is ____ K.", "100", "−173 + 273 = 100 K"),
M("Welke notatie hoort bij rijpen van jood?", "jood (g) → jood (s)", ["jood (s) → jood (g)", "jood (l) → jood (s)", "jood (g) → jood (l)"], "Rijpen = gas naar vast. De pijl gaat van (g) naar (s)"),
M("Droogijs wordt gas zonder eerst vloeibaar te worden. Hoe heet dat?", "Sublimeren", ["Rijpen", "Smelten", "Condenseren"], "Vast naar gas = sublimeren"),
W("Het absolute nulpunt is 0 K en dat is −273 °C.", True, "Kouder kan het niet worden"),
W("Stollen is de overgang van vloeistof naar vaste stof.", True, "Water dat bevriest stolt"),
W("Sublimeren en rijpen zijn dezelfde faseovergang.", False, "Sublimeren is vast naar gas, rijpen is gas naar vast"),
], [
M("Mist boven een weiland is een voorbeeld van …", "Nevel", ["Rook", "Schuim", "Suspensie"], "Druppeltjes vloeistof in een gas"),
M("Een blokje van 100 g heeft een volume van 40 cm³. Wat is de dichtheid?", "2,5 g/cm³", ["0,4 g/cm³", "4000 g/cm³", "60 g/cm³"], "100 : 40 = 2,5"),
W("Een oplossing met een pH lager dan 7 is zuur.", True, "pH onder 7 = zuur"),
W("Olie en azijn vormen samen een suspensie.", False, "Twee vloeistoffen: een emulsie"),
])

toets(63, "1.4", "§1.4 Mengsels: emulsie, suspensie, nevel, rook", "🥣", [
M("Olie en azijn schud je door elkaar: het wordt troebel. Welk soort mengsel is dat?", "Emulsie", ["Suspensie", "Nevel", "Oplossing"], "Twee vloeistoffen die niet goed mengen = emulsie. Een suspensie is een vaste stof in een vloeistof"),
M("Scrubcrème bevat vaste korreltjes in een vloeistof. Welk soort mengsel is dat?", "Suspensie", ["Emulsie", "Rook", "Schuim"], "Vaste stof in vloeistof = suspensie"),
M("Uit een spuitbus komen kleine druppeltjes vloeistof in de lucht. Welk soort mengsel is dat?", "Nevel", ["Rook", "Suspensie", "Schuim"], "Vloeistof in gas = nevel. Rook is een vaste stof in een gas"),
M("Fijne vaste deeltjes zweven in de lucht boven een kampvuur. Welk soort mengsel is dat?", "Rook", ["Nevel", "Emulsie", "Schuim"], "Vaste stof in gas = rook"),
W("Een emulgator maakt van een emulsie een heldere oplossing.", False, "Een emulgator houdt de vloeistoffen gemengd, maar het mengsel blijft troebel: het blijft een emulsie"),
W("Als de zon schijnt, verdampen de druppeltjes van de mist en wordt het weer helder.", True, "Nevel bestaat uit waterdruppeltjes in lucht. Door de warmte verdampen ze"),
M("Olie (ρ = 0,9 g/cm³) en azijn (ρ = 1,0 g/cm³) ontmengen. Welke vloeistof zit bovenin?", "De olie", ["De azijn", "Allebei door elkaar", "Geen van beide"], "De vloeistof met de kleinere dichtheid drijft bovenop"),
I("Een emulsie ontmengt na een tijd. Bovenin zit de vloeistof met de ____ dichtheid.", "laagste|lagere|kleinste|kleinere", "Kleinere dichtheid drijft op de vloeistof met een grotere dichtheid"),
M("In mayonaise zorgt eigeel dat olie en water gemengd blijven. Welke rol heeft het eigeel?", "Emulgator", ["Oplosmiddel", "Indicator", "Suspensie"], "Een hulpstof die een emulsie gemengd houdt, heet een emulgator"),
O("Uit welke twee soorten stof bestaat een emulsie?", "vloeistof", "Uit twee vloeistoffen die niet goed mengen.", "Bijvoorbeeld olie en water"),
], [
I("Een neutrale oplossing heeft een pH van ____.", "7", "pH 7 is neutraal"),
M("Wat bevat een neutrale oplossing?", "Geen zuur en geen base", ["Een beetje zuur en een beetje base", "Alleen zuur", "Alleen base"], "Neutraal betekent dat er geen zuur en geen base in zit"),
W("Een suspensie kan kleurloos zijn.", False, "Een suspensie is altijd gekleurd of wit, nooit kleurloos"),
W("Bij schuim zitten gasbelletjes in een vloeistof of vaste stof, zoals bij een schuimkraag.", True, "Gas fijn verdeeld in vloeistof of vaste stof"),
M("Thee is helder en bruin. Welk soort mengsel is dat?", "Oplossing", ["Suspensie", "Emulsie", "Nevel"], "Helder = oplossing, ook als de vloeistof gekleurd is"),
M("Geconcentreerd zoutzuur heeft pH 0 en azijn pH 3. Welke is zuurder?", "Geconcentreerd zoutzuur", ["Azijn", "Even zuur", "Geen van beide"], "Hoe lager de pH, hoe zuurder"),
], [
I("Reken −73 °C om naar kelvin: ____ K.", "200", "−73 + 273 = 200"),
M("Een voorwerp heeft een dichtheid van 0,6 g/cm³. Wat doet het in water?", "Drijven", ["Zinken", "Oplossen", "Zweven"], "Kleinere dichtheid dan water drijft"),
W("Droogijs sublimeert: het gaat direct van vast naar gas.", True, "Vast naar gas heet sublimeren"),
W("Een zuivere stof wordt tijdens het koken steeds warmer.", False, "De temperatuur blijft op het kookpunt constant"),
])

toets(64, "1.4", "§1.4 Oplossing, pH en dichtheid", "🧪", [
M("Siroop opgelost in water is helder en rood. Welk soort mengsel is dat?", "Een oplossing", ["Een suspensie", "Een emulsie", "Een nevel"], "Helder = oplossing, ook als hij gekleurd is"),
W("Een gekleurde vloeistof kan nooit een oplossing zijn.", False, "Een oplossing is helder en mag best gekleurd zijn"),
M("Een oplossing heeft een pH van 7. Wat is ze?", "Neutraal", ["Zuur", "Basisch", "Een suspensie"], "pH 7 = neutraal"),
W("Een neutrale oplossing is een mengsel van half zuur en half base.", False, "Neutraal betekent geen zuur en geen base"),
M("Azijn heeft pH 3 en geconcentreerd zoutzuur pH 0. Wat klopt?", "Zoutzuur is zuurder dan azijn", ["Azijn is zuurder dan zoutzuur", "Ze zijn even zuur", "Zoutzuur is basisch"], "Hoe lager de pH, hoe zuurder"),
M("pH-papier wordt rood-oranje in een oplossing. Wat zegt dat?", "De oplossing is zuur", ["De oplossing is basisch", "De oplossing is neutraal", "De oplossing is troebel"], "Rood-oranje = zuur, groen-blauw = basisch"),
W("Een oplossing met pH 2 is zuurder dan een oplossing met pH 5.", True, "pH onder 7 is zuur"),
M("Ammonia heeft een pH van 11. Wat is ammonia?", "Basisch", ["Zuur", "Neutraal", "Een suspensie"], "pH boven 7 = basisch"),
I("Zuiver water heeft een pH van ____.", "7", "Zuiver water is neutraal"),
O("Waarom is thee een oplossing, ook al is hij bruin?", "helder", "Thee is helder (doorzichtig), ook al is hij gekleurd.", "Gekleurd en helder kan samen"),
], [
M("Een stuk hout heeft een massa van 120 g en een volume van 150 cm³. Wat is de dichtheid?", "0,8 g/cm³", ["1,25 g/cm³", "270 g/cm³", "30 g/cm³"], "120 : 150 = 0,8"),
I("Een blokje heeft een dichtheid van 2,7 g/cm³ en een volume van 20 cm³. De massa is ____ g.", "54", "m = ρ × V = 2,7 × 20 = 54 g"),
I("Water heeft een dichtheid van 1,0 g/cm³. In kg/m³ is dat ____.", "1000", "1,0 × 1000 = 1000 kg/m³"),
W("De dichtheid van een stof hangt af van de hoeveelheid.", False, "Dichtheid is een stofeigenschap, onafhankelijk van de hoeveelheid"),
M("Een blokje met een dichtheid van 0,7 g/cm³ ligt in water (1,0 g/cm³). Wat gebeurt er?", "Het drijft", ["Het zinkt", "Het lost op", "Het blijft zweven"], "Kleinere dichtheid dan het water: drijven"),
W("Dichtheid, smeltpunt en kookpunt zijn stofeigenschappen.", True, "Ze hangen niet af van de hoeveelheid"),
], [
M("Welk soort mengsel is mist?", "Nevel", ["Rook", "Schuim", "Suspensie"], "Vloeistof in gas"),
M("Reken 300 K om naar °C.", "27 °C", ["573 °C", "30 °C", "−27 °C"], "300 − 273 = 27"),
M("Hoe heet de overgang van gas direct naar vaste stof?", "Rijpen", ["Sublimeren", "Stollen", "Condenseren"], "Zonder vloeistof ertussen"),
W("Een emulgator houdt een emulsie gemengd.", True, "Dat is zijn taak"),
])

toets(65, "mix", "Eindtoets H1: alles door elkaar", "🏁", [
M("Een blokje heeft een massa van 45 g en een dichtheid van 0,9 g/cm³. Wat is het volume?", "50 cm³", ["40,5 cm³", "0,02 cm³", "44,1 cm³"], "V = m : ρ = 45 : 0,9 = 50. Wie vermenigvuldigt krijgt 40,5"),
I("Een vloeistof heeft een dichtheid van 1,2 g/cm³. In kg/m³ is dat ____.", "1200", "1,2 × 1000 = 1200 kg/m³"),
M("Hoeveel liter is 3,5 m³?", "3500 L", ["35 L", "350 L", "3,5 L"], "1 m³ = 1000 L"),
M("Een stof smelt bij 250 K en kookt bij 350 K. In welke fase is ze bij 20 °C?", "Vloeibaar", ["Vast", "Gas", "Smeltend"], "20 °C = 293 K, tussen 250 K en 350 K"),
W("Een vaste stof die smelt tussen 52 en 56 °C is een mengsel.", True, "Een smelttraject hoort bij een mengsel"),
M("Een spuitbus verstuift verf: druppeltjes in de lucht. Welk soort mengsel?", "Nevel", ["Rook", "Emulsie", "Suspensie"], "Vloeistof in gas"),
W("Met een emulgator erbij is een emulsie geen troebel mengsel meer.", False, "De emulsie blijft troebel, alleen ontmengt ze niet"),
M("Welke oplossing is het zuurst?", "pH 1", ["pH 4", "pH 7", "pH 12"], "Hoe lager de pH, hoe zuurder"),
W("Twee voorwerpen met verschillende massa kunnen dezelfde dichtheid hebben.", True, "Als ook hun volume in verhouding verschilt"),
O("Waarom verdwijnt mist als de zon schijnt?", "verdamp", "De waterdruppeltjes verdampen.", "Nevel bestaat uit vloeistofdruppeltjes in lucht"),
], [
I("Reken 27 °C om naar kelvin: ____ K.", "300", "27 + 273 = 300"),
I("Kerosine heeft een dichtheid van 800 kg/m³. Een volume van 2,0 m³ heeft een massa van ____ kg.", "1600", "800 × 2,0 = 1600 kg"),
W("Een pak veren van 2 kg weegt minder dan een blokje lood van 2 kg.", False, "Allebei 2 kg. Veren hebben een kleinere dichtheid"),
M("Een blokje van 79 g heeft een volume van 10 cm³. Van welk metaal is het?", "IJzer (7,9 g/cm³)", ["Aluminium (2,7 g/cm³)", "Koper (8,9 g/cm³)", "Lood (11,3 g/cm³)"], "79 : 10 = 7,9 g/cm³"),
M("Welke notatie hoort bij water dat verdampt?", "water (l) → water (g)", ["water (g) → water (l)", "water (s) → water (l)", "water (l) → water (s)"], "Verdampen = vloeistof naar gas"),
W("Tijdens het koken van een zuivere stof blijft de temperatuur constant.", True, "Dat is het kookpunt"),
], [
M("Wat zit er in een neutrale oplossing aan zuur en base?", "Geen van beide", ["Een beetje van allebei", "Alleen zuur", "Alleen base"], "Neutraal = pH 7: geen zuur en geen base"),
M("Welke eigenschap is GEEN stofeigenschap?", "Massa", ["Dichtheid", "Kookpunt", "Smeltpunt"], "Massa hangt van de hoeveelheid af"),
W("Elke oplossing is kleurloos.", False, "Een oplossing is helder, maar kan gekleurd zijn"),
M("Hoe heet de overgang van vloeistof naar gas?", "Verdampen", ["Condenseren", "Stollen", "Sublimeren"], "Condenseren is andersom"),
])


def main():
    paden = {nr: os.path.join(B.ROOT, f"examen_h1_{nr}.js") for nr in T}
    assert not any(os.path.exists(p) for p in paden.values()), "toets bestaat al — nooit overschrijven"
    for nr, (par, titel, icoon, vr) in T.items():
        soort = [v["type"] for v in vr]
        assert [soort.count(s) for s in ("mc", "waaronwaar", "invul", "open")] == [10, 6, 3, 1], (nr, [soort.count(s) for s in ("mc", "waaronwaar", "invul", "open")])
        assert sum(v.get("antwoord") is False for v in vr if v["type"] == "waaronwaar") == 3, (nr, "3 onwaar")
        vr = B.plaats([dict(v) for v in vr], random.Random(f"sch_h1_zwakte_20261202_{nr}"))
        ex = {"id": f"ex-h3-sch-h1-{nr}", "titel": f"Toets {nr} — {titel}", "vak": "Scheikunde · HAVO 3 (H1)", "hoofdstuk": 1,
              "paragraaf": par, "icoon": icoon, "duurMin": 25,
              "vragen": [{"id": f"sch-h1-{nr}_v{i}", **v} for i, v in enumerate(vr, 1)]}
        if "--dry" in os.sys.argv:
            print(nr, "ok, langste %d/%d" % B.langste_aandeel(vr)); continue
        with open(paden[nr], "x", encoding="utf-8") as f:
            f.write("/* Examen conform DURU ENGINE_SPEC (HAVO 3 Scheikunde H1) — gegenereerd door tools/gen_scheikunde_h1_zwakte_61_65.py */\n")
            f.write("DURU.registerExamen(" + json.dumps(ex, ensure_ascii=False, indent=2) + ");\n")
        print(nr, "langste %d/%d" % B.langste_aandeel(vr))


if __name__ == "__main__":
    main()
