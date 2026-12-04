#!/usr/bin/env python3
"""Scheikunde H2: 10 paragraaftoetsen ex-h3-sch-h2-138…147 (2026-12-03): §2.3 = 138…142, §2.4 = 143…147.
Per toets 20 vragen: 10 mc / 6 waaronwaar (3 onwaar) / 3 invul / 1 open; ~1/3 op Duru's zwakke punten.
Formules Unicode; invul nooit een formule. Schrijft met mode 'x': bestaande toets wordt nooit overschreven.
"""
import importlib.util, json, os, random

_s = importlib.util.spec_from_file_location("basis", os.path.join(os.path.dirname(os.path.abspath(__file__)), "gen_scheikunde_basis.py"))
B = importlib.util.module_from_spec(_s); _s.loader.exec_module(B)
M, W, I, O = B.M, B.W, B.I, B.O
T = {}


def toets(nr, par, titel, icoon, vragen):
    T[nr] = (par, titel, icoon, vragen)


# ---------------- §2.3 ----------------
toets(138, "2.3", "§2.3 Moleculen tellen: coëfficiënt × index", "🔢", [
M("Wat betekent de 3 in 3 H₂O?", "Er zijn drie watermoleculen", ["Elk watermolecuul heeft drie H-atomen", "Er zijn drie zuurstofatomen in één molecuul", "Er zijn drie waterstofmoleculen"], "De coëfficiënt telt moleculen"),
M("Wat betekent de 2 in H₂O?", "Eén molecuul heeft twee H-atomen", ["Er zijn twee watermoleculen", "Er zijn twee zuurstofatomen", "Het molecuul bestaat uit twee delen water"], "De index telt atomen in één molecuul"),
M("Schrijf 2 CH₄ uit. Hoeveel atomen zijn dat samen?", "10", ["5", "6", "8"], "CH₄ + CH₄: twee keer 5 atomen"),
M("Hoeveel H-atomen zitten er in 3 NH₃?", "9", ["3", "4", "12"], "NH₃ + NH₃ + NH₃: drie keer 3 H"),
M("Hoeveel atomen zijn er in totaal in 4 H₂O?", "12", ["6", "7", "16"], "Drie atomen per molecuul, vier moleculen"),
M("Een molecuul glucose is C₆H₁₂O₆. Hoeveel atomen heeft één molecuul?", "24", ["3", "6", "12"], "6 + 12 + 6 = 24"),
M("Je hebt 2 C₂H₆O. Hoeveel C-atomen zijn dat samen?", "4", ["2", "6", "9"], "Elk molecuul heeft 2 C, dus twee keer 2"),
M("Welke notatie betekent vijf moleculen koolstofdioxide?", "5 CO₂", ["CO₁₀", "C₅O₂", "CO₅"], "Het aantal moleculen staat als coëfficiënt voor de formule"),
M("Hoeveel O-atomen zitten er in 2 H₂SO₄?", "8", ["4", "6", "2"], "H₂SO₄ + H₂SO₄: twee keer 4 O"),
M("Welke bewering over 6 O₂ klopt?", "Er zijn zes moleculen met samen 12 atomen", ["Er zijn twee moleculen met samen 12 atomen", "Er zijn zes atomen in totaal", "Er is één molecuul met zes O-atomen"], "Zes keer twee atomen"),
W("In 2 CO₂ zitten in totaal 6 atomen.", True, "CO₂ heeft 3 atomen, twee keer 3 is 6"),
W("Een coëfficiënt verandert de formule van één molecuul.", False, "De coëfficiënt telt alleen hoeveel moleculen er zijn"),
W("De index bij een atoomsoort telt de atomen in één molecuul.", True, "Daarom H₂O twee H-atomen heeft"),
W("In 3 NH₃ zitten 3 atomen stikstof en 3 atomen waterstof.", False, "Drie keer NH₃ geeft 3 N en 9 H"),
W("In 5 HCl zitten in totaal 10 atomen.", True, "HCl heeft 2 atomen, vijf keer 2 is 10"),
W("Een O zonder index betekent dat er geen O-atoom is.", False, "Geen index betekent één atoom"),
I("In 4 NH₃ zitten samen ____ atomen.", "16", "Vier keer 4 atomen"),
I("Hoeveel H-atomen tel je in 2 C₃H₈? ____", "16", "Twee keer 8 H", 0),
I("In 3 SO₃ zitten samen ____ O-atomen.", "9", "Drie keer 3 O"),
O("Hoe bereken je het aantal atomen in 3 NH₃?", "4/vier/keer/vermenigvuldig/uitschrijv", "Je schrijft NH₃ drie keer uit en telt 4 atomen per molecuul.", "Coëfficiënt × atomen per molecuul"),
])

toets(139, "2.3", "§2.3 Van formule naar naam: voorvoegsels", "🏷️", [
M("Hoe heet N₂O₃?", "Distikstoftrioxide", ["Stikstoftrioxide", "Distikstofdioxide", "Tristikstofoxide"], "Di = twee N, tri = drie O"),
M("Hoe heet CCl₄?", "Koolstoftetrachloride", ["Monokoolstoftetrachloride", "Koolstofchloride", "Tetrakoolstofchloride"], "Vooraan geen mono"),
M("Hoe heet SO₂?", "Zwaveldioxide", ["Monozwaveldioxide", "Zwaveloxide", "Dizwaveloxide"], "Eén S zonder mono, twee O = di"),
M("Hoe heet CO?", "Koolstofmono-oxide", ["Koolstofoxide", "Monokoolstofoxide", "Koolstofdioxide"], "Bij de tweede atoomsoort noem je mono wel"),
M("Hoe heet PCl₅?", "Fosforpentachloride", ["Monofosforpentachloride", "Fosforchloride", "Pentafosforchloride"], "Penta = vijf Cl, vooraan geen mono"),
M("Welk voorvoegsel hoort bij het getal zes?", "Hexa", ["Penta", "Hepta", "Tetra"], "Zes is hexa"),
M("Hoe heet N₂O₅?", "Distikstofpentaoxide", ["Stikstofpentaoxide", "Dipentastikstofoxide", "Distikstofhexaoxide"], "Di bij N, penta bij O"),
M("Hoe heet SF₆?", "Zwavelhexafluoride", ["Monozwavelhexafluoride", "Zwavelhexafluor", "Hexazwavelfluoride"], "Vooraan geen mono, zes F = hexa"),
M("Welke formule wordt geschreven als diwaterstofmono-oxide?", "H₂O", ["HO₂", "H₂O₂", "H₂O₃"], "Di = twee H, mono = één O"),
M("Fosfor en chloor vormen PCl₅. Hoe heet deze stof?", "Fosforpentachloride", ["Monofosforpentachloride", "Pentafosforchloride", "Fosforchloride"], "Vooraan geen mono, vijf Cl = penta"),
W("Bij CO₂ hoort de naam monokoolstofdioxide.", False, "Vooraan laat je mono weg: koolstofdioxide"),
W("In de naam distikstofmono-oxide staat di voor twee N-atomen.", True, "Zo is N₂O gebouwd"),
W("De naam van NO is stikstofmono-oxide.", True, "Mono bij de tweede atoomsoort blijft staan"),
W("Zwaveltrioxide heeft drie zwavelatomen.", False, "Vooraan geen voorvoegsel: één S, drie O"),
W("Het voorvoegsel tetra betekent vier.", True, "Tetra = 4"),
W("Het voorvoegsel penta betekent vier.", False, "Penta is vijf, tetra is vier"),
I("Het voorvoegsel voor het getal drie is ____.", "tri", "Tri = drie"),
I("Hoeveel atomen geeft het voorvoegsel penta aan? ____", "5", "Penta = vijf, zoals in distikstofpentaoxide"),
I("Het voorvoegsel voor het getal twee is ____.", "di", "Di = twee"),
O("Waarom staat er in koolstofdioxide geen voorvoegsel bij koolstof?", "eerste/vooraan/weglaat/weg", "Bij de eerste atoomsoort laat je mono weg.", "Alleen bij de tweede atoomsoort noem je mono"),
])

toets(140, "2.3", "§2.3 Molecuulmassa uitrekenen", "⚖️", [
M("Hoe bereken je de molecuulmassa van H₂O?", "2 × massa H + massa O", ["massa H + massa O", "2 × (massa H + massa O)", "massa H × massa O"], "De index telt mee"),
M("Wat is de molecuulmassa van CO₂ (C = 12,01 u; O = 16,00 u)?", "44,01 u", ["28,01 u", "60,02 u", "56,01 u"], "12,01 + 2 × 16,00"),
M("Wat is de molecuulmassa van NH₃ (N = 14,01 u; H = 1,008 u)?", "17,03 u", ["15,02 u", "18,02 u", "42,03 u"], "14,01 + 3 × 1,008"),
M("Wat is de molecuulmassa van O₂ (O = 16,00 u)?", "32,00 u", ["16,00 u", "64,00 u", "8,00 u"], "Twee O-atomen"),
M("Wat is de molecuulmassa van N₂O (N = 14,01 u; O = 16,00 u)?", "44,02 u", ["46,01 u", "30,01 u", "58,03 u"], "2 × 14,01 + 16,00"),
M("Wat is de molecuulmassa van SO₂ (S = 32,07 u; O = 16,00 u)?", "64,07 u", ["48,07 u", "80,07 u", "96,14 u"], "32,07 + 2 × 16,00"),
M("Wat is de molecuulmassa van HCl (H = 1,008 u; Cl = 35,45 u)?", "36,46 u", ["34,44 u", "35,45 u", "72,92 u"], "1,008 + 35,45"),
M("Wat is de molecuulmassa van CH₄ (C = 12,01 u; H = 1,008 u)?", "16,04 u", ["13,02 u", "20,04 u", "64,16 u"], "12,01 + 4 × 1,008"),
M("Wat is de molecuulmassa van H₂SO₄ (H = 1,008 u; S = 32,07 u; O = 16,00 u)?", "98,09 u", ["49,08 u", "81,08 u", "130,16 u"], "2 × 1,008 + 32,07 + 4 × 16,00"),
M("Wat is de molecuulmassa van Cl₂ (Cl = 35,45 u)?", "70,90 u", ["35,45 u", "17,73 u", "106,35 u"], "Twee Cl-atomen"),
W("De molecuulmassa van 2 H₂O is tweemaal die van één H₂O.", True, "Twee moleculen wegen samen het dubbele"),
W("Bij de molecuulmassa laat je de indexen weg.", False, "De index telt hoeveel atomen er zijn, dus die reken je mee"),
W("De molecuulmassa van NO₂ is 46,01 u (N = 14,01 u; O = 16,00 u).", True, "14,01 + 2 × 16,00"),
W("N₂O en NO₂ hebben dezelfde molecuulmassa.", False, "N₂O is 44,02 u en NO₂ is 46,01 u"),
W("De molecuulmassa druk je uit in u.", True, "De atomaire massa-eenheid"),
W("De molecuulmassa van CO (C = 12,01 u; O = 16,00 u) is 44,01 u.", False, "Een O-atoom: 12,01 + 16,00 = 28,01 u"),
I("Molecuulmassa van N₂ (N = 14,01 u): ____ u", "28,02", "2 × 14,01", 0.01),
I("Molecuulmassa van CS₂ (C = 12,01 u; S = 32,07 u): ____ u", "76,15", "12,01 + 2 × 32,07", 0.01),
I("Molecuulmassa van C₃H₈ (C = 12,01 u; H = 1,008 u): ____ u", "44,09", "3 × 12,01 + 8 × 1,008 = 44,094", 0.01),
O("Hoe tel je de index mee bij het berekenen van een molecuulmassa?", "keer/vermenigvuldig/maal", "Je vermenigvuldigt de atoommassa met de index.", "Twee atomen = twee keer de massa"),
])

toets(141, "2.3", "§2.3 Tweeatomige stoffen en verbindingen", "🧪", [
M("Welke stof bestaat uit tweeatomige moleculen?", "Chloor", ["Neon", "Ijzer", "Koolstofdioxide"], "Cl₂ hoort bij BrINClHOF"),
M("Waar staat de afkorting BrINClHOF voor?", "De zeven atoomsoorten die als tweeatomige moleculen voorkomen", ["De zeven edelgassen", "De zeven metalen in de lucht", "De zeven verbindingen met zuurstof"], "Br₂, I₂, N₂, Cl₂, H₂, O₂, F₂"),
M("Hoe noteer je de stof waterstof in een reactievergelijking?", "H₂", ["H", "H₃", "H₂O"], "Waterstof is tweeatomig"),
M("Welke van deze stoffen kun je ontleden, omdat hij twee atoomsoorten bevat?", "Ammoniak", ["Stikstof", "Zuurstof", "Broom"], "NH₃ heeft twee atoomsoorten"),
M("Wat is het verschil tussen Co en CO?", "Co is het metaal kobalt, CO is een verbinding van C en O", ["Co is een gas, CO is een vaste stof", "Co en CO zijn dezelfde stof", "Co heeft twee atomen, CO heeft er één"], "Een tweede letter is klein: dat hoort bij één symbool"),
M("Een flesje bevat jood. Hoe noteer je die stof?", "I₂", ["I", "J₂", "I₃"], "Jood is tweeatomig"),
M("Hoeveel atomen heeft een molecuul O₃ (ozon)?", "3", ["2", "1", "6"], "De index telt de atomen"),
M("Hoeveel atoomsoorten zitten er in C₆H₁₂O₆?", "3", ["6", "12", "24"], "C, H en O. De cijfers zijn aantallen atomen"),
M("Hoe schrijf je op dat er twee losse zuurstofatomen zijn?", "2 O", ["O₂", "2 O₂", "O²"], "Een losse O is één atoom, O₂ is de stof"),
M("Hoe bestaat helium op microniveau?", "Uit losse heliumatomen", ["Uit tweeatomige moleculen", "Uit moleculen van drie atomen", "Uit kleine druppeltjes"], "Edelgassen zijn losse atomen"),
W("Stikstofgas schrijf je als N₂.", True, "N hoort bij BrINClHOF"),
W("Water is een niet-ontleedbare stof.", False, "Water heeft twee atoomsoorten, dus een verbinding"),
W("Het symbool van een atoomsoort schrijf je met hoofdletter, daarna een kleine letter als het symbool uit twee letters bestaat.", True, "Zoals Na en Fe"),
W("Een stof met formule S₈ is een verbinding.", False, "Eén atoomsoort, dus een niet-ontleedbare stof"),
W("Fluor komt in de natuur voor als F₂.", True, "F zit in BrINClHOF"),
W("Neon komt in de natuur voor als Ne₂.", False, "Neon bestaat uit losse atomen"),
I("Hoeveel atomen heeft één molecuul broom? ____", "2", "Br₂"),
I("Hoeveel atoomsoorten bevat een stof met de formule NaCl? ____", "2", "Natrium en chloor"),
I("Hoeveel atomen tel je in één molecuul C₂H₅OH? ____", "9", "2 + 5 + 1 + 1 = 9"),
O("Wat is een verbinding?", "twee/verschillende/atoomsoort", "Een stof met minstens twee verschillende atoomsoorten.", "Meer dan één atoomsoort"),
])

toets(142, "2.3", "§2.3 Eindtoets formuletaal en massa", "🎓", [
M("Je hebt 3 C₂H₄O₂. Hoeveel atomen zijn dat samen?", "24", ["8", "9", "14"], "Eerst uitschrijven: drie keer 8"),
M("Hoeveel H-atomen zijn er in 2 NH₃ en 3 H₂O samen?", "12", ["5", "9", "10"], "2 × 3 + 3 × 2"),
M("Hoe heet P₂O₃?", "Difosfortrioxide", ["Fosfortrioxide", "Difosfordioxide", "Trifosfordioxide"], "Di bij P, tri bij O"),
M("Welke formule past bij distikstofmono-oxide?", "N₂O", ["NO", "N₂O₂", "N₂O₃"], "Di = twee N, mono = één O"),
M("Wat is de molecuulmassa van SO₃ (S = 32,07 u; O = 16,00 u)?", "80,07 u", ["48,07 u", "64,07 u", "112,14 u"], "32,07 + 3 × 16,00"),
M("Wat klopt over 2 O₂?", "Twee moleculen, samen vier atomen", ["Twee atomen, samen vier moleculen", "Eén molecuul met vier atomen", "Vier moleculen met samen twee atomen"], "Coëfficiënt × index"),
M("Hoe heet NO₂?", "Stikstofdioxide", ["Monostikstofdioxide", "Distikstofoxide", "Stikstofoxide"], "Vooraan geen mono"),
M("Welke stof in dit rijtje is een niet-ontleedbare stof?", "Chloor", ["Zwaveldioxide", "Ammoniak", "Methaan"], "Cl₂ heeft één atoomsoort"),
M("In welke notatie staan de meeste atomen?", "3 CH₄", ["2 H₂O", "5 HCl", "2 NH₃"], "3 × 5 = 15 tegenover 6, 10 en 8"),
M("Wat is de molecuulmassa van N₂O₄ (N = 14,01 u; O = 16,00 u)?", "92,02 u", ["46,01 u", "60,02 u", "78,01 u"], "2 × 14,01 + 4 × 16,00"),
W("Het aantal atomen in 2 H₂SO₄ is 14.", True, "Zeven atomen per molecuul"),
W("Dizuurstof is een andere naam voor de stof zuurstof, O₂.", True, "Di = twee O-atomen"),
W("Bij tetrafosfor hoort de formule P₃.", False, "Tetra is vier: P₄"),
W("De molecuulmassa van CO₂ is groter dan die van CO.", True, "44,01 u tegenover 28,01 u"),
W("Koolstofmono-oxide wordt in de naam zonder mono geschreven.", False, "Bij de tweede atoomsoort blijft mono staan"),
W("De 3 in 3 NH₃ betekent dat een molecuul drie N-atomen heeft.", False, "De 3 telt moleculen"),
I("In 5 CO₂ zitten samen ____ atomen.", "15", "Vijf keer 3 atomen"),
I("Molecuulmassa van C₂H₆O (C = 12,01 u; H = 1,008 u; O = 16,00 u): ____ u", "46,07", "2 × 12,01 + 6 × 1,008 + 16,00 = 46,068", 0.01),
I("Het voorvoegsel voor het getal vier is ____.", "tetra", "Tetra = vier"),
O("Wat is het verschil tussen een coëfficiënt en een index?", "molecu/atom/aantal", "De coëfficiënt telt moleculen en de index telt atomen in één molecuul.", "Coëfficiënt voor de formule, index rechtsonder"),
])

# ---------------- §2.4 ----------------
toets(143, "2.4", "§2.4 Protonen, neutronen en elektronen", "⚛️", [
M("Welk deeltje heeft een positieve lading?", "Proton", ["Neutron", "Elektron", "Atoom"], "Proton is 1+"),
M("Welk deeltje zit niet in de kern?", "Elektron", ["Proton", "Neutron", "Alle drie zitten in de kern"], "Elektronen zitten in de wolk"),
M("Wat is de totale lading van een atoom?", "Nul", ["1+", "1−", "Verschilt per atoomsoort"], "Evenveel protonen als elektronen"),
M("Een atoom met 9 protonen is neutraal. Wat weet je dan over de elektronen?", "Er zijn er 9", ["Er zijn er 18", "Er zijn er 0", "Het aantal is niet te zeggen"], "Gelijk aan het aantal protonen"),
M("Wat zit er in de atoomkern?", "Protonen en neutronen", ["Alleen protonen", "Alleen neutronen", "Protonen en elektronen"], "Een kern is niet alleen een proton"),
M("Welk deeltje heeft vrijwel geen massa?", "Elektron", ["Proton", "Neutron", "Atoomkern"], "Het elektron is bijna 2000 keer lichter dan een proton"),
M("Waaraan herken je de atoomsoort?", "Aan het aantal protonen", ["Aan het aantal neutronen", "Aan de massa van de kern", "Aan de grootte van de wolk"], "Atoomnummer"),
M("Een atoom met 11 protonen heeft:", "Niet altijd 11 neutronen", ["Altijd 11 neutronen", "Altijd 22 neutronen", "Nooit neutronen"], "Neutronen kunnen een ander aantal zijn"),
M("Hoe is een elektron elektrisch geladen?", "Negatief, 1−", ["Positief, 1+", "Neutraal", "Wisselend"], "Een elektron is negatief"),
M("Wat weet je over de lading van de atoomkern?", "Die is positief", ["Die is negatief", "Die is nul", "Die is gelijk aan de elektronenlading"], "Protonen zijn positief, neutronen neutraal"),
W("Een atoom is als geheel elektrisch neutraal.", True, "Protonen en elektronen zijn in gelijk aantal"),
W("Het proton en de atoomkern zijn hetzelfde.", False, "De kern bevat ook neutronen"),
W("Een neutron is negatief geladen.", False, "Neutronen hebben geen lading"),
W("Elektronen bewegen rond de kern.", True, "Ze zitten in de elektronenwolk"),
W("Een kern met twaalf protonen heeft altijd twaalf neutronen.", False, "Het aantal neutronen kan verschillen"),
W("Een proton en een neutron hebben ongeveer dezelfde massa.", True, "Allebei ongeveer 1 u"),
I("Een neutraal atoom heeft 17 protonen. Het aantal elektronen is ____.", "17", "Gelijk aan het aantal protonen"),
I("De lading van een neutron is ____ (schrijf het getal).", "0|nul", "Neutronen zijn neutraal"),
I("Een neutraal zuurstofatoom heeft 8 elektronen, dus ____ protonen.", "8", "Gelijk aan het aantal elektronen"),
O("Waarom is een atoom als geheel neutraal?", "evenveel/gelijk/protonen/elektronen/opheff", "Er zijn evenveel protonen als elektronen, dus de ladingen heffen elkaar op.", "1+ en 1− samen nul"),
])

toets(144, "2.4", "§2.4 Atoomnummer en massagetal: neutronen berekenen", "🧮", [
M("Hoe bereken je het aantal neutronen?", "Massagetal min atoomnummer", ["Massagetal plus atoomnummer", "Atoomnummer min massagetal", "Massagetal gedeeld door atoomnummer"], "Aftrekken, niet optellen"),
M("Fe heeft atoomnummer 26 en massagetal 56. Hoeveel neutronen?", "30", ["26", "56", "82"], "56 − 26"),
M("Calcium heeft atoomnummer 20 en massagetal 40. Hoeveel neutronen?", "20", ["40", "60", "0"], "40 − 20"),
M("Koper-63 heeft 29 protonen. Hoeveel neutronen?", "34", ["29", "63", "92"], "63 − 29"),
M("Wat betekent het massagetal?", "Het aantal protonen plus neutronen", ["Het aantal protonen", "Het aantal elektronen", "Het aantal neutronen"], "Kerndeeltjes"),
M("Aluminium: atoomnummer 13, massagetal 27. Hoeveel elektronen in het neutrale atoom?", "13", ["14", "27", "40"], "Gelijk aan het aantal protonen"),
M("Een lithiumatoom heeft 3 protonen en 4 neutronen. Wat is het massagetal?", "7", ["1", "3", "12"], "3 + 4"),
M("Wat is het massagetal van een atoom met 8 protonen en 10 neutronen?", "18", ["2", "8", "80"], "8 + 10"),
M("Uranium-238 heeft atoomnummer 92. Hoeveel neutronen?", "146", ["92", "238", "330"], "238 − 92"),
M("Waarom is optellen van atoomnummer en massagetal fout?", "Het massagetal bevat de protonen al", ["Atoomnummer telt neutronen", "Je moet delen", "Massagetal is geen getal"], "Protonen zitten al in het massagetal"),
W("Het atoomnummer is gelijk aan het aantal protonen.", True, "Dat bepaalt de atoomsoort"),
W("Het aantal neutronen is altijd gelijk aan het atoomnummer.", False, "Dat geldt niet voor alle atomen"),
W("Een atoom met massagetal 14 en atoomnummer 6 heeft 20 neutronen.", False, "14 − 6 = 8"),
W("Een atoom met atoomnummer 17 en massagetal 35 heeft 18 neutronen.", True, "35 − 17"),
W("Het massagetal is altijd groter dan of gelijk aan het atoomnummer.", True, "Protonen zitten in beide"),
W("Het massagetal is het aantal elektronen plus neutronen.", False, "Protonen plus neutronen"),
I("Fluor: massagetal 19, atoomnummer 9. Aantal neutronen: ____", "10", "19 − 9"),
I("Zilver: massagetal 107, atoomnummer 47. Aantal neutronen: ____", "60", "107 − 47"),
I("Lood: massagetal 208, atoomnummer 82. Aantal neutronen: ____", "126", "208 − 82"),
O("Hoe bereken je het aantal neutronen in een atoom?", "af/min/massagetal/atoomnummer", "Je trekt het atoomnummer af van het massagetal.", "Massagetal − atoomnummer"),
])

toets(145, "2.4", "§2.4 Isotopen en gemiddelde atoommassa", "🧬", [
M("Wat bedoel je met isotopen?", "Atomen van één atoomsoort met een verschillend aantal neutronen", ["Atomen met een verschillend aantal protonen", "Atomen met een verschillend aantal elektronen", "Moleculen van dezelfde stof"], "Zelfde protonen, ander aantal neutronen"),
M("Wat hebben isotopen van dezelfde atoomsoort altijd gelijk?", "Het atoomnummer", ["Het massagetal", "De massa", "Het aantal neutronen"], "Gelijke protonen"),
M("Koolstof-12 en koolstof-14 verschillen in:", "Het aantal neutronen", ["Het aantal protonen", "Het atoomnummer", "De lading"], "14 − 12 = 2 neutronen meer"),
M("Hoeveel neutronen heeft koolstof-14 (atoomnummer 6)?", "8", ["6", "14", "20"], "14 − 6"),
M("Waarom kan de atoommassa van een atoomsoort geen geheel getal zijn?", "Het is een gemiddelde van isotopen", ["Neutronen zijn geen hele deeltjes", "Elektronen wegen mee", "Atomen worden gemeten met fouten"], "Gewogen gemiddelde"),
M("Chloor-35 en chloor-37 zijn:", "Isotopen", ["Moleculen", "Twee atoomsoorten", "Verbindingen"], "Zelfde atoomnummer, ander massagetal"),
M("Een atoomsoort komt voor als 50% 107 u en 50% 109 u. Gemiddelde massa?", "108 u", ["107 u", "109 u", "216 u"], "Gemiddeld van de twee"),
M("Hoeveel neutronen heeft waterstof-3 (tritium, atoomnummer 1)?", "2", ["1", "3", "4"], "3 − 1"),
M("Isotopen met een grotere massa hebben:", "Meer neutronen", ["Meer protonen", "Meer elektronen in een neutraal atoom", "Een andere atoomsoort"], "Alleen neutronen verschillen"),
M("In het periodiek systeem staat bij Cl 35,45 u. Dat getal is:", "Een gemiddelde van natuurlijke isotopen", ["De massa van één atoom", "Het aantal neutronen", "Het atoomnummer"], "Gewogen gemiddelde"),
W("Alle isotopen van chloor hebben 17 protonen.", True, "Anders waren het andere atoomsoorten"),
W("Koolstof-12 en koolstof-14 hebben een verschillend atoomnummer.", False, "Het atoomnummer is gelijk"),
W("Een atoom met 11 protonen kan een ander aantal neutronen hebben dan 11.", True, "Het aantal neutronen hoeft niet gelijk te zijn aan het aantal protonen"),
W("Ieder atoom van één atoomsoort heeft precies dezelfde massa.", False, "Door isotopen verschilt de massa"),
W("Het gemiddelde van 20 u (90%) en 22 u (10%) is 21 u.", False, "Gewogen: 0,90 × 20 + 0,10 × 22 = 20,2 u"),
W("Koolstof-14 is een isotoop van koolstof-12.", True, "Beide hebben 6 protonen"),
I("Boor: 20% weegt 10 u en 80% weegt 11 u. Gemiddelde atoommassa: ____ u", "10,8", "0,20 × 10 + 0,80 × 11", 0.01),
I("Koper: 70% weegt 63 u en 30% weegt 65 u. Gemiddelde atoommassa: ____ u", "63,6", "0,70 × 63 + 0,30 × 65", 0.01),
I("Neon: 90% weegt 20 u en 10% weegt 22 u. Gemiddelde atoommassa: ____ u", "20,2", "0,90 × 20 + 0,10 × 22", 0.01),
O("Waarom is de atoommassa in het periodiek systeem geen geheel getal?", "isotop/neutron/gemiddeld/mengsel", "Het is een gemiddelde van isotopen met verschillende massa's.", "Natuurlijke mengsels"),
])

toets(146, "2.4", "§2.4 Atoommodellen en de lege ruimte", "🏛️", [
M("Welk model vergelijk je met een krentenbol?", "Thomson", ["Dalton", "Rutherford", "Mendelejev"], "Elektronen als krenten"),
M("Hoe zag Dalton het atoom?", "Als een ondeelbaar deeltje zonder onderdelen", ["Als een bol met krenten", "Als een kern met een wolk", "Als schillen om een kern"], "Een soort hard kogeltje"),
M("Wat ontdekte Rutherford met zijn goudfolie-experiment?", "Het atoom heeft een kleine, zware kern", ["Het atoom is massief", "Elektronen zijn positief", "Atomen bestaan niet"], "Meeste deeltjes gingen er doorheen"),
M("In welk jaar kwam Rutherford met zijn model?", "1911", ["1803", "1897", "1913"], "Goudfolie-experiment"),
M("Hoe groot is het deel van een atoom dat bijna leeg is?", "Meer dan 99%", ["Ongeveer 50%", "Ongeveer 10%", "Het atoom is nooit leeg"], "Een atoom is bijna helemaal lege ruimte"),
M("Wat is ongeveer de verhouding kern en atoom?", "Als een mug in een stadion", ["Als een voetbal in een kamer", "Als een berg in een dorp", "Even groot"], "De kern is piepklein"),
M("Welke ontdekking deed Thomson?", "Het elektron", ["De kern", "Het neutron", "Het goudfolie-effect"], "Negatief geladen deeltje"),
M("Wat zagen Rutherford en zijn team bij de meeste deeltjes op de goudfolie?", "Ze gingen recht door de folie", ["Ze kaatsten allemaal terug", "Ze bleven in de folie steken", "Ze werden niet gemeten"], "Doorgaan wil zeggen: veel lege ruimte"),
M("Wat veranderde Rutherford aan het model van Thomson?", "Hij zette de positieve lading in een kleine kern", ["Hij haalde de elektronen weg", "Hij maakte het atoom massief", "Hij voegde neutronen toe"], "Kernmodel"),
M("In welk model bewegen elektronen om een kleine kern?", "Rutherford", ["Dalton", "Thomson", "Mendelejev"], "Rutherford ontdekte in 1911 de kern; de elektronen bewegen eromheen"),
W("Volgens Thomson bestaat het atoom uit een kern met een wolk.", False, "Dat is Rutherford, Thomson had een bol met krenten"),
W("Het atoom van Dalton heeft een kern en een wolk.", False, "Dalton dacht aan een massief bolletje"),
W("Volgens Rutherford zit bijna alle massa in een kleine kern.", True, "De kern is zwaar en piepklein"),
W("Een atoom is bijna helemaal leeg.", True, "Meer dan 99%"),
W("Een model hoeft de werkelijkheid niet helemaal te beschrijven.", True, "Het wordt bijgesteld als er nieuwe ontdekkingen zijn"),
W("Rutherford ontdekte het elektron.", False, "Dat was Thomson"),
I("Rutherford schoot ____deeltjes op goudfolie.", "alfa", "Alfadeeltjes"),
I("Dalton zag het atoom als een massief ____.", "bolletje|bol|kogeltje|kogel", "Een hard kogeltje"),
I("De deeltjes die door de goudfolie gingen, gingen vooral door de lege ____.", "ruimte", "Atoom is bijna leeg"),
O("Waarom gingen de meeste deeltjes door de goudfolie heen?", "leeg/ruimte", "Een atoom bestaat vooral uit lege ruimte.", "De kern is heel klein"),
])

toets(147, "2.4", "§2.4 Eindtoets atoombouw en periodiek systeem", "🎓", [
M("Waarop zijn de atoomsoorten in het periodiek systeem geordend?", "Op atoomnummer", ["Op massagetal", "Op het aantal neutronen", "Op alfabet"], "Van klein naar groot"),
M("Wat is de verdienste van Mendelejev voor de scheikunde?", "Hij ordende de atoomsoorten in een tabel", ["Hij ontdekte alle atoomsoorten", "Hij ontdekte het proton", "Hij bedacht het krentenbolmodel"], "Hij liet ook plaatsen vrij"),
M("Welk atoom heeft meer neutronen: massagetal 27 met 13 protonen of massagetal 24 met 12 protonen?", "Het eerste, 14 tegenover 12", ["Het tweede, 14 tegenover 12", "Ze hebben evenveel", "Het eerste, 27 tegenover 24"], "Aftrekken"),
M("Een kern bevat 15 protonen en 16 neutronen. Hoeveel kerndeeltjes zijn dat samen?", "31", ["1", "15", "16"], "15 + 16 = massagetal"),
M("Wat heb je aan het atoomnummer?", "Het geeft het aantal protonen", ["Het geeft het aantal neutronen", "Het geeft het massagetal", "Het geeft de lading"], "Dat bepaalt de atoomsoort"),
M("Welk model liet een kern zien?", "Rutherford", ["Dalton", "Thomson", "Geen van allen"], "Kernmodel"),
M("In het periodiek systeem vormen rijen:", "Perioden", ["Groepen", "Isotopen", "Schillen"], "Rijen zijn perioden"),
M("Zwavel heeft massagetal 32 en 16 protonen. Wat klopt over de neutronen?", "Er zijn er 16", ["Er zijn er 32", "Er zijn er 48", "Er zijn er 0"], "32 − 16"),
M("Een neutraal atoom heeft 20 elektronen. Hoeveel protonen heeft het?", "20", ["0", "10", "40"], "Evenveel"),
M("Wat is het gemiddelde van 50% 69 u en 50% 71 u?", "70 u", ["69 u", "71 u", "140 u"], "Midden van de twee"),
W("In het periodiek systeem volgen de atoomsoorten op elkaar volgens oplopend atoomnummer.", True, "Een plaats erbij betekent een proton erbij"),
W("Een kern bestaat alleen uit protonen.", False, "Ook neutronen"),
W("Een natriumatoom heeft altijd evenveel neutronen als protonen.", False, "Niet altijd gelijk"),
W("Een groep is een verticale kolom in het periodiek systeem.", True, "Verticale kolommen = groepen"),
W("Een elektron heeft ongeveer dezelfde massa als een proton.", False, "Het elektron is veel lichter"),
W("In een neutraal atoom heffen de protonen en elektronen elkaars lading op.", True, "Lading 0"),
I("Zink-65 heeft atoomnummer 30. Aantal neutronen: ____", "35", "65 − 30"),
I("Aluminium heeft massagetal 27 en atoomnummer 13. Aantal neutronen: ____", "14", "27 − 13"),
I("Rutherford ontdekte de atoomkern in het jaar ____.", "1911", "Het goudfolie-experiment van Rutherford was in 1911"),
O("Wat betekent het atoomnummer?", "proton", "Het is het aantal protonen in de kern.", "Dat bepaalt de atoomsoort"),
])


def main():
    paden = {nr: os.path.join(B.ROOT, f"examen_h2_{nr}.js") for nr in T}
    assert not any(os.path.exists(p) for p in paden.values()), "toets bestaat al — nooit overschrijven"
    for nr, (par, titel, icoon, vr) in T.items():
        soort = [v["type"] for v in vr]
        assert [soort.count(s) for s in ("mc", "waaronwaar", "invul", "open")] == [10, 6, 3, 1], (nr, [soort.count(s) for s in ("mc", "waaronwaar", "invul", "open")])
        assert sum(v.get("antwoord") is False for v in vr if v["type"] == "waaronwaar") == 3, (nr, "3 onwaar")
        vr = B.plaats([dict(v) for v in vr], random.Random(f"sch_h2_par_20261203_{nr}"))
        ex = {"id": f"ex-h3-sch-h2-{nr}", "titel": f"Toets {nr} — {titel}", "vak": "Scheikunde · HAVO 3 (H2)", "hoofdstuk": 2,
              "paragraaf": par, "icoon": icoon, "duurMin": 25,
              "vragen": [{"id": f"sch-h2-{nr}_v{i}", **v} for i, v in enumerate(vr, 1)]}
        if "--dry" in os.sys.argv:
            print(nr, "ok, langste %d/%d" % B.langste_aandeel(vr)); continue
        with open(paden[nr], "x", encoding="utf-8") as f:
            f.write("/* Examen conform DURU ENGINE_SPEC (HAVO 3 Scheikunde H2) — gegenereerd door tools/gen_scheikunde_h2_paragraaf_138_147.py */\n")
            f.write("DURU.registerExamen(" + json.dumps(ex, ensure_ascii=False, indent=2) + ");\n")
        print(nr, "langste %d/%d" % B.langste_aandeel(vr))


if __name__ == "__main__":
    main()
