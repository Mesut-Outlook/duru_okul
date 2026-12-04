#!/usr/bin/env python3
"""Scheikunde H1: 15 paragraaftoetsen ex-h3-sch-h1-66…80 (2026-12-03), per § 5 invalshoeken.
§1.1 dichtheid 66–70 (rekenen / begrippen / context / tabel / eindniveau),
§1.3 fasen+temperatuur 71–75 (K↔°C rekenen / faseovergangen / context / temperatuurverloop+tabel / eindniveau),
§1.4 mengsels+pH 76–80 (herkennen / pH / context / tabel+pH-schaal / eindniveau).
~1/3 Duru's zwakke punten (V = m/ρ, ×1000, L↔cm³↔m³, K↔°C, smelttraject, rijpen↔sublimeren, emulsie/suspensie/nevel/rook,
emulgator, oplossing helder, pH laag = zuur). 20 vragen: 10 mc / 6 w-o (3 onwaar) / 3 invul / 1 open. Mode 'x': nooit overschrijven.
"""
import importlib.util, json, os, random

_s = importlib.util.spec_from_file_location("basis", os.path.join(os.path.dirname(os.path.abspath(__file__)), "gen_scheikunde_basis.py"))
B = importlib.util.module_from_spec(_s); _s.loader.exec_module(B)
M, W, I, O = B.M, B.W, B.I, B.O
T = {}
TAB = "Tabel (g/cm³): aluminium 2,7 · ijzer 7,9 · koper 8,9 · lood 11,3."
TM = "Mengsels: P vaste stof in vloeistof, troebel · Q vloeistof in vloeistof, troebel · R vaste stof in gas · S vloeistof in gas · T gas in vloeistof · U stof in vloeistof, helder."
TP = "pH-waarden: citroensap 2 · azijn 3 · water 7 · zeep 9 · ammonia 11."


def toets(nr, par, titel, icoon, vragen):
    for v in vragen:
        for pre in (TAB, TM, TP):
            if v["vraag"].startswith(pre):
                v["vraag"] = v["vraag"][len(pre):].strip() + " (" + pre.rstrip(".") + ".)"
    T[nr] = (par, titel, icoon, vragen)


# ============================ §1.1 dichtheid ============================
toets(66, "1.1", "§1.1 Dichtheid rekenen in kleine stappen", "🧮", [
    M("Piepschuim is erg licht: 0,030 g/cm³. Hoeveel cm³ is 15 g piepschuim?", "500 cm³", ["0,45 cm³", "0,002 cm³", "15,03 cm³"], "V = m : ρ = 15 : 0,030 = 500. Wie vermenigvuldigt, krijgt 0,45"),
    M("Van een vloeistof is 200 cm³ afgemeten en gewogen: 250 g. Wat is de dichtheid?", "1,25 g/cm³", ["0,8 g/cm³", "50 g/cm³", "12 500 g/cm³"], "250 : 200 = 1,25. Wie 200 : 250 doet, krijgt 0,8"),
    M("Mila heeft de massa 36 g en de dichtheid 4,5 g/cm³ en rekent V = 36 × 4,5 = 162 cm³. Wat deed ze fout?", "Ze moest delen: 36 : 4,5 = 8 cm³", ["Ze moest optellen: 36 + 4,5 = 40,5 cm³", "Ze moest 4,5 : 36 doen", "Niets, het klopt"], "Volume = massa gedeeld door dichtheid"),
    M("Hoeveel kg/m³ is 0,9 g/cm³?", "900 kg/m³", ["9 kg/m³", "90 kg/m³", "0,0009 kg/m³"], "g/cm³ naar kg/m³: × 1000"),
    M("Een stof heeft een dichtheid van 2500 kg/m³. Hoeveel g/cm³ is dat?", "2,5 g/cm³", ["2 500 000 g/cm³", "25 g/cm³", "0,25 g/cm³"], "Andersom: kg/m³ naar g/cm³ deel je door 1000"),
    M("Hoeveel liter is 3,0 m³?", "3000 L", ["30 000 L", "300 L", "3,0 L"], "1 m³ = 1000 L"),
    M("Hoeveel liter is 450 cm³?", "0,45 L", ["4,5 L", "4500 L", "450 L"], "1 L = 1000 cm³, dus delen door 1000"),
    M("Blokje A: 40 g en 20 cm³. Blokje B: 100 g en 50 cm³. Wat klopt?", "Beide 2,0 g/cm³: dezelfde stof kan", ["B heeft een grotere dichtheid, want B is zwaarder", "A heeft een grotere dichtheid, want A is kleiner", "Het kan nooit dezelfde stof zijn, want de massa verschilt"], "40 : 20 = 2,0 en 100 : 50 = 2,0"),
    M("Een plank heeft een massa van 6,0 kg en een dichtheid van 600 kg/m³. Wat is het volume?", "0,010 m³", ["0,10 m³", "100 m³", "3600 m³"], "V = 6,0 : 600 = 0,010 m³"),
    M("Een ijsblokje (920 kg/m³) ligt in een glas water (1,0 g/cm³). Waar ligt het blokje?", "Bovenin: 920 is kleiner dan 1000 kg/m³", ["Onderin: 920 is groter dan 1,0 g/cm³", "Ergens in het midden", "Het lost direct op"], "Reken eerst om: 1,0 g/cm³ = 1000 kg/m³"),
    W("Een volume van 1 cm³ is hetzelfde als 1 mL.", True, "1 L = 1000 mL = 1000 cm³"),
    W("Van kg/m³ naar g/cm³ rekenen doe je door met 1000 te vermenigvuldigen.", False, "Andersom: je deelt door 1000"),
    W("Een groter stuk van dezelfde stof heeft een grotere massa, maar dezelfde dichtheid.", True, "De dichtheid hangt niet van de hoeveelheid af"),
    W("Als je het volume van een blok verdubbelt, wordt de dichtheid van de stof twee keer zo groot.", False, "De stof blijft hetzelfde, dus ook de dichtheid"),
    W("De massa bereken je met m = ρ × V.", True, "Massa = dichtheid maal volume"),
    W("Een volume van 1 m³ is gelijk aan 100 L.", False, "1 m³ = 1000 L"),
    I("Van een stof is de dichtheid 7,0 g/cm³. Een stuk van 12 cm³ heeft een massa van ____ g.", "84", "m = ρ × V = 7,0 × 12 = 84"),
    I("Een stuk metaal van 63 g heeft een dichtheid van 1,4 g/cm³. Het volume is ____ cm³.", "45", "63 : 1,4 = 45"),
    I("Een tank van 5,0 m³ bevat benzine met een dichtheid van 750 kg/m³. De massa is ____ kg.", "3750", "m = ρ × V = 750 × 5,0 = 3750"),
    O("Welke rekenbewerking gebruik je om met de massa en de dichtheid het volume te vinden?", "del/deel/gedeeld", "Je deelt de massa door de dichtheid.", "V = m : ρ"),
])

toets(67, "1.1", "§1.1 Begrippen: stofeigenschap, mengsel, eenheid", "📚", [
    M("Welke eigenschap is een stofeigenschap?", "Dichtheid", ["Massa", "Volume", "De temperatuur van het stuk"], "Massa en volume hangen af van de hoeveelheid"),
    M("Welke van de vier genoemde stoffen bestaat uit meerdere stoffen?", "Zeewater", ["Gedestilleerd water", "Tafelsuiker", "Zuurstofgas"], "Zeewater is water met opgeloste zouten"),
    M("Wat is 'liter'?", "Een eenheid van volume", ["Een grootheid", "Een stofeigenschap", "Een soort mengsel"], "Volume is de grootheid, liter de eenheid"),
    M("Welk symbool wordt voor de dichtheid gebruikt?", "ρ", ["m", "V", "T"], "ρ (rho) of de letter d"),
    M("Je hebt een blok ijzer van 1 kg en een blok ijzer van 4 kg. Wat is bij beide gelijk?", "De dichtheid", ["De massa", "Het volume", "Het aantal deeltjes"], "Beide zijn ijzer, dus dezelfde dichtheid"),
    M("Een voorwerp heeft een grotere dichtheid dan de vloeistof waarin het ligt. Wat gebeurt er?", "Het zinkt", ["Het drijft", "Het lost op", "Het verdampt"], "Grotere dichtheid: zinken"),
    M("1,0 g/cm³ is hetzelfde als …", "1,0 kg/dm³", ["1,0 kg/m³", "0,001 kg/dm³", "10 kg/dm³"], "g/cm³ en kg/dm³ hebben hetzelfde getal"),
    M("Hoeveel mL is 1 cm³?", "1 mL", ["0,001 mL", "10 mL", "100 mL"], "1 cm³ = 1 mL"),
    M("Welke van deze eenheden hoort bij een inhoud?", "mL", ["kg", "g/cm³", "s"], "mL is een volume-eenheid"),
    M("Een leerling zegt: 'een groter blok heeft een grotere dichtheid'. Wat klopt?", "De dichtheid hangt alleen van de stof af", ["Dat klopt altijd", "Een groter blok heeft altijd een kleinere dichtheid", "De dichtheid hangt van de vorm af"], "Dichtheid is een stofeigenschap"),
    W("Lucht is een mengsel van gassen.", True, "Vooral stikstof en zuurstof"),
    W("Het volume van een voorwerp is een stofeigenschap.", False, "Volume hangt af van de hoeveelheid"),
    W("Een groot en een klein blokje van dezelfde stof hebben dezelfde dichtheid.", True, "Het volume verschilt in dezelfde verhouding als de massa"),
    W("Gedestilleerd water is een mengsel.", False, "Het is een zuivere stof"),
    W("De kleur van een stof is een stofeigenschap.", True, "Kleur hangt niet van de hoeveelheid af"),
    W("IJs met een dichtheid van 920 kg/m³ zinkt in water van 1000 kg/m³.", False, "920 is kleiner dan 1000, dus ijs drijft"),
    I("De eenheid kg heet voluit ____.", "kilogram|kilo", "1 kg = 1000 g"),
    I("Goud heeft een dichtheid van 19,3 g/cm³. In kg/m³ is dat ____.", "19300", "19,3 × 1000 = 19300 kg/m³"),
    I("Een stof die uit één soort moleculen bestaat, noem je een ____ stof.", "zuivere|zuiver", "Zuivere stof"),
    O("Waarom is massa geen stofeigenschap?", "hoeveelheid", "Massa hangt af van de hoeveelheid stof.", "Een groot en een klein stuk van dezelfde stof hebben een andere massa"),
])

toets(68, "1.1", "§1.1 Dichtheid in het dagelijks leven", "🏊", [
    M("Een aquarium bevat 80 L water. Hoeveel m³ is dat?", "0,080 m³", ["80 m³", "8,0 m³", "0,80 m³"], "1 m³ = 1000 L, dus 80 : 1000"),
    M("Een gouden ring heeft een massa van 38,6 g en een volume van 2,0 cm³. Wat is de dichtheid?", "19,3 g/cm³", ["77,2 g/cm³", "0,052 g/cm³", "36,6 g/cm³"], "38,6 : 2,0 = 19,3"),
    M("Waarom drijft een ijsberg in zeewater (1,03 g/cm³)?", "IJs (0,92 g/cm³) heeft een kleinere dichtheid dan zeewater", ["IJs is lichter dan zeewater", "IJs lost op in zeewater", "IJs bevat veel lucht"], "Kleinere dichtheid: drijven"),
    M("Een fles bevat 1,0 L olie met een dichtheid van 0,92 g/cm³. Wat is de massa?", "920 g", ["0,92 g", "92 g", "1,1 g"], "1,0 L = 1000 cm³; 1000 × 0,92 = 920 g"),
    M("Een vrachtwagen vervoert 12 m³ zand met een dichtheid van 1600 kg/m³. Wat is de massa?", "19 200 kg", ["0,0075 kg", "1588 kg", "133 kg"], "m = ρ × V = 1600 × 12"),
    M("Een blokje van 30 cm³ heeft een massa van 24 g. Wat doet het in water?", "Drijven, want 24 : 30 = 0,8 g/cm³ is kleiner dan 1,0", ["Zinken, want 24 is een groot getal", "Zinken, want 30 is groter dan 24", "Zweven"], "Eerst de dichtheid berekenen"),
    M("Een zilveren beker heeft een massa van 525 g. Zilver heeft een dichtheid van 10,5 g/cm³. Wat is het volume?", "50 cm³", ["5512,5 cm³", "0,02 cm³", "535,5 cm³"], "525 : 10,5 = 50"),
    M("Wat is de massa van 1 L kerosine met een dichtheid van 0,80 g/cm³?", "0,80 kg", ["800 kg", "80 kg", "1,25 kg"], "1000 cm³ × 0,80 = 800 g = 0,80 kg"),
    M("Een 'gouden' staafje heeft een massa van 96,5 g en een volume van 10 cm³. Goud heeft 19,3 g/cm³. Is het echt goud?", "Nee, de dichtheid is 9,65 g/cm³: veel te laag", ["Ja, want 96,5 is een groot getal", "Ja, want 10 cm³ klopt", "Dat kun je niet berekenen"], "96,5 : 10 = 9,65"),
    M("Waarom gebruikt een tuinman geen 1 m³ water voor één bloempot?", "Omdat 1 m³ gelijk is aan 1000 L en dat veel te veel is", ["Omdat 1 m³ gelijk is aan 10 L", "Omdat water in m³ geen volume heeft", "Omdat 1 m³ gelijk is aan 100 L"], "1 m³ = 1000 L"),
    W("Een liter water heeft een massa van 1,0 kg.", True, "ρ van water is 1,0 g/cm³"),
    W("Een kilo lood heeft meer massa dan een kilo veren.", False, "Beide wegen 1 kilo. Lood neemt alleen minder ruimte in"),
    W("Een voorwerp met een kleinere dichtheid dan water blijft in water drijven.", True, "Kleinere dichtheid: drijven"),
    W("Een groot stuk hout met een dichtheid van 0,7 g/cm³ zinkt omdat het zo zwaar is.", False, "Wat telt is de dichtheid, niet de massa. 0,7 is kleiner dan 1,0"),
    W("5000 L is hetzelfde als 5,0 m³.", True, "1000 L = 1 m³"),
    W("Een gouden ring en een gouden staaf hebben een andere dichtheid omdat de staaf zwaarder is.", False, "Beide zijn goud: dezelfde dichtheid"),
    I("Een blok beton van 2,0 m³ heeft een dichtheid van 2400 kg/m³. De massa is ____ kg.", "4800", "2400 × 2,0 = 4800"),
    I("Een koperen munt heeft een massa van 17,8 g. Koper heeft 8,9 g/cm³. Het volume is ____ cm³.", "2|2,0", "17,8 : 8,9 = 2,0"),
    I("Zeewater heeft een dichtheid van 1,03 g/cm³. In kg/m³ is dat ____.", "1030", "1,03 × 1000 = 1030"),
    O("Waarom blijft een houten plank op water drijven?", "dichtheid", "Hout heeft een kleinere dichtheid dan water.", "Kleinere dichtheid: drijven"),
])

toets(69, "1.1", "§1.1 Dichtheid uit een tabel en meetreeks", "📊", [
    M("Een blokje heeft een massa van 89 g en een volume van 10 cm³. Is het koper (8,9 g/cm³) of ijzer (7,9 g/cm³)?", "Koper", ["IJzer", "Geen van beide", "Dat is niet te zeggen"], "89 : 10 = 8,9 g/cm³"),
    M("Lood heeft volgens de tabel een dichtheid van 11,3 g/cm³. Wat is de massa van 50 cm³ lood?", "565 g", ["4,4 g", "61,3 g", "5650 g"], "m = ρ × V = 11,3 × 50"),
    M("Een ijzeren spijker (7,9 g/cm³ volgens de tabel) heeft een volume van 4,0 cm³. Hoe zwaar is de spijker?", "31,6 g", ["0,51 g", "11,9 g", "3,9 g"], "7,9 × 4,0 = 31,6"),
    M("Aluminium heeft een dichtheid van 2,7 g/cm³. Een stuk aluminium weegt 81 g. Hoeveel cm³ is dat?", "30 cm³", ["218,7 cm³", "0,033 cm³", "83,7 cm³"], "81 : 2,7 = 30"),
    M("In de tabel staan aluminium 2,7 · ijzer 7,9 · koper 8,9 · lood 11,3 (g/cm³). Alle vier zinken in water (1,0 g/cm³). Waarom?", "Alle dichtheden zijn groter dan 1,0 g/cm³", ["Metalen zijn altijd zwaar", "Metalen lossen op in water", "Water is te koud"], "Groter dan water: zinken"),
    M("Drie blokjes: 27 g met 10 cm³, 54 g met 20 cm³ en 81 g met 30 cm³. Wat zie je?", "Steeds 2,7 g/cm³: dezelfde stof", ["De dichtheid stijgt steeds", "De dichtheid daalt steeds", "Het zijn drie verschillende stoffen"], "27 : 10 = 54 : 20 = 81 : 30"),
    M("Een tabel in kg/m³ geeft voor ijzer 7900. Een blok ijzer heeft een volume van 0,50 m³. Wat is de massa?", "3950 kg", ["15 800 kg", "3,95 kg", "7900 kg"], "7900 × 0,50 = 3950"),
    M("Welk metaal heeft 63,2 g bij 8,0 cm³: aluminium (2,7), ijzer (7,9) of lood (11,3)?", "IJzer", ["Aluminium", "Lood", "Geen van drie"], "63,2 : 8,0 = 7,9"),
    M("Een blok lood (11,3 g/cm³) en een blok ijzer (7,9 g/cm³) zijn precies even groot. Welk blok heeft de grootste massa?", "Het blok lood", ["Het blok ijzer", "Ze zijn even zwaar", "Dat is niet te zeggen"], "Grotere dichtheid, dus meer massa per cm³"),
    M("Je hebt 100 g aluminium (2,7 g/cm³) en 100 g lood (11,3 g/cm³). Welk stuk neemt de meeste ruimte in?", "Het aluminium", ["Het lood", "Allebei evenveel", "Dat is niet te zeggen"], "Kleinere dichtheid, dus meer volume voor dezelfde massa"),
    W("Koper (8,9 g/cm³) heeft een grotere dichtheid dan ijzer (7,9 g/cm³).", True, "8,9 is groter dan 7,9"),
    W("Een cm³ lood (11,3 g/cm³) heeft een kleinere massa dan een cm³ aluminium (2,7 g/cm³).", False, "11,3 g tegenover 2,7 g"),
    W("Een dichtheid van 7,9 g/cm³ is hetzelfde als 7900 kg/m³.", True, "× 1000"),
    W("Aluminium heeft 2,7 g/cm³, dus 20 cm³ aluminium heeft een massa van 7,4 g.", False, "Het is 2,7 × 20 = 54 g. Wie deelt, krijgt 7,4"),
    W("Verdubbel je het volume van een stuk koper, dan verdubbelt ook de massa.", True, "De dichtheid blijft gelijk"),
    W("Lood (11,3 g/cm³) en ijzer (7,9 g/cm³): 200 g van elk heeft hetzelfde volume.", False, "Lood heeft de grotere dichtheid, dus een kleiner volume"),
    I("Koper heeft een dichtheid van 8,9 g/cm³. Een stuk koper van 10 cm³ heeft een massa van ____ g.", "89", "8,9 × 10 = 89"),
    I("IJzer heeft een dichtheid van 7,9 g/cm³. Een stuk ijzer van 158 g heeft een volume van ____ cm³.", "20", "158 : 7,9 = 20"),
    I("De dichtheid van lood is 11,3 g/cm³. In kg/m³ is dat ____.", "11300", "11,3 × 1000 = 11300"),
    O("Waarom kunnen twee blokjes met een verschillende massa toch van hetzelfde metaal zijn?", "volume", "Het zwaardere blokje heeft evenredig meer volume.", "Dan is de dichtheid gelijk"),
])

toets(70, "1.1", "§1.1 Eindniveau: dichtheid, eenheden en drijven", "🎯", [
    M("Een stuk metaal weegt 0,500 kg en meet 250 cm³. Wat is de dichtheid in kg/m³?", "2000 kg/m³", ["0,002 kg/m³", "200 kg/m³", "2 kg/m³"], "500 g : 250 cm³ = 2,0 g/cm³ = 2000 kg/m³"),
    M("Een vloeistof heeft een dichtheid van 1,5 g/cm³. Wat is de massa van 2,0 L?", "3,0 kg", ["3,0 g", "1,3 kg", "3000 kg"], "2,0 L = 2000 cm³; 2000 × 1,5 = 3000 g"),
    M("Hoeveel liter is 0,25 m³?", "250 L", ["25 L", "2500 L", "0,25 L"], "0,25 × 1000"),
    M("Goud heeft een dichtheid van 19 300 kg/m³. Een staafje van 1,93 kg: hoeveel cm³ is dat?", "100 cm³", ["0,0001 cm³", "37 249 cm³", "10 cm³"], "1930 g : 19,3 g/cm³ = 100 cm³"),
    M("Mila zegt: 'Mijn blok heeft een grotere massa, dus een grotere dichtheid.' Wat klopt?", "Nee, het volume kan ook groter zijn", ["Ja, dat klopt altijd", "Nee, de dichtheid is altijd kleiner", "Ja, want massa is een stofeigenschap"], "ρ = m : V"),
    M("Welke dichtheid is de grootste?", "1,2 kg/dm³", ["1000 kg/m³", "0,8 g/cm³", "900 kg/m³"], "Alles in g/cm³: 1,2 · 1,0 · 0,8 · 0,9"),
    M("Een stof heeft een dichtheid van 0,75 g/cm³. Wat is het volume van 3,0 kg?", "4000 cm³", ["2250 cm³", "0,0040 cm³", "4,0 cm³"], "3000 g : 0,75 = 4000 cm³"),
    M("Een voorwerp heeft een massa van 150 g en een volume van 120 cm³. Wat doet het in water?", "Zinken", ["Drijven", "Zweven", "Oplossen"], "150 : 120 = 1,25 g/cm³, groter dan 1,0"),
    M("Welke omrekening klopt?", "7,9 g/cm³ = 7900 kg/m³", ["7,9 g/cm³ = 7,9 kg/m³", "7,9 g/cm³ = 0,0079 kg/m³", "7,9 g/cm³ = 790 kg/m³"], "× 1000"),
    M("Stof A: 60 g en 30 cm³. Stof B: 90 g en 60 cm³. Welke heeft de grootste dichtheid?", "A (2,0 g/cm³)", ["B (1,5 g/cm³)", "B, want 90 is groter dan 60", "Ze zijn gelijk"], "60 : 30 = 2,0 en 90 : 60 = 1,5"),
    W("Twee blokken met dezelfde dichtheid hoeven niet even zwaar te zijn.", True, "Ze kunnen een verschillend volume hebben"),
    W("Het volume bereken je met V = m × ρ.", False, "V = m : ρ"),
    W("1 kg/dm³ is hetzelfde als 1 g/cm³.", True, "Hetzelfde getal"),
    W("Een voorwerp met een dichtheid van 1,3 g/cm³ drijft op water.", False, "1,3 is groter dan 1,0: zinken"),
    W("De dichtheid bereken je met ρ = m : V.", True, "Massa gedeeld door volume"),
    W("2,5 m³ is hetzelfde als 25 L.", False, "2,5 m³ = 2500 L"),
    I("Een staaf van 340 g is gemaakt van een stof met ρ = 8,5 g/cm³. Het volume is ____ cm³.", "40", "340 : 8,5 = 40"),
    I("Een stof heeft een dichtheid van 0,70 g/cm³. In kg/m³ is dat ____.", "700", "0,70 × 1000 = 700"),
    I("Een bak van 3,5 m³ is gevuld met olie van 900 kg/m³. De massa is ____ kg.", "3150", "900 × 3,5 = 3150"),
    O("Waarom reken je liters eerst om als de dichtheid in kg/m³ staat?", "eenheid/eenheden/zelfde", "Zodat de eenheden bij elkaar passen.", "Volume en dichtheid moeten in dezelfde volume-eenheid staan"),
])

# ============================ §1.3 fasen & temperatuur ============================
toets(71, "1.3", "§1.3 Kelvin en graden Celsius rekenen", "🌡️", [
    M("Hoeveel kelvin is 50 °C?", "323 K", ["223 K", "50 K", "−223 K"], "50 + 273 = 323"),
    M("Hoeveel °C is 350 K?", "77 °C", ["623 °C", "350 °C", "−77 °C"], "350 − 273 = 77"),
    M("Bij welke temperatuur in °C staan alle moleculen nagenoeg stil?", "−273 °C", ["0 °C", "−100 °C", "273 °C"], "0 K = −273 °C"),
    M("Benzeen smelt bij 279 K en kookt bij 353 K. In welke fase is benzeen bij 30 °C?", "Vloeibaar", ["Vast, want 30 is lager dan 279", "Gas, want 30 is lager dan 353", "Smeltend"], "30 °C = 303 K: tussen 279 K en 353 K"),
    M("Bij 200 K ligt een stof in een bak. Haar smeltpunt is −40 °C en haar kookpunt 90 °C. Welke fase heeft ze?", "Vast", ["Vloeibaar", "Gas", "Smeltend"], "200 K = −73 °C, lager dan −40 °C"),
    M("Stikstof is vloeibaar bij −196 °C. Hoeveel kelvin is dat?", "77 K", ["469 K", "196 K", "−469 K"], "−196 + 273 = 77"),
    M("Welke temperatuur is hoger: 0 K of 0 °C?", "0 °C", ["0 K", "Ze zijn even hoog", "Dat is niet te zeggen"], "0 °C = 273 K"),
    M("Welke temperatuur is het laagst?", "250 K", ["−10 °C", "0 °C", "260 K"], "250 K = −23 °C; −10 °C = 263 K; 260 K = −13 °C"),
    M("Het smeltpunt staat in K en je meting in °C. Wat doe je?", "Allebei in dezelfde eenheid zetten", ["Niets, 1 K is 1 °C", "Het smeltpunt met 273 vermenigvuldigen", "Door 273 delen"], "Reken eerst om, vergelijk daarna"),
    M("Hoeveel kelvin is −40 °C?", "233 K", ["313 K", "−233 K", "40 K"], "−40 + 273 = 233"),
    W("Je rekent van °C naar K door 273 erbij op te tellen.", True, "T(K) = T(°C) + 273"),
    W("0 °C is hetzelfde als 0 K.", False, "0 °C = 273 K"),
    W("Een temperatuur van 400 K is warmer dan 100 °C.", True, "400 K = 127 °C"),
    W("Een temperatuur in kelvin kan negatief zijn.", False, "0 K is het laagste punt"),
    W("−273 °C is hetzelfde als 0 K.", True, "Het absolute nulpunt"),
    W("Van K naar °C tel je 273 erbij op.", False, "Je trekt 273 af"),
    I("−23 °C is ____ K.", "250", "−23 + 273 = 250"),
    I("320 K is ____ °C.", "47", "320 − 273 = 47"),
    I("Een stof smelt bij 85 K. Dat is ____ °C.", "−188|-188", "85 − 273 = −188"),
    O("Waarom mag je een temperatuur in °C niet zomaar vergelijken met een temperatuur in K?", "omreken/schaal/nulpunt", "De schalen beginnen op een ander punt, dus je moet eerst omrekenen.", "0 °C is 273 K"),
])

toets(72, "1.3", "§1.3 Faseovergangen en notatie", "🔁", [
    M("Het water in een sloot wordt ijs. Hoe heet die faseovergang?", "Stollen", ["Smelten", "Verdampen", "Rijpen"], "l → s"),
    M("Je badkamerspiegel beslaat na het douchen. Welke faseovergang is dat?", "Condenseren", ["Verdampen", "Sublimeren", "Stollen"], "g → l"),
    M("Er ontstaat rijp op een autoruit. Welke faseovergang is dat?", "Rijpen", ["Sublimeren", "Condenseren", "Stollen"], "g → s, zonder vloeistof ertussen"),
    M("Droogijs verdwijnt in de lucht zonder een plas te vormen. Welke faseovergang is dat?", "Sublimeren", ["Rijpen", "Smelten", "Verdampen"], "s → g"),
    M("Welke notatie hoort bij het sublimeren van jood?", "jood (s) → jood (g)", ["jood (g) → jood (s)", "jood (l) → jood (g)", "jood (s) → jood (l)"], "Sublimeren is vast naar gas"),
    M("Welke notatie hoort bij water dat stolt?", "water (l) → water (s)", ["water (s) → water (l)", "water (g) → water (l)", "water (l) → water (g)"], "Stollen is vloeistof naar vast"),
    M("Welke faseovergang is het tegenovergestelde van sublimeren?", "Rijpen", ["Condenseren", "Stollen", "Smelten"], "s → g tegenover g → s"),
    M("Wat gebeurt er met de temperatuur van een zuivere stof tijdens een faseovergang?", "Ze blijft gelijk", ["Ze stijgt", "Ze daalt", "Ze springt op en neer"], "Plateau"),
    M("Wanneer is een stof gasvormig?", "Bij een temperatuur hoger dan het kookpunt", ["Bij een temperatuur onder het smeltpunt", "Tussen smeltpunt en kookpunt", "Alleen bij 0 K"], "Boven het kookpunt: gas"),
    M("Een ijsblokje ligt op de keukentafel. Wat gebeurt er?", "Het smelt", ["Het stolt", "Het rijpt", "Het condenseert"], "s → l"),
    W("Bij rijpen gaat een stof direct van gas naar vaste stof.", True, "Zonder vloeistof ertussen"),
    W("Sublimeren is de overgang van gas naar vaste stof.", False, "Dat is rijpen. Sublimeren is vast naar gas"),
    W("Als ijs smelt, blijft het H₂O.", True, "Alleen de fase verandert"),
    W("Bij verdampen gaat een gas over in een vloeistof.", False, "Dat is condenseren"),
    W("Condenseren en verdampen zijn tegengestelde faseovergangen.", True, "l → g tegenover g → l"),
    W("Een stof is vloeibaar bij een temperatuur lager dan het smeltpunt.", False, "Onder het smeltpunt is de stof vast"),
    I("Het smeltpunt van water is ____ °C.", "0", "ijs smelt bij 0 °C"),
    I("Het aantal faseovergangen is ____.", "6|zes", "Smelten, stollen, verdampen, condenseren, sublimeren, rijpen"),
    I("De notatie water (g) staat voor ____.", "waterdamp", "(g) betekent gas"),
    O("Waarom is smeltend ijs nog steeds water?", "molecul/zelfde", "Het zijn dezelfde moleculen, alleen de fase verandert.", "Een faseovergang maakt geen nieuwe stof"),
])

toets(73, "1.3", "§1.3 Fasen en temperatuur in het dagelijks leven", "☀️", [
    M("Een plas na de regen is in de zon verdwenen. Welke faseovergang is dat?", "Verdampen", ["Condenseren", "Smelten", "Rijpen"], "l → g"),
    M("Sneeuw smelt niet in de vrieskou, maar wordt toch langzaam minder. Welke faseovergang is dat?", "Sublimeren", ["Rijpen", "Smelten", "Condenseren"], "s → g"),
    M("Een gesmolten kaars wordt weer hard. Welke faseovergang is dat?", "Stollen", ["Smelten", "Rijpen", "Verdampen"], "l → s"),
    M("Een stof smelt bij 36 °C. Je houdt de stof in je hand (37 °C). In welke fase is ze?", "Vloeibaar", ["Vast", "Gas", "Rijpend"], "37 °C ligt boven het smeltpunt"),
    M("Op een warme dag van 30 °C staat een fles met een stof (smeltpunt −7 °C, kookpunt 59 °C). Wat zit er in de fles?", "Een vloeistof", ["Een vaste stof", "Een gas", "Smeltend ijs"], "Tussen smeltpunt en kookpunt"),
    M("Stikstof kookt bij 77 K. In welke fase is stikstof bij kamertemperatuur (293 K)?", "Gas", ["Vloeibaar", "Vast", "Smeltend"], "293 K ligt boven 77 K"),
    M("Je lichaamstemperatuur is 37 °C. Hoeveel kelvin is dat?", "310 K", ["236 K", "37 K", "−236 K"], "37 + 273"),
    M("Een sauna is 90 °C. Hoeveel kelvin is dat?", "363 K", ["183 K", "90 K", "−183 K"], "90 + 273"),
    M("In een koude, windstille nacht verandert waterdamp direct in ijs op de takken. Welke faseovergang is dat?", "Rijpen", ["Sublimeren", "Stollen", "Condenseren"], "g → s"),
    M("Waar kun je het ontstaan van dauw op het gras aan toeschrijven?", "Waterdamp wordt vloeibaar water", ["Water wordt waterdamp", "IJs wordt vloeibaar water", "Waterdamp wordt ijs"], "g → l"),
    W("Het bevriezen van een sloot is een faseovergang van vloeistof naar vast.", True, "Water (l) → water (s)"),
    W("Als kaarsvet smelt, wordt het een andere stof.", False, "Het is dezelfde stof in een andere fase"),
    W("Een beslagen bril komt doordat waterdamp op het koude glas vloeibaar wordt.", True, "Condenseren"),
    W("Water van 90 °C is gasvormig.", False, "Het kookpunt is 100 °C"),
    W("0 °C is hetzelfde als 273 K.", True, "0 + 273"),
    W("Een blok droogijs in de zon smelt eerst tot een vloeistof.", False, "Droogijs sublimeert: het wordt direct gas"),
    I("Een koude winterdag van −3 °C is ____ K.", "270", "−3 + 273"),
    I("Een vriezer staat op 255 K. Dat is ____ °C.", "−18|-18", "255 − 273"),
    I("Een stof kookt bij 358 K. Dat is ____ °C.", "85", "358 − 273"),
    O("Waarom beslaat een koude bril in een warme ruimte?", "condens", "Waterdamp uit de lucht condenseert op het koude glas.", "g → l"),
])

toets(74, "1.3", "§1.3 Temperatuurverloop en tabel", "📈", [
    M("Je verwarmt een vloeistof en meet elke minuut: 20, 50, 78, 78, 78, 78 °C. Wat is het kookpunt?", "78 °C", ["20 °C", "50 °C", "Er is geen kookpunt"], "De temperatuur blijft tijdens het koken constant"),
    M("Een vaste stof begint bij 52 °C te smelten en is bij 56 °C helemaal vloeibaar. Wat is ze?", "Waarschijnlijk geen zuivere stof", ["Een zuivere stof met smeltpunt 54 °C", "Een zuivere stof met smeltpunt 52 °C", "Een gas"], "Smelttraject, geen smeltpunt"),
    M("Welke stof is bij 25 °C vloeibaar? Tabel: stof A smelt bij 30 °C en kookt bij 120 °C; stof B smelt bij −20 °C en kookt bij 60 °C; stof C smelt bij −90 °C en kookt bij −10 °C.", "B", ["A", "C", "Geen van drie"], "25 ligt tussen −20 en 60"),
    M("Bij 80 °C wil je een vloeistof. Welke stof kies je? (Zelfde tabel: A 30/120, B −20/60, C −90/−10 °C.)", "A", ["B", "C", "Alle drie"], "80 ligt tussen 30 en 120"),
    M("Welke stof is bij 25 °C gasvormig? (Zelfde tabel: A 30/120, B −20/60, C −90/−10 °C.)", "C", ["A", "B", "Geen van drie"], "25 is hoger dan −10"),
    M("Een vloeistof wordt verwarmd. De temperatuur blijft tijdens het koken langzaam stijgen. Wat volgt hieruit?", "Het is geen zuivere stof", ["Het is een zuivere stof", "Het is een gas", "Er is niets over te zeggen"], "Kooktraject"),
    M("Stof P (smeltpunt 250 K, kookpunt 380 K) wordt verwarmd tot 100 °C. Is ze dan vast, vloeibaar of gas?", "Vloeibaar", ["Gas, want 100 is kleiner dan 380", "Vast, want 100 is kleiner dan 250", "Smeltend"], "100 °C = 373 K, kleiner dan 380 K"),
    M("Hoe ziet het temperatuur-tijddiagram eruit tijdens het smelten van een zuivere stof?", "Een horizontaal stuk", ["Een steeds stijgende lijn", "Een dalende lijn", "Een knik naar beneden"], "Constante temperatuur"),
    M("Een diagram heeft een plateau bij 0 °C en een plateau bij 100 °C. Welke fase heeft de stof tussen de plateaus?", "Vloeibaar", ["Vast", "Gas", "Vast en gas tegelijk"], "Tussen smeltpunt en kookpunt"),
    M("Wat is de fase na het tweede plateau (100 °C) van het diagram?", "Gas", ["Vloeibaar", "Vast", "Dat is niet te zeggen"], "Boven het kookpunt"),
    W("Een plateau in een temperatuurgrafiek wijst op een faseovergang.", True, "De temperatuur blijft dan constant"),
    W("Tijdens het smelten van een zuivere stof blijft de temperatuur stijgen.", False, "Die blijft constant"),
    W("Een zuivere stof heeft een vast kookpunt.", True, "Eén kookpunt"),
    W("Een stof met een kooktraject is zuiver.", False, "Een traject hoort bij een mengsel"),
    W("Een stof die bij één vaste temperatuur smelt, is zuiver.", True, "Smeltpunt"),
    W("Een stof met een smelttraject van 52 tot 56 °C heeft een smeltpunt van 54 °C.", False, "Een traject is geen punt"),
    I("Je verwarmt een vaste stof: 5, 18, 31, 31, 31, 44 °C. Het smeltpunt is ____ °C.", "31", "De temperatuur blijft constant"),
    I("Stof Q smelt bij 290 K. Dat is ____ °C.", "17", "290 − 273"),
    I("Een stof met een smelttraject is geen zuivere stof maar een ____.", "mengsel", "Traject betekent mengsel"),
    O("Waarom wijst een plateau in de temperatuurgrafiek op een faseovergang?", "constant/gelijk/blijft", "Tijdens de faseovergang blijft de temperatuur gelijk.", "Constante temperatuur"),
])

toets(75, "1.3", "§1.3 Eindniveau: fasen, schalen en punt of traject", "🏁", [
    M("Hoeveel °C is 50 K?", "−223 °C", ["323 °C", "−50 °C", "223 °C"], "50 − 273"),
    M("Welke faseovergang past bij de notatie CO₂ (g) → CO₂ (s)?", "Rijpen", ["Sublimeren", "Stollen", "Condenseren"], "g → s"),
    M("Welke notatie hoort bij het sublimeren van droogijs?", "CO₂ (s) → CO₂ (g)", ["CO₂ (g) → CO₂ (s)", "CO₂ (l) → CO₂ (g)", "CO₂ (s) → CO₂ (l)"], "s → g"),
    M("Een stof met een smeltpunt onder 0 °C kookt bij 80 °C. Is ze bij 340 K vloeibaar of gasvormig?", "Vloeibaar", ["Gasvormig, want 340 is groter dan 80", "Vast", "Smeltend"], "340 K = 67 °C, onder het kookpunt"),
    M("Een stof is bij 25 °C een gas. Wat weet je dan over haar kookpunt?", "Het ligt onder 25 °C (298 K)", ["Het ligt boven 25 °C", "Het is precies 25 °C", "Er is niets over te zeggen"], "Gas = boven het kookpunt"),
    M("Welke waarneming wijst op een mengsel?", "Een stof smelt tussen 40 en 44 °C", ["Een stof kookt bij precies 118 °C", "Een stof is bij 20 °C gasvormig", "Een stof is bij 0 °C vast"], "Een traject hoort bij een mengsel"),
    M("Welke twee faseovergangen slaan de vloeibare fase over?", "Sublimeren en rijpen", ["Smelten en stollen", "Verdampen en condenseren", "Smelten en verdampen"], "s → g en g → s"),
    M("Wat betekent 0 K?", "De laagst mogelijke temperatuur", ["Het smeltpunt van water", "Het kookpunt van water", "Kamertemperatuur"], "Absolute nulpunt"),
    M("Zuurstof kookt bij 90 K. In welke fase is zuurstof bij −100 °C?", "Gas", ["Vloeibaar", "Vast", "Smeltend"], "−100 °C = 173 K"),
    M("Een thermometer wijst 300 K aan. Hoeveel °C is dat?", "27 °C", ["573 °C", "300 °C", "−27 °C"], "300 − 273"),
    W("Rijpen slaat de vloeibare fase over.", True, "g → s zonder vloeistof ertussen"),
    W("1 K is gelijk aan 273 °C.", False, "Je telt 273 op, het is geen omrekenfactor"),
    W("Een smelttraject duidt op een mengsel.", True, "Een zuivere stof heeft een smeltpunt"),
    W("Het kookpunt van een mengsel is één vaste temperatuur.", False, "Een mengsel heeft een kooktraject"),
    W("Droogijs sublimeert.", True, "s → g"),
    W("Stollen is de overgang van vast naar vloeibaar.", False, "Dat is smelten"),
    I("−13 °C is ____ K.", "260", "−13 + 273"),
    I("−100 °C is ____ K.", "173", "−100 + 273"),
    I("Het absolute nulpunt is ____ °C.", "−273|-273", "0 K"),
    O("Wat is het verschil tussen sublimeren en rijpen?", "gas", "Sublimeren is vast naar gas, rijpen is gas naar vast.", "Tegengestelde overgangen"),
])

# ============================ §1.4 mengsels, oplossingen, pH ============================
toets(76, "1.4", "§1.4 Mengsels herkennen en onderscheiden", "🔎", [
    M("Hoe heet een troebel mengsel van twee vloeistoffen die niet goed mengen?", "Emulsie", ["Suspensie", "Oplossing", "Nevel"], "Twee vloeistoffen = emulsie"),
    M("Modderdeeltjes zweven in water en maken het troebel. Hoe heet dat soort mengsel?", "Suspensie", ["Emulsie", "Rook", "Oplossing"], "Vast in vloeistof = suspensie"),
    M("Sinaasappelsap met vruchtvlees is troebel. Welk soort mengsel is het?", "Suspensie", ["Emulsie", "Oplossing", "Nevel"], "Vaste deeltjes in een vloeistof"),
    M("Waaruit bestaat rook?", "Vaste deeltjes fijn verdeeld in een gas", ["Druppeltjes vloeistof in een gas", "Gasbelletjes in een vloeistof", "Twee vloeistoffen"], "Rook: vast in gas"),
    M("Waaruit bestaat mist?", "Vloeistofdruppeltjes fijn verdeeld in een gas", ["Vaste deeltjes in een gas", "Gasbelletjes in een vaste stof", "Een vaste stof in een vloeistof"], "Nevel: vloeistof in gas"),
    M("Waarom kun je niet door een suspensie heen kijken?", "De deeltjes zijn te groot om licht door te laten", ["De vloeistof is altijd gekleurd", "De vloeistof is een gas", "De deeltjes zijn opgelost"], "Troebel"),
    M("Wat kenmerkt een oplossing?", "Ze is helder en mag best gekleurd zijn", ["Ze is altijd kleurloos", "Ze is troebel", "Er zit altijd een vaste stof op de bodem"], "Helder, ook als gekleurd"),
    M("Een emulsie ontmengt. Welke vloeistof komt bovenin?", "De vloeistof met de kleinste dichtheid", ["De vloeistof met de grootste dichtheid", "De vloeistof met het grootste volume", "Dat is willekeurig"], "Kleinere dichtheid drijft bovenop"),
    M("Wat is de taak van eigeel in mayonaise?", "Olie en water gemengd houden", ["Er een heldere oplossing van maken", "De olie eruit halen", "Het mengsel zuur maken"], "Een emulgator houdt de vloeistoffen gemengd"),
    M("Welk mengsel is GEEN troebel mengsel?", "Een oplossing", ["Een emulsie", "Een suspensie", "Rook"], "Een oplossing is helder"),
    W("Een suspensie is nooit kleurloos.", True, "Altijd gekleurd of wit"),
    W("Een emulsie bestaat uit een vaste stof en een vloeistof.", False, "Een emulsie bestaat uit twee vloeistoffen"),
    W("Een emulsie ontmengt na een tijdje vanzelf.", True, "De vloeistoffen mengen niet goed"),
    W("Een oplossing is altijd troebel.", False, "Een oplossing is juist helder"),
    W("In rook zweven vaste deeltjes in de lucht.", True, "Vast in gas"),
    W("Mist bestaat uit gasbelletjes in een vloeistof.", False, "Mist is nevel: vloeistof in gas"),
    I("In een oplossing zijn de opgeloste deeltjes zo ____ dat de vloeistof helder blijft.", "klein", "Daarom is ze helder"),
    I("Een emulsie die ontmengt, vormt twee ____ boven elkaar.", "lagen", "De lichtere vloeistof zit bovenin"),
    I("Een hulpstof die een emulsie gemengd houdt, heet een ____.", "emulgator", "Bijvoorbeeld eigeel"),
    O("Hoe herken je een suspensie aan de buitenkant?", "troebel", "Het mengsel is troebel.", "Je kunt er niet doorheen kijken"),
])

toets(77, "1.4", "§1.4 Oplossingen, zuur, base en pH", "🧪", [
    M("Een oplossing heeft een pH van 2. Wat is ze?", "Zuur", ["Basisch", "Neutraal", "Een suspensie"], "Onder 7: zuur"),
    M("Een oplossing heeft een pH van 13. Wat is ze?", "Basisch", ["Zuur", "Neutraal", "Een emulsie"], "Boven 7: basisch"),
    M("Welke oplossing is het zuurst: pH 11, pH 7, pH 4 of pH 1?", "pH 1", ["pH 4", "pH 7", "pH 11"], "Hoe lager, hoe zuurder"),
    M("Zeep heeft pH 9 en ammonia pH 11. Wat klopt?", "Ammonia is basischer dan zeep", ["Zeep is basischer dan ammonia", "Allebei zijn zuur", "Ze zijn even basisch"], "Hoe hoger de pH, hoe basischer"),
    M("Een strookje papier wordt groen-blauw in een oplossing. Wat zegt dat?", "De oplossing is basisch", ["De oplossing is zuur", "De oplossing is neutraal", "De oplossing is troebel"], "Groen-blauw = basisch"),
    M("Citroensap bevat een zuur. Welke pH past erbij?", "2", ["7", "9", "13"], "Zuur: pH onder 7"),
    M("Wat geldt voor de pH als een oplossing zuurder wordt?", "De pH wordt lager", ["De pH wordt hoger", "De pH blijft 7", "De pH wordt negatief"], "Lager = zuurder"),
    M("Waarom ga je voorzichtig om met een oplossing van pH 0?", "Ze is sterk zuur en kan huid beschadigen", ["Ze is neutraal", "Ze is een suspensie", "Ze bevat vaste deeltjes"], "Sterk zuur is gevaarlijk"),
    M("Een mengsel is helder en blauw. Welk soort mengsel kan het zijn?", "Een oplossing", ["Een suspensie", "Een emulsie", "Rook"], "Helder, ook als gekleurd"),
    M("Wat is ammonia?", "Een mengsel van water en een base", ["Een mengsel van water en een zuur", "Een zuivere stof", "Een neutrale oplossing"], "Ammonia is basisch"),
    W("Je kunt de pH meten met een strookje pH-papier.", True, "Vergelijk de kleur met het doosje"),
    W("Een oplossing met pH 12 is zuur.", False, "Boven 7 is basisch"),
    W("Citroensap is een zure oplossing.", True, "pH onder 7"),
    W("Hoe zuurder een oplossing, hoe hoger de pH.", False, "Hoe zuurder, hoe lager de pH"),
    W("Ammonia is een mengsel van water en een base.", True, "Basische oplossing"),
    W("In een oplossing kan alleen een vaste stof zijn opgelost.", False, "Ook een vloeistof of gas kan opgelost zijn"),
    I("De pH is een getal dat meestal tussen 0 en ____ ligt.", "14", "pH-schaal"),
    I("Een oplossing van water met een base heet een ____ oplossing.", "basische", "Basisch: pH boven 7"),
    I("Het verschil tussen pH 11 en pH 3 is ____.", "8", "11 − 3"),
    O("Waarom ga je voorzichtiger om met een oplossing van pH 1 dan van pH 6?", "zuur", "pH 1 is veel zuurder.", "Hoe lager de pH, hoe agressiever"),
])

toets(78, "1.4", "§1.4 Mengsels in keuken, badkamer en lucht", "🍳", [
    M("Mayonaise bestaat uit olie en water. Welk soort mengsel is dat?", "Emulsie", ["Suspensie", "Oplossing", "Nevel"], "Twee vloeistoffen"),
    M("Je klopt room op tot een luchtig geheel vol belletjes. Welk soort mengsel ontstaat?", "Schuim", ["Nevel", "Rook", "Suspensie"], "Gas in vloeistof"),
    M("Een spuitbus haarlak laat druppeltjes in de lucht zweven. Welk soort mengsel is dat?", "Nevel", ["Rook", "Schuim", "Emulsie"], "Vloeistof in gas"),
    M("Van een barbecue stijgen fijne vaste deeltjes op in de lucht. Welk soort mengsel is dat?", "Rook", ["Nevel", "Suspensie", "Schuim"], "Vast in gas"),
    M("Chocolademelk met cacaodeeltjes die op de bodem zakken. Welk soort mengsel is dat?", "Suspensie", ["Emulsie", "Oplossing", "Nevel"], "Vaste deeltjes in een vloeistof"),
    M("Appelsap is helder en geel. Welke uitspraak is juist?", "Het kan een oplossing zijn, want het is helder", ["Het is een suspensie, want het is gekleurd", "Het is een emulsie, want het is geel", "Het is nevel"], "Gekleurd en helder kan samen"),
    M("Een dressing van olie (0,91 g/cm³) en azijn (1,01 g/cm³) ontmengt. Welke vloeistof zit bovenin?", "De olie, want die heeft de kleinere dichtheid", ["De azijn, want die heeft de kleinere dichtheid", "De olie, want die heeft de grotere dichtheid", "Allebei"], "Kleinere dichtheid: bovenin"),
    M("Citroensap smaakt zuur. Welke pH past?", "2", ["8", "11", "14"], "Onder 7"),
    M("Een schoonmaakmiddel met ammonia heeft pH 11. Wat betekent dat?", "Het is sterk basisch en vraagt voorzichtigheid", ["Het is zuur", "Het is neutraal", "Het is een suspensie"], "Hoge pH: basisch"),
    M("Waarom gebruik je eigeel bij het maken van mayonaise?", "Anders ontmengen de olie en het water", ["Om er een heldere oplossing van te maken", "Om het zuur te maken", "Om het volume kleiner te maken"], "Hulpstof"),
    W("Mist boven een weiland bestaat uit druppeltjes in lucht.", True, "Vloeistof in gas"),
    W("Rook van een sigaret bestaat uit vloeistofdruppeltjes.", False, "Rook bestaat uit vaste deeltjes in een gas"),
    W("Slagroom bevat luchtbelletjes in een vloeistof.", True, "Gas in vloeistof"),
    W("Frisdrank met pH 3 is basisch.", False, "pH 3 is zuur"),
    W("Blauw zeepsop dat helder is, kan een oplossing zijn.", True, "Helder mag gekleurd zijn"),
    W("Als je olie en azijn schudt, krijg je een heldere oplossing.", False, "Je krijgt een troebele emulsie"),
    I("Het hulpmiddel dat olie en water in dressing gemengd houdt, heet een ____.", "emulgator", "Hulpstof"),
    I("Citroensap heeft pH 2. Dat is ____ dan 7 (hoger of lager).", "lager", "Onder 7 is zuur"),
    I("Rook bestaat uit vaste deeltjes in een ____.", "gas", "Vast in gas"),
    O("Waarom ontmengt een emulsie na een tijdje?", "dichtheid/mengen niet/niet goed/lichter", "De vloeistof met de kleinste dichtheid komt bovenop.", "De vloeistoffen mengen niet goed"),
])

toets(79, "1.4", "§1.4 Mengsels en pH: gegevens lezen", "🗂️", [
    M("Wat is een emulsie? P: vaste stof in vloeistof, troebel · Q: twee vloeistoffen, troebel · U: stof in vloeistof, helder.", "Q", ["P", "U", "Geen van drie"], "Twee vloeistoffen, troebel"),
    M("Welk mengsel is troebel en heeft een vaste stof in een vloeistof? P: vast in vloeistof · R: vast in gas · U: helder.", "P", ["R", "U", "Geen van drie"], "Vast in vloeistof, troebel"),
    M("Wat is rook? R: vaste stof in gas · S: vloeistof in gas · T: gas in vloeistof.", "R", ["S", "T", "Geen van drie"], "Vast in gas"),
    M("Wat is nevel? Q: twee vloeistoffen, troebel · S: vloeistof in gas · T: gas in vloeistof.", "S", ["Q", "T", "Geen van drie"], "Vloeistof in gas"),
    M("Welke letter hoort bij gasbelletjes in een vloeistof? P: vaste stof in vloeistof · T: gas in vloeistof · U: helder.", "T", ["P", "U", "Geen van drie"], "Gas in vloeistof"),
    M("Wat is een oplossing? Q: twee vloeistoffen, troebel · S: vloeistof in gas · U: stof in vloeistof, helder.", "U", ["Q", "S", "Geen van drie"], "Helder"),
    M("Welke stof is het zuurst: citroensap (pH 2), azijn (pH 3) of zeep (pH 9)?", "Citroensap", ["Azijn", "Zeep", "Ze zijn even zuur"], "Laagste pH"),
    M("Welke stof is neutraal: water (pH 7), azijn (pH 3) of ammonia (pH 11)?", "Water", ["Azijn", "Ammonia", "Geen van drie"], "pH 7"),
    M("Welke stoffen zijn basisch: citroensap (2), azijn (3), water (7), zeep (9), ammonia (11)?", "Zeep en ammonia", ["Citroensap en azijn", "Azijn en water", "Water en zeep"], "pH boven 7"),
    M("Citroensap heeft pH 2, azijn pH 3 en water pH 7. Welke van de twee zure stoffen is het minst zuur?", "Azijn", ["Citroensap", "Water", "Ze zijn even zuur"], "pH 3 is hoger dan pH 2"),
    W("Mengsel P (vaste stof in vloeistof) en mengsel Q (twee vloeistoffen) zijn allebei troebel.", True, "Beide zijn troebele mengsels"),
    W("Mengsel U, een stof in een vloeistof die helder blijft, is troebel.", False, "U is helder"),
    W("Citroensap (pH 2) is zuurder dan azijn (pH 3).", True, "pH 2 is lager dan pH 3"),
    W("Zeep heeft pH 9 en is daarom een zure oplossing.", False, "Boven 7 is basisch"),
    W("Water met pH 7 is neutraal.", True, "pH 7"),
    W("Mengsel R, vaste stof in gas, is een nevel.", False, "Vast in gas is rook"),
    I("Mengsel T bestaat uit gas in een vloeistof en heet ____.", "schuim", "Gas in vloeistof"),
    I("Mengsel P: vaste deeltjes in een troebele vloeistof. P is een ____.", "suspensie", "Vast in vloeistof"),
    I("Ammonia heeft pH 11 en water pH 7. Het pH-verschil is ____.", "4", "11 − 7"),
    O("Welke stoffen zitten er in een emulsie?", "vloeistof", "Twee vloeistoffen die niet goed mengen.", "Bijvoorbeeld olie en water"),
])

toets(80, "1.4", "§1.4 Eindniveau: mengsels, emulgator en pH", "🏆", [
    M("Een helder, geel mengsel van water met een opgeloste stof. Welk soort mengsel is dat?", "Oplossing", ["Suspensie", "Emulsie", "Nevel"], "Helder = oplossing"),
    M("Witte kalk in water bezinkt na een tijdje en is troebel. Welk soort mengsel is dat?", "Suspensie", ["Oplossing", "Emulsie", "Nevel"], "Vaste stof in een vloeistof"),
    M("Welk mengsel bestaat uit vloeistofdruppeltjes in een gas?", "Nevel", ["Emulsie", "Suspensie", "Oplossing"], "Vloeistof in gas"),
    M("Wat gebeurt er met een emulsie als je er een emulgator aan toevoegt?", "Ze blijft gemengd, maar blijft troebel", ["Ze wordt een heldere oplossing", "Ze wordt een suspensie", "Ze wordt zuur"], "Een emulgator maakt geen oplossing"),
    M("Welke oplossing is zuurder: pH 3 of pH 5?", "pH 3", ["pH 5", "Allebei even zuur", "Geen van beide"], "Lager = zuurder"),
    M("Waarom is een oplossing met pH 14 gevaarlijk?", "Ze is sterk basisch en agressief", ["Ze is neutraal", "Ze is een suspensie", "Ze is troebel"], "Sterk basisch"),
    M("Waarmee bepaal je of een troebel mengsel een suspensie of een emulsie is?", "Of de verdeelde stof vast of vloeibaar is", ["Of het mengsel gekleurd is", "Of het mengsel warm is", "Hoe zwaar het mengsel is"], "Vast = suspensie, vloeistof = emulsie"),
    M("Welk mengsel is nooit kleurloos?", "Suspensie", ["Oplossing", "Emulsie met pH 7", "Zuiver water"], "Altijd gekleurd of wit"),
    M("Welke oplossing is basisch?", "pH 9", ["pH 3", "pH 6", "pH 1"], "Boven 7"),
    M("Hoe herken je na een uur dat je een emulsie hebt?", "Er zijn twee lagen boven elkaar", ["Er ligt een vaste stof op de bodem", "De vloeistof is helder geworden", "Het is een gas geworden"], "Ontmengen"),
    W("Een emulsie blijft troebel, ook met een emulgator.", True, "Het wordt geen oplossing"),
    W("Elke heldere vloeistof is kleurloos.", False, "Helder en gekleurd kan samen"),
    W("Mist verdwijnt als de druppeltjes verdampen.", True, "Warmte laat de druppeltjes verdampen"),
    W("Een oplossing met pH 8 is zuur.", False, "Boven 7 is basisch"),
    W("Bij ontmengen drijft de lichtere vloeistof bovenop.", True, "Kleinere dichtheid bovenin"),
    W("Nevel bestaat uit vaste deeltjes in een gas.", False, "Nevel is vloeistof in gas"),
    I("Na ontmengen zit de vloeistof met de ____ dichtheid bovenin.", "kleinste|kleinere|laagste|lagere", "Kleinere dichtheid drijft"),
    I("Vaste deeltjes fijn verdeeld in een gas heet ____.", "rook", "Vast in gas"),
    I("Luchtbelletjes die fijn verdeeld zijn in zeepwater vormen ____.", "schuim", "Gas in vloeistof"),
    O("Wat blijft een emulsie, ook al zit er een emulgator in?", "troebel", "Ze blijft troebel.", "Een emulgator maakt geen oplossing"),
])


def main():
    paden = {nr: os.path.join(B.ROOT, f"examen_h1_{nr}.js") for nr in T}
    assert not any(os.path.exists(p) for p in paden.values()), "toets bestaat al — nooit overschrijven"
    for nr, (par, titel, icoon, vr) in T.items():
        soort = [v["type"] for v in vr]
        tel = [soort.count(s) for s in ("mc", "waaronwaar", "invul", "open")]
        assert tel == [10, 6, 3, 1], (nr, tel)
        assert sum(v.get("antwoord") is False for v in vr if v["type"] == "waaronwaar") == 3, (nr, "3 onwaar")
        vr = B.plaats([dict(v) for v in vr], random.Random(f"sch_h1_par_20261203_{nr}"))
        ex = {"id": f"ex-h3-sch-h1-{nr}", "titel": f"Toets {nr} — {titel}", "vak": "Scheikunde · HAVO 3 (H1)", "hoofdstuk": 1,
              "paragraaf": par, "icoon": icoon, "duurMin": 25,
              "vragen": [{"id": f"sch-h1-{nr}_v{i}", **v} for i, v in enumerate(vr, 1)]}
        if "--dry" in os.sys.argv:
            print(nr, "ok, langste %d/%d" % B.langste_aandeel(vr)); continue
        with open(paden[nr], "x", encoding="utf-8") as f:
            f.write("/* Examen conform DURU ENGINE_SPEC (HAVO 3 Scheikunde H1) — gegenereerd door tools/gen_scheikunde_h1_paragraaf_66_80.py */\n")
            f.write("DURU.registerExamen(" + json.dumps(ex, ensure_ascii=False, indent=2) + ");\n")
        print(nr, "langste %d/%d" % B.langste_aandeel(vr))


if __name__ == "__main__":
    main()
