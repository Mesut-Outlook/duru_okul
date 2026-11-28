#!/usr/bin/env python3
"""Scheikunde H2: 10 zwakte-toetsen ex-h3-sch-h2-93…102 (2026-11-28), uit de pogingen sinds 2026-11-22 (83–92 + herhalingen).
Hardnekkig (3e ronde): coëfficiënt × index tellen → nu eerst UITSCHRIJVEN (2 SO₂ = SO₂ + SO₂), dan tellen.
Verder: mono vooraan weglaten / achteraan wel, naam → formule, molecuulmassa (leeg; N₂O als NO₂ berekend),
neutron = geen lading, kern ≠ proton, e = p (niet p + n), neutronen = massagetal − atoomnummer (Duru telde op),
isotopen = zelfde protonen, atoommodellen, vaste stof trilt / gas botst, metalen = losse atomen.
Opbouw zoals 83–92: per toets 10 zwak (vooraan, kleine stappen) / 6 overig / 4 herhaling; 10 mc, 6 w-o (3 onwaar), 3 invul, 1 open.
Formules in Unicode; invul nooit een formule. Schrijft met mode 'x': bestaande toets wordt nooit overschreven.
"""
import importlib.util, json, os, random

_s = importlib.util.spec_from_file_location("z", os.path.join(os.path.dirname(os.path.abspath(__file__)), "gen_scheikunde_h2_zwakte_83_92.py"))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
B = Z.B
M, W, I, O = B.M, B.W, B.I, B.O
T = {}


def toets(nr, par, titel, icoon, zwak, overig, herhaling):
    assert (len(zwak), len(overig), len(herhaling)) == (10, 6, 4), (nr, len(zwak), len(overig), len(herhaling))
    T[nr] = (par, titel, icoon, zwak + overig + herhaling)


toets(93, "2.3", "§2.3 Coëfficiënt: eerst uitschrijven, dan tellen", "🔢", [
M("Stap 1: 2 SO₂ betekent hetzelfde als …", "SO₂ + SO₂", ["S₂O₂", "SO₄", "S₂O₄"], "De coëfficiënt 2 zegt: het molecuul SO₂ staat er twee keer"),
M("Stap 2: hoeveel O-atomen tel je in SO₂ + SO₂?", "4", ["2", "3", "6"], "Elk SO₂ heeft 2 O. Twee keer 2 = 4"),
M("Stap 3: hoeveel atomen tel je in totaal in SO₂ + SO₂?", "6", ["3", "4", "5"], "Elk SO₂ heeft 3 atomen (1 S + 2 O). Twee keer 3 = 6. Wie 4 zegt, telt alleen de O"),
I("3 SF₆ = SF₆ + SF₆ + SF₆. Hoeveel F-atomen zijn dat samen? ____", "18", "Elk SF₆ heeft 6 F. Drie keer 6 = 18. Wie 6 zegt, vergeet de coëfficiënt"),
M("Wat telt de coëfficiënt (het grote getal vóór de formule)?", "Hele moleculen", ["Atomen van de eerste soort", "Atomen van de laatste soort", "Verschillende atoomsoorten"], "De coëfficiënt zegt hoeveel moleculen er zijn"),
W("In 2 CO₂ zitten twee zuurstofatomen.", False, "2 CO₂ = CO₂ + CO₂, dus 2 × 2 = 4 O-atomen"),
M("Hoeveel H-atomen zitten er in 3 H₂O?", "6", ["3", "2", "5"], "H₂O + H₂O + H₂O: drie keer 2 H = 6"),
M("Hoeveel atomen bevat één molecuul H₂SO₄ in totaal?", "7", ["6", "4", "8"], "2 H + 1 S + 4 O = 7. De S zonder index telt ook één keer mee"),
O("Wat telt de 4 in 4 CO₂? Zeg wat er vier keer is.", "molecu", "Er zijn vier moleculen CO₂.", "Alleen 'coëfficiënt' zeggen is de naam, niet wat hij telt"),
W("In 5 NH₃ zitten 15 waterstofatomen.", True, "Vijf keer NH₃, elk met 3 H: 5 × 3 = 15"),
], [
M("Welke van deze stoffen kun je ontleden?", "NH₃", ["N₂", "H₂", "Ne"], "Alleen NH₃ bevat twee atoomsoorten"),
W("De stof O₂ is niet-ontleedbaar.", True, "O₂ bevat maar één atoomsoort"),
M("Welke naam hoort bij CO₂?", "Koolstofdioxide", ["Monokoolstofdioxide", "Koolstofmono-oxide", "Dikoolstofoxide"], "Vooraan geen mono, twee O = dioxide"),
I("Een neutraal atoom heeft 8 protonen. Hoeveel elektronen? ____", "8", "Neutraal: evenveel elektronen als protonen"),
M("Waaruit bestaat een stuk ijzer op microniveau?", "Losse ijzeratomen", ["IJzermoleculen", "Fe₂-moleculen", "Kleine stukjes roest"], "Metalen bestaan uit gestapelde losse atomen, niet uit moleculen"),
W("Metalen bestaan uit moleculen.", False, "Metalen bestaan uit losse atomen"),
], [
M("Welk symbool hoort bij natrium?", "Na", ["N", "Ni", "Ne"], "Na = natrium, N = stikstof, Ni = nikkel, Ne = neon"),
I("Hoeveel atoomsoorten zitten er in C₂H₆O? ____", "3", "C, H en O"),
W("De index staat vóór de formule.", False, "De index staat rechtsonder het symbool. Vóór de formule staat de coëfficiënt"),
W("Groep 17 heet de halogenen.", True, "Groep 17 = halogenen, groep 18 = edelgassen"),
])

toets(94, "2.3", "§2.3 Van formule naar naam", "🏷️", [
M("Stap 1: N₂O. Welk voorvoegsel krijgt stikstof?", "di", ["mono", "tri", "geen"], "Index 2 = di"),
M("Stap 2: N₂O. Wat komt er achteraan in de naam?", "mono-oxide", ["oxide", "dioxide", "monozuurstof"], "Eén O, en achteraan noem je mono wél"),
M("Stap 3: hoe heet N₂O dus?", "Distikstofmono-oxide", ["Distikstofoxide", "Stikstofdioxide", "Monostikstofdioxide"], "Di bij N, mono-oxide achteraan. Stikstofdioxide is NO₂"),
W("SiF₄ heet siliciumtetrafluoride.", True, "Vooraan één Si: geen mono. Vier F: tetra"),
W("SO₃ heet monozwaveltrioxide.", False, "Vooraan laat je mono weg: zwaveltrioxide"),
M("Welke naam past bij SF₂?", "Zwaveldifluoride", ["Monozwaveldifluoride", "Dizwavelfluoride", "Zwavelfluoride"], "Eén S (geen mono), twee F (di)"),
M("Welke naam past bij NO₂?", "Stikstofdioxide", ["Distikstofoxide", "Stikstofmono-oxide", "Monostikstofdioxide"], "Eén N vooraan zonder mono, twee O = dioxide"),
I("In de naam van PCl₃ krijgt chloor het voorvoegsel ____.", "tri", "Drie Cl = trichloride: fosfortrichloride"),
O("Waarom staat er in koolstofmono-oxide wél 'mono'?", "tweede/achter", "Bij de tweede atoomsoort noem je mono wel.", "Alleen vooraan laat je mono weg"),
W("Bij de eerste atoomsoort laat je 'mono' weg.", True, "Daarom CO₂ = koolstofdioxide"),
], [
M("Hoeveel atomen tel je in 2 NO₂?", "6", ["3", "4", "5"], "NO₂ + NO₂: twee keer 3 atomen = 6"),
I("Molecuulmassa van CO₂ (C = 12,01 u; O = 16,00 u): ____ u", "44,01", "12,01 + 2 × 16,00 = 44,01 u", 0.01),
W("Een model is een versimpelde weergave van de werkelijkheid.", True, "Een model klopt niet tot in elk detail"),
M("Wat is de lading van het deeltje n in de kern?", "Geen lading", ["1+", "1−", "2+"], "Neutron = neutraal. Proton 1+, elektron 1−"),
M("Hoe bewegen de moleculen in een vaste stof?", "Ze trillen op hun plek", ["Ze staan helemaal stil", "Ze bewegen langs elkaar", "Ze vliegen vrij rond"], "Ook in een vaste stof bewegen moleculen: ze trillen"),
W("Isotopen van één atoomsoort hebben een verschillend aantal protonen.", False, "Zelfde protonen, verschillend aantal neutronen"),
], [
M("Wat is de triviale naam van H₂O?", "Water", ["Zuurstof", "Waterstof", "Peroxide"], "Water is de alledaagse naam"),
M("Welk symbool hoort bij kalium?", "K", ["Ka", "Ca", "C"], "K = kalium, Ca = calcium, C = koolstof"),
W("Ca is het symbool van kalium.", False, "Ca is calcium. Kalium is K"),
I("Hoeveel atoomsoorten zitten er in SF₆? ____", "2", "Zwavel en fluor"),
])

toets(95, "2.3", "§2.3 Van naam naar formule", "✏️", [
M("Stap 1: zwaveldioxide. Hoeveel S-atomen staan er in de formule?", "1", ["2", "0", "3"], "Geen voorvoegsel vooraan betekent één atoom"),
M("Stap 2: hoe schrijf je zwaveldioxide dus?", "SO₂", ["S₂O", "SiO₂", "S₂O₂"], "Eén S, di = twee O. Si is silicium"),
M("Welke formule hoort bij koolstoftetrachloride?", "CCl₄", ["C₄Cl", "CCl₃", "C₄Cl₄"], "Eén C, tetra = vier Cl"),
M("Welke formule hoort bij dichloormono-oxide?", "Cl₂O", ["ClO₂", "Cl₂O₂", "C₂O"], "Di = twee Cl, mono = één O. C is koolstof, geen chloor"),
M("Welke formule hoort bij dibroommonosulfide?", "Br₂S", ["BrS₂", "B₂S", "Br₂S₂"], "Di = twee Br, monosulfide = één S. B is boor"),
W("De stof waterstof noteer je als H₂.", True, "Waterstof hoort bij de zeven stoffen in paren"),
W("Met het losse symbool N bedoel je de stof stikstof.", False, "N is één atoom. De stof stikstof is N₂"),
M("Welke formule hoort bij de stof fluor?", "F₂", ["F", "Fl₂", "2 F"], "Fluor komt in paren voor: F₂. 2 F zijn twee losse atomen"),
I("Hoeveel stoffen bestaan uit moleculen van twee dezelfde atomen? ____", "7", "Br, I, N, Cl, H, O, F: zeven stoffen"),
O("Waarom schrijf je de stof zuurstof als O₂ en niet als O?", "twee/paar/paren/2", "Een zuurstofmolecuul bestaat uit twee O-atomen.", "Tabel 2.22"),
], [
M("Hoeveel O-atomen zitten er in 3 SO₂?", "6", ["2", "3", "5"], "Drie keer SO₂, elk met 2 O: 3 × 2 = 6"),
W("Een neutraal atoom heeft evenveel elektronen als protonen.", True, "Zo heffen de ladingen elkaar op"),
M("Welke formule hoort bij een verbinding?", "CO", ["C", "O₂", "Cu"], "CO bevat twee atoomsoorten: C en O"),
I("Massagetal van een atoom met 11 protonen en 12 neutronen: ____", "23", "11 + 12 = 23"),
M("Wat doen gasmoleculen nadat ze tegen elkaar botsen?", "Ze gaan weer uit elkaar", ["Ze plakken aan elkaar", "Ze breken in atomen", "Ze stoppen met bewegen"], "Ze blijven niet bij elkaar zoals in de vaste en vloeibare fase"),
W("Een molecuul kun je niet verder opdelen in kleinere deeltjes.", False, "Moleculen bestaan zelf weer uit atomen"),
], [
M("Op een etiket staat Co. Welke stof bedoelen ze?", "Kobalt", ["Koolstofmono-oxide", "Koper", "Koolstof"], "Co met kleine o is één atoomsoort. CO zijn er twee"),
W("Methaan heeft de formule CH₄.", True, "Eén C met vier H"),
W("Ammoniak heeft de formule NH₄.", False, "Ammoniak is NH₃"),
I("Hoeveel H-atomen zitten in één molecuul C₂H₆O? ____", "6", "De index achter H is 6"),
])

toets(96, "2.3", "§2.3 Molecuulmassa stap voor stap", "⚖️", [
M("Stap 1: hoeveel H-atomen zitten in één H₂O?", "2", ["1", "3", "4"], "De index 2 hoort bij H"),
M("Stap 2: welke som geeft de massa van H₂O (H = 1,008 u; O = 16,00 u)?", "2 × 1,008 + 16,00", ["1,008 + 16,00", "2 × (1,008 + 16,00)", "1,008 + 2 × 16,00"], "Twee keer H, één keer O"),
I("Stap 3: reken uit. Eén molecuul H₂O weegt ____ u.", "18,02", "2 × 1,008 + 16,00 = 18,016 ≈ 18,02 u", 0.01),
M("Welke som hoort bij CH₄ (C = 12,01 u; H = 1,008 u)?", "12,01 + 4 × 1,008", ["4 × 12,01 + 1,008", "12,01 + 1,008", "4 × (12,01 + 1,008)"], "De 4 hoort alleen bij H"),
M("Hoeveel weegt één molecuul NH₃ (N = 14,01 u; H = 1,008 u)?", "17,03 u", ["15,02 u", "43,04 u", "45,05 u"], "14,01 + 3 × 1,008 = 17,03 u"),
W("Molecuulmassa = de massa's van alle atomen in het molecuul bij elkaar opgeteld.", True, "Je telt elk atoom mee, dus let op de indexen"),
W("Bij N₂O tel je één N en twee O op.", False, "De index 2 staat achter de N: twee N en één O"),
I("Molecuulmassa van N₂O (N = 14,01 u; O = 16,00 u): ____ u", "44,02", "2 × 14,01 + 16,00 = 44,02 u", 0.01),
M("Sam rekent N₂O uit als 14,01 + 2 × 16,00 = 46,01 u. Van welke stof is dat eigenlijk de massa?", "NO₂", ["N₂O₂", "N₂O", "NO"], "Sam zette de 2 bij de O. Dat is NO₂"),
O("Wat is de molecuulmassa van een stof?", "optel/samen/som/totaal/alle atomen/bij elkaar", "De massa van alle atomen in één molecuul samen.", "Uitgedrukt in u"),
], [
M("In welke eenheid geef je een molecuulmassa?", "u", ["g", "kg", "mg"], "Een molecuul is veel te licht voor gram"),
W("Chloor heeft 35,45 u omdat het een gewogen gemiddelde van isotopen is.", True, "Relatieve atoommassa"),
M("Welke formule hoort bij distikstofmono-oxide?", "N₂O", ["NO₂", "N₂O₂", "2 NO"], "Di = twee N, mono = één O"),
M("Hoeveel atomen tel je in totaal in 2 H₂O?", "6", ["3", "4", "5"], "H₂O + H₂O: twee keer 3 = 6"),
M("Welk teken hoort bij de lading van een proton?", "1+", ["1−", "0", "2+"], "Proton positief, elektron negatief, neutron geen lading"),
W("Elektronen tellen mee in het massagetal.", False, "Massagetal = protonen + neutronen"),
], [
I("Molecuulmassa van O₂ (O = 16,00 u): ____ u", "32,00", "2 × 16,00 = 32,00 u", 0.01),
W("C-14 heeft massagetal 6.", False, "Het massagetal is 14. Het atoomnummer is 6"),
W("Een massagetal van 31,5 bestaat niet.", True, "Je telt hele protonen en neutronen"),
M("Welke naam hoort bij CO?", "Koolstofmono-oxide", ["Koolstofoxide", "Monokoolstofoxide", "Koolstofdioxide"], "Achteraan noem je mono wel"),
])

toets(97, "2.4", "§2.4 Bouw van een atoom: lading en aantallen", "⚛️", [
M("Stap 1: welk deeltje heeft lading 1−?", "Elektron", ["Proton", "Neutron", "Atoomkern"], "Elektronen zijn negatief"),
M("Stap 2: welk deeltje heeft geen lading?", "Neutron", ["Proton", "Elektron", "Isotoop"], "Neutron = neutraal"),
W("Een neutron is positief geladen.", False, "Een neutron heeft geen lading. Het proton is positief"),
W("Atoomkern en proton betekenen hetzelfde.", False, "De kern bevat protonen én neutronen"),
M("Waaruit bestaat de atoomkern?", "Protonen en neutronen", ["Alleen protonen", "Protonen en elektronen", "Neutronen en elektronen"], "Elektronen zitten in de wolk rond de kern"),
I("Een atoom met 6 protonen en 6 neutronen heeft massagetal ____.", "12", "6 + 6 = 12. Elektronen tellen niet mee"),
I("Een neutraal atoom heeft 5 protonen en 6 neutronen. Elektronen: ____", "5", "Elektronen = protonen. Neutronen tellen hier niet mee"),
M("Lithium-7 heeft 3 protonen en 4 neutronen. Hoeveel elektronen draaien eromheen?", "3", ["4", "7", "1"], "Evenveel elektronen als protonen"),
O("Kim zegt: 'Een atoom heeft evenveel elektronen als neutronen.' Verbeter dit kort.", "proton", "Een atoom heeft evenveel elektronen als protonen.", "Plus en min heffen elkaar op"),
W("Een heel atoom heeft samen lading 0.", True, "Evenveel 1+ als 1−"),
], [
M("Waar bevinden de elektronen zich?", "In een wolk rond de kern", ["In de kern", "Tussen de protonen", "Vast aan de neutronen"], "Model van Rutherford"),
I("Als het atoom een voetbalstadion is, is de kern zo groot als een ____.", "mug", "Een mug op de middenstip"),
M("Hoeveel atomen tel je in 4 CO₂?", "12", ["3", "6", "8"], "Vier keer 3 atomen = 12"),
W("Een elektron is zo licht dat je zijn massa afrondt op 0 u.", True, "Daarom telt het niet mee in het massagetal"),
M("Wat zit er in een stuk goud op microniveau?", "Losse goudatomen", ["Goudmoleculen", "Au₂-moleculen", "Kleine goudkristalletjes"], "Metalen bestaan uit losse atomen"),
W("Een proton en een neutron hebben allebei een massa van ongeveer 1 u.", True, "Nagenoeg 1 u"),
], [
M("Welke naam hoort bij SO₂?", "Zwaveldioxide", ["Monozwaveldioxide", "Dizwaveloxide", "Zwavelmono-oxide"], "Vooraan geen mono"),
M("Hoe bewegen de moleculen in ijs?", "Ze trillen op hun plek", ["Ze staan stil", "Ze bewegen langs elkaar", "Ze vliegen rond"], "Vaste fase: trillen"),
W("Mendelejev vond zelf alle atoomsoorten uit zijn tabel.", False, "Hij maakte een overzicht, het periodiek systeem"),
M("Welk symbool hoort bij tin?", "Sn", ["Ti", "Tn", "Zn"], "Sn = tin, Ti = titaan, Zn = zink"),
])

toets(98, "2.4", "§2.4 Neutronen tellen en isotopen", "🧮", [
M("Stap 1: in Al-27 staat 27 voor …", "het massagetal", ["het atoomnummer", "het aantal neutronen", "het aantal elektronen"], "Het getal achter het streepje is het massagetal"),
M("Stap 2: aluminium is nummer 13. Hoeveel protonen heeft Al-27?", "13", ["27", "14", "40"], "Atoomnummer = aantal protonen"),
I("Stap 3: neutronen in Al-27 = 27 − 13 = ____", "14", "Aftrekken, niet optellen: 27 + 13 = 40 is fout"),
M("Welke som geeft het aantal neutronen?", "massagetal − atoomnummer", ["massagetal + atoomnummer", "atoomnummer − massagetal", "massagetal × atoomnummer"], "Massagetal = p + n, dus n = massagetal − p"),
M("Fluor-19 heeft nummer 9. Welke kern klopt?", "9 p en 10 n", ["10 p en 9 n", "9 p en 19 n", "19 p en 9 n"], "19 − 9 = 10 neutronen"),
I("Fosfor-31 heeft nummer 15. Aantal neutronen: ____", "16", "31 − 15 = 16"),
W("Br-79 en Br-81 hebben evenveel protonen.", True, "Allebei broom, nummer 35. Alleen de neutronen verschillen"),
W("O-16 en N-16 zijn isotopen, want ze hebben hetzelfde massagetal.", False, "Isotopen zijn van dezelfde atoomsoort. O en N zijn verschillende soorten"),
O("Wat is het enige verschil tussen Cl-35 en Cl-37?", "neutron", "Cl-37 heeft twee neutronen meer.", "Protonen blijven 17"),
M("Wat hebben alle isotopen van koolstof gemeenschappelijk?", "Het aantal protonen", ["Het aantal neutronen", "Het massagetal", "De massa in u"], "Koolstof heeft altijd 6 protonen"),
], [
M("Welke notatie hoort bij C-14 (atoomnummer 6)?", "¹⁴₆C", ["⁶₁₄C", "C₁₄⁶", "¹⁴C₆"], "Massagetal linksboven, atoomnummer linksonder"),
W("Een atoom met 11 protonen heeft altijd 11 neutronen.", False, "Het aantal neutronen hoeft niet gelijk te zijn aan het aantal protonen"),
M("Hoeveel atomen tel je in 3 NH₃?", "12", ["4", "7", "9"], "Drie keer 4 atomen = 12"),
I("Een atoomsoort: 50% weegt 79 u en 50% weegt 81 u. Gewogen gemiddelde: ____ u", "80", "0,50 × 79 + 0,50 × 81 = 80 u", 0.01),
W("Een atoom als geheel is positief geladen.", False, "Een atoom is neutraal"),
W("Isotopen hebben hetzelfde atoomnummer.", True, "Zelfde protonen, dus zelfde nummer en symbool"),
], [
M("Welke naam past bij PCl₅?", "Fosforpentachloride", ["Monofosforpentachloride", "Pentafosforchloride", "Fosfortetrachloride"], "Eén P zonder mono, vijf Cl = penta"),
M("Natrium en kalium staan in groep 1. Hoe heet die groep?", "Alkalimetalen", ["Aardalkalimetalen", "Halogenen", "Edelgassen"], "Groep 2 = aardalkalimetalen"),
W("Een periode is een rij van het periodiek systeem.", True, "Een groep is een kolom"),
M("Welke stof bestaat uit losse atomen?", "Helium", ["Zuurstof", "Water", "Stikstof"], "Edelgassen bestaan uit losse atomen"),
])

toets(99, "2.4", "§2.4 Atoommodellen en modellen", "🔬", [
M("Wiens atoommodel lijkt op een krentenbol?", "Thomson", ["Dalton", "Rutherford", "Mendelejev"], "De elektronen zijn de krenten"),
M("Welke deeltjes ontdekte Thomson?", "Elektronen", ["De atoomkern", "Neutronen", "Isotopen"], "Daarmee was een atoom deelbaar"),
M("Rutherford beschoot goudfolie. Wat deden bijna alle deeltjes?", "Er recht doorheen gaan", ["Terugkaatsen", "In het goud blijven", "Zelf goud worden"], "Een atoom is vooral lege ruimte"),
M("Welk model is een massief, ondeelbaar bolletje?", "Dalton", ["Thomson", "Rutherford", "Ball-stick"], "Dalton, 1808: de knikker"),
W("Volgens Rutherford is een atoom vooral lege ruimte.", True, "Een kleine kern met een grote wolk"),
W("Thomson ontdekte de atoomkern.", False, "De kern komt van Rutherford. Thomson ontdekte het elektron"),
M("Wie ontdekte volgens het boek de neutronen?", "Een collega van Rutherford", ["Dalton", "Thomson", "Mendelejev"], "Ongeveer 30 jaar na protonen en elektronen"),
W("Een atoommodel is een exacte foto van een echt atoom.", False, "Een model is een versimpeling"),
O("Wat liet het goudfolie-experiment zien dat niet bij de krentenbol paste?", "doorheen/lege ruimte/kern", "De meeste deeltjes gingen er recht doorheen, dus is een atoom vooral lege ruimte.", "Daarom kwam Rutherford met de kern"),
M("In welk model raken de getekende atomen elkaar?", "Space-filling model", ["Ball-stickmodel", "Model van Dalton", "Krentenbolmodel"], "Bij ball-stick zitten er stokjes tussen"),
], [
I("Thomson presenteerde zijn atoommodel in het jaar ____.", "1904", "Bijna 100 jaar na Dalton", 0),
W("Met het ball-stickmodel zie je goed welke atomen aan elkaar vastzitten.", True, "Handig voor grote moleculen zoals glucose"),
M("Hoeveel atomen tel je in 2 C₂H₆O?", "18", ["9", "11", "16"], "Eén molecuul heeft 2 + 6 + 1 = 9 atomen, twee keer = 18"),
I("Na-23 heeft nummer 11. Aantal neutronen: ____", "12", "23 − 11 = 12"),
M("Welke naam hoort bij N₂O₄?", "Distikstoftetraoxide", ["Stikstoftetraoxide", "Tetrastikstofdioxide", "Distikstofdioxide"], "Di bij N, tetra bij O"),
W("In een vloeistof bewegen de moleculen vrij langs elkaar.", True, "Ze zitten wel nog tegen elkaar aan"),
], [
M("Welke van deze vier stoffen is een verbinding?", "Water", ["Zuurstof", "IJzer", "Neon"], "Water, H₂O, heeft twee atoomsoorten"),
I("Een molecuul van de stof broom bestaat uit ____ atomen.", "2|twee", "Br₂"),
W("Isotopen hebben een verschillend aantal protonen.", False, "Ze verschillen in neutronen"),
M("Hoe heet de overgang van vast direct naar gas?", "Sublimeren", ["Condenseren", "Rijpen", "Verdampen"], "Rijpen is gas → vast"),
])

toets(100, "2.1", "§2.1/§2.2 Moleculen bewegen, micro en macro", "🌫️", [
M("Een blok ijzer ligt stil op tafel. Wat doen de deeltjes erin?", "Ze trillen op hun plek", ["Ze staan helemaal stil", "Ze bewegen vrij langs elkaar", "Ze vliegen ver uit elkaar"], "Ook in een vaste stof staan moleculen nooit stil"),
W("In een ijsklontje bewegen de moleculen niet.", False, "Ze trillen op hun plek"),
W("Gasmoleculen botsen zo nu en dan tegen elkaar.", True, "Zo staat het in het boek, maar ze blijven niet bij elkaar"),
M("Wat doen gasmoleculen na een botsing?", "Ze gaan weer uit elkaar", ["Ze blijven aan elkaar", "Ze worden een vloeistof", "Ze stoppen met bewegen"], "In de gasfase blijven moleculen niet bij elkaar"),
M("Waarom kun je een gas meestal niet zien?", "De moleculen zitten ver uit elkaar", ["Gasmoleculen zijn doorzichtig", "Een gas heeft geen moleculen", "Gasmoleculen bewegen niet"], "Je hebt heel veel moleculen dicht bij elkaar nodig om iets te zien"),
M("Vast koolstofdioxide wordt direct gas. Hoe heet die overgang?", "Sublimeren", ["Condenseren", "Verdampen", "Rijpen"], "Vast → gas = sublimeren"),
W("Elke stof, ook goud en neon, is opgebouwd uit moleculen.", False, "Metalen en edelgassen bestaan uit losse atomen"),
M("Je lost suiker op in thee. Welke zin beschrijft het microniveau?", "Suikermoleculen verspreiden zich", ["De thee smaakt nu zoet", "De suikerklont wordt kleiner", "Het water blijft helder"], "Moleculen zie je niet: dat is micro. Smaak en zien zijn macro"),
O("Wat doen de moleculen als ijs smelt?", "langs/vrij", "Ze gaan langs elkaar bewegen.", "Het molecuul zelf blijft H₂O"),
I("In een gas bewegen de moleculen met grote ____ en afstand van elkaar.", "snelheid", "Daarom verspreidt een gas zich"),
], [
M("Waaruit bestaan metalen?", "Losse atomen", ["Moleculen", "Mengsels van moleculen", "Paren van atomen"], "Gestapelde losse atomen"),
W("Water is een zuivere stof: alle watermoleculen zijn gelijk.", True, "Eén soort molecuul = zuivere stof"),
M("Wat is het kleinste deeltje van de stof water dat nog water is?", "Een watermolecuul", ["Een waterstofatoom", "Een zuurstofatoom", "Een waterdruppel"], "Losse atomen zijn geen water meer"),
I("Hoeveel atomen tel je in 3 CH₄? ____", "15", "Drie keer 5 atomen = 15"),
M("In welk model zitten stokjes tussen de atomen?", "Ball-stickmodel", ["Space-filling model", "Krentenbolmodel", "Model van Dalton"], "Ball = bolletje, stick = stokje"),
W("Voor grote moleculen zoals glucose is het space-filling model het handigst.", False, "Dan zie je niet welke atomen verbonden zijn: ball-stick is handiger"),
], [
M("Welke formule heeft methaan?", "CH₄", ["C₄H", "CH₃", "C₂H₄"], "Eén C met vier H"),
I("Een neutraal zuurstofatoom (nummer 8) heeft ____ elektronen.", "8", "Elektronen = protonen = atoomnummer"),
W("Het smeltpunt van een zuivere stof hangt niet af van de hoeveelheid.", True, "1 g en 1 kg smelten bij dezelfde temperatuur"),
M("Welke stof is ontleedbaar?", "Ammoniak", ["Stikstof", "Waterstof", "IJzer"], "Ammoniak, NH₃, heeft twee atoomsoorten"),
])

toets(101, "mix", "Gemengd H2 + herhaling H1", "🔀", [
I("Hoeveel H-atomen zitten er in 4 CH₄? ____", "16", "Vier keer 4 H = 16"),
M("Welke formule hoort bij zwaveldioxide?", "SO₂", ["S₂O", "SiO₂", "SO₃"], "Eén S, twee O"),
W("CO₂ heet monokoolstofdioxide.", False, "Vooraan geen mono: koolstofdioxide"),
M("Een neutraal atoom heeft 12 protonen en 12 neutronen. Hoeveel elektronen?", "12", ["24", "0", "6"], "Elektronen = protonen"),
M("Cu-63 heeft nummer 29. Hoeveel neutronen heeft het?", "34", ["29", "63", "92"], "63 − 29 = 34. 92 krijg je als je optelt"),
W("Metalen zoals koper bestaan uit kopermoleculen.", False, "Metalen bestaan uit losse atomen"),
M("Hoeveel moleculen waterstof staan er in 2 H₂?", "2", ["4", "1", "3"], "De coëfficiënt telt moleculen. Atomen zijn er 4"),
I("Molecuulmassa van HCl (H = 1,008 u; Cl = 35,45 u): ____ u", "36,46", "1,008 + 35,45 = 36,458 ≈ 36,46 u", 0.01),
M("Wiens model heeft een kleine kern met een wolk van elektronen?", "Rutherford", ["Thomson", "Dalton", "Mendelejev"], "1911"),
O("Leg uit wat isotopen van zuurstof zijn.", "neutron", "Een atoom van dezelfde soort met een ander aantal neutronen.", "Zelfde protonen"),
], [
I("Vloeibare zuurstof kookt bij −183 °C. Dat is ____ K.", "90", "−183 + 273 = 90 K"),
M("Welke temperatuur is het laagst?", "20 K", ["−250 °C", "−200 °C", "100 K"], "20 K = −253 °C. −250 °C = 23 K, 100 K = −173 °C"),
W("Thee is een oplossing, dus thee moet kleurloos zijn.", False, "Een oplossing is helder, maar kan gekleurd zijn"),
M("Uit een schoorsteen komt rook. Wat voor mengsel is dat?", "Vaste deeltjes in een gas", ["Druppeltjes vloeistof in een gas", "Een vloeistof in een vloeistof", "Een vaste stof in een vloeistof"], "Druppels in een gas is nevel"),
W("Tijdens het koken van een zuivere stof blijft de temperatuur gelijk.", True, "Kookpunt: de temperatuur blijft constant"),
M("IJzer heeft een dichtheid van 7,9 g/cm³. Hoeveel weegt 2,0 cm³ ijzer?", "15,8 g", ["3,95 g", "9,9 g", "0,25 g"], "m = ρ × V = 7,9 × 2,0 = 15,8 g"),
], [
W("Een suspensie is een troebel mengsel van een vaste stof in een vloeistof.", True, "Twee vloeistoffen is een emulsie"),
M("Bij welke groep horen de halogenen?", "17", ["1", "2", "18"], "18 = edelgassen"),
W("Een kleine en een grote hoeveelheid van dezelfde stof hebben dezelfde dichtheid.", True, "Dichtheid hangt niet af van de hoeveelheid"),
M("Hoe noteer je vijf moleculen zuurstof?", "5 O₂", ["O₁₀", "5 O", "O₅"], "Coëfficiënt 5 vóór de stof O₂"),
])

toets(102, "mix", "Eindtoets H2: alles door elkaar (2)", "🏁", [
M("Wat telt de coëfficiënt in 6 H₂O?", "Zes watermoleculen", ["Zes waterstofatomen", "Zes atomen in totaal", "Zes zuurstofatomen"], "Hele moleculen. Waterstofatomen zijn er 12"),
I("Hoeveel O-atomen zitten er in 3 CO₂? ____", "6", "Drie keer 2 O = 6"),
M("Welke naam hoort bij NCl₃?", "Stikstoftrichloride", ["Monostikstoftrichloride", "Tristikstofchloride", "Stikstofchloride"], "Vooraan geen mono, drie Cl = tri"),
M("Welke formule hoort bij difosforpentaoxide?", "P₂O₅", ["P₅O₂", "PO₅", "P₂O₄"], "Di = twee P, penta = vijf O"),
W("Bij de tweede atoomsoort zeg je 'mono' wel, zoals in koolstofmono-oxide.", True, "Alleen vooraan laat je mono weg"),
M("Zwavel-32 heeft nummer 16. Welke kern hoort erbij?", "16 p en 16 n", ["16 p en 32 n", "32 p en 16 n", "8 p en 8 n"], "32 − 16 = 16 neutronen"),
W("Een neutron heeft lading 1−.", False, "Een neutron heeft geen lading. Het elektron is 1−"),
I("Molecuulmassa van SO₂ (S = 32,06 u; O = 16,00 u): ____ u", "64,06", "32,06 + 2 × 16,00 = 64,06 u", 0.01),
M("Een neutraal atoom heeft 17 protonen en 18 neutronen. Hoeveel elektronen?", "17", ["18", "35", "1"], "Elektronen = protonen"),
O("Lisa telt bij Na-23 ook de 11 elektronen mee. Waarom is dat fout?", "0 u/nul/licht/afgerond/alleen/protonen en neutronen", "Een elektron heeft een massa van afgerond 0 u.", "Massagetal = protonen + neutronen in de kern"),
], [
M("Welke ontdekking deed Rutherford met de goudfolie?", "De atoomkern", ["Het elektron", "Het neutron", "Het periodiek systeem"], "Het goudfolie-experiment, 1911"),
W("Moleculen in een vloeistof zitten tegen elkaar aan maar bewegen langs elkaar.", True, "Daarom is een vloeistof vervormbaar"),
M("Welke van deze stoffen heeft geen moleculen?", "Argon", ["Chloor", "Methaan", "Fluor"], "Argon is een edelgas"),
I("Massagetal van een atoom met 26 protonen en 30 neutronen: ____", "56", "26 + 30 = 56"),
M("Hoe heet groep 2?", "Aardalkalimetalen", ["Alkalimetalen", "Halogenen", "Edelgassen"], "Groep 1 = alkalimetalen"),
W("In een vaste stof staan de moleculen stil.", False, "Ze trillen op hun plek"),
], [
M("Een oude thermometer bevat kwik. Welk symbool is dat?", "Hg", ["K", "Kw", "Ag"], "Ag is zilver, K is kalium"),
W("Groep 17 is een rij van het periodiek systeem.", False, "Een groep is een kolom, een periode is een rij"),
W("Een molecuul bestaat uit atomen.", True, "Atomen zijn de bouwstenen van moleculen"),
M("Welk model gebruik je het liefst voor glucose, met veel atomen?", "Ball-stickmodel", ["Space-filling model", "Krentenbolmodel", "Model van Dalton"], "Dan zie je welke atomen verbonden zijn"),
])


def main():
    paden = {nr: os.path.join(B.ROOT, f"examen_h2_{nr}.js") for nr in T}
    assert not any(os.path.exists(p) for p in paden.values()), "toets bestaat al — nooit overschrijven"
    for nr, (par, titel, icoon, vr) in T.items():
        soort = [v["type"] for v in vr]
        assert [soort.count(s) for s in ("mc", "waaronwaar", "invul", "open")] == [10, 6, 3, 1], (nr, [soort.count(s) for s in ("mc", "waaronwaar", "invul", "open")])
        assert sum(v.get("antwoord") is False for v in vr if v["type"] == "waaronwaar") == 3, (nr, "3 onwaar")
        vr = B.plaats([dict(v) for v in vr], random.Random(f"sch_h2_zwakte_20261128_{nr}"))
        ex = {"id": f"ex-h3-sch-h2-{nr}", "titel": f"Toets {nr} — {titel}", "vak": "Scheikunde · HAVO 3 (H2)", "hoofdstuk": 2,
              "paragraaf": par, "icoon": icoon, "duurMin": 25,
              "vragen": [{"id": f"sch-h2-{nr}_v{i}", **v} for i, v in enumerate(vr, 1)]}
        if "--dry" in os.sys.argv:
            print(nr, "ok, langste %d/%d" % B.langste_aandeel(vr)); continue
        with open(paden[nr], "x", encoding="utf-8") as f:
            f.write("/* Examen conform DURU ENGINE_SPEC (HAVO 3 Scheikunde H2) — gegenereerd door tools/gen_scheikunde_h2_zwakte_93_102.py */\n")
            f.write("DURU.registerExamen(" + json.dumps(ex, ensure_ascii=False, indent=2) + ");\n")
        print(nr, "langste %d/%d" % B.langste_aandeel(vr))


if __name__ == "__main__":
    main()
