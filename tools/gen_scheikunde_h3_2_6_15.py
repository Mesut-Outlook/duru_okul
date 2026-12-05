#!/usr/bin/env python3
"""Scheikunde H3 §3.2 Reactievergelijkingen: 10 toetsen ex-h3-sch-h3-6…15 (2026-12-05, op verzoek).
Bron: Chemie Overal HAVO 3 H3 §3.2 (inbox/2026-2027/scheikunde/scheikunde_h03_chemische-reacties.ocr.txt):
reactieschema + toestandsaanduidingen (s)(l)(g)(aq), schema ↔ vergelijking, coëfficiënten, kloppend maken
per atoomsoort (voorbeeld 2 propaan), geen breuken (voorbeeld 3 ethaan), tips, opstellen (voorbeeld 4 ammoniak),
opgaven 16–26. Duru's fouten in h3-2 (schema ≠ kloppend, coëfficiënt 1, ammoniak-vergelijking, (aq)) +
H2-zwakte coëfficiënt × index (uitschrijven) komen in elke toets terug.
Per toets 20 vragen: 10 mc / 6 w-o (3 onwaar) / 3 invul (nooit een formule) / 1 korte open. Formules Unicode.
Schrijft met mode 'x': bestaande toets wordt nooit overschreven.
"""
import importlib.util, json, os, random

_s = importlib.util.spec_from_file_location("basis", os.path.join(os.path.dirname(os.path.abspath(__file__)), "gen_scheikunde_basis.py"))
B = importlib.util.module_from_spec(_s); _s.loader.exec_module(B)
M, W, I, O = B.M, B.W, B.I, B.O
T = {}


def toets(nr, titel, icoon, vragen):
    assert len(vragen) == 20, (nr, len(vragen))
    T[nr] = (titel, icoon, vragen)


toets(6, "§3.2 Het reactieschema", "📝", [
M("Hoe heten de stoffen die links van de pijl staan?", "De beginstoffen", ["De reactieproducten", "De coëfficiënten", "De toestandsaanduidingen alleen"], "Vóór de pijl beginstoffen, na de pijl reactieproducten"),
M("Wat staat er in een reactieschema na de pijl?", "De reactieproducten", ["De beginstoffen", "Alleen de vaste stoffen", "De energie die nodig is"], "Na de pijl staan de stoffen die ontstaan"),
M("Wat betekent (l) achter een stofnaam?", "Vloeibaar", ["Opgelost in water", "Gasvormig", "Vast"], "(l) = vloeibaar"),
M("Wat betekent (s) achter een stofnaam?", "Vast", ["Vloeibaar", "Gasvormig", "Opgelost"], "(s) = vast"),
M("Suiker lost op in thee. Welke afkorting zet je achter de suiker?", "(aq)", ["(l)", "(s)", "(g)"], "aq komt van het Latijnse aqua = water"),
M("Koolstof reageert met zuurstof tot koolstofdioxide. Welk reactieschema is goed?", "koolstof (s) + zuurstof (g) → koolstofdioxide (g)", ["koolstofdioxide (g) → koolstof (s) + zuurstof (g)", "koolstof (g) + zuurstof (s) → koolstofdioxide (l)", "koolstof + zuurstof + koolstofdioxide (g)"], "Beginstoffen vóór de pijl, elk met fase"),
M("Bij sterke verhitting van keukenzout ontstaan vast natrium en chloorgas. Wat staat er na de pijl?", "natrium (s) + chloor (g)", ["keukenzout (s)", "natrium (g) + chloor (s)", "keukenzout (s) + natrium (s)"], "Natrium en chloor ontstaan, dus die staan na de pijl"),
M("Gasvormig zwaveltrioxide en water vormen samen een zwavelzuuroplossing. Hoe schrijf je het reactieproduct?", "zwavelzuur (aq)", ["zwavelzuur (l)", "zwavelzuur (g)", "zwaveltrioxide (aq)"], "Een oplossing in water krijgt (aq)"),
M("Hoe schrijf je het verdampen van water als schema?", "water (l) → water (g)", ["water (g) → water (l)", "water (s) → water (l)", "water (aq) → water (s)"], "Verdampen: vloeistof naar gas"),
M("Wat bedoelt een scheikundige met ‘opgelost’ als er verder niets bij staat?", "Opgelost in water", ["Opgelost in alcohol", "Gesmolten door warmte", "Verdwenen uit het mengsel"], "Opgelost betekent bij scheikunde altijd opgelost in water"),
W("Een stof met (aq) erachter is opgelost in water.", True, "aq = aqua = water"),
W("In een reactieschema staan de beginstoffen na de pijl.", False, "De beginstoffen staan vóór de pijl"),
W("De afkorting (g) betekent gasvormig.", True, "(g) = gas"),
W("In een reactieschema staan altijd coëfficiënten.", False, "Een schema heeft namen en fasen, nog geen coëfficiënten"),
W("Achter elke stof in een reactieschema staat de fase van die stof.", True, "Elke stof krijgt een toestandsaanduiding"),
W("De afkorting (l) betekent opgelost in water.", False, "(l) = vloeibaar, (aq) = opgelost"),
I("Hoeveel toestandsaanduidingen moet je kennen? ____", "4", "(s), (l), (g) en (aq)", 0),
I("Aceton (l) + zuurstof (g) → koolstofdioxide (g) + water (l). Hoeveel reactieproducten zijn er? ____", "2", "Koolstofdioxide en water staan na de pijl", 0),
I("Aceton (l) + zuurstof (g) → koolstofdioxide (g) + water (l). Hoeveel beginstoffen zijn er? ____", "2", "Aceton en zuurstof staan vóór de pijl", 0),
O("Wat geef je aan in een reactieschema?", "beginstof/reactieproduct/fase/toestand", "De beginstoffen en reactieproducten met hun fase.", "Opgave 16"),
])

toets(7, "§3.2 Schema of vergelijking? Coëfficiënt en index", "⚖️", [
M("Waarin verschilt een reactievergelijking van een reactieschema?", "Een vergelijking heeft formules en is kloppend", ["Een schema heeft geen pijl", "Een vergelijking heeft geen fasen", "Er is geen enkel verschil"], "Schema: namen. Vergelijking: formules + coëfficiënten, kloppend"),
M("Hoe heten de getallen die je vóór een formule zet?", "Coëfficiënten", ["Indexen", "Toestandsaanduidingen", "Massagetallen"], "Een coëfficiënt staat vóór de formule"),
M("Wat telt de coëfficiënt in 3 H₂O?", "Hoeveel moleculen H₂O er zijn", ["Hoeveel H-atomen in één molecuul zitten", "Hoeveel O-atomen er in totaal zijn", "De fase van het water"], "De 3 zegt: drie moleculen water"),
M("Wat telt het kleine getal (index) 2 in H₂O?", "Twee H-atomen in één molecuul", ["Twee moleculen water", "Twee O-atomen per molecuul", "Twee keer zoveel water"], "De index hoort bij het atoom ervoor"),
M("Schrijf 2 H₂O uit.", "H₂O + H₂O", ["H₄O₂ als één molecuul", "H₂O₂", "2 H + 2 O"], "Twee moleculen water naast elkaar"),
M("Hoeveel H-atomen zitten er in 2 H₂O?", "4", ["2", "3", "6"], "H₂O + H₂O: 2 + 2 = 4"),
M("Waarom schrijf je de coëfficiënt 1 niet op?", "Eén molecuul is vanzelfsprekend als er niets staat", ["Eén molecuul telt niet mee", "Een 1 maakt de vergelijking onkloppend", "Het is een breuk"], "Geen getal betekent één molecuul"),
M("Welke van deze is een reactievergelijking (geen schema)?", "2 H₂ (g) + O₂ (g) → 2 H₂O (l)", ["waterstof (g) + zuurstof (g) → water (l)", "H₂ (g) + O₂ (g) → H₂O (l)", "water (l) → water (g)"], "Formules én kloppend = vergelijking"),
M("Hoeveel O-atomen zitten er in 5 O₂?", "10", ["5", "7", "2"], "O₂ heeft 2 O-atomen. Vijf keer 2 = 10"),
M("Wat mag je NIET doen bij het kloppend maken?", "Een index in een formule veranderen", ["Een coëfficiënt vóór een formule zetten", "Atomen links en rechts tellen", "Beginnen met de eerste atoomsoort"], "Formules blijven zoals ze zijn, alleen coëfficiënten erbij"),
W("Ook in een reactieschema staan al kloppende coëfficiënten.", False, "Alleen de reactievergelijking is kloppend gemaakt"),
W("In een kloppende vergelijking staan van elke atoomsoort evenveel atomen vóór als na de pijl.", True, "Dat is precies wat kloppend betekent"),
W("Je mag van H₂O ook H₂O₂ maken om de O-atomen kloppend te krijgen.", False, "H₂O₂ is een andere stof. Formules nooit veranderen"),
W("In 3 CO₂ zitten 3 C-atomen.", True, "Drie moleculen, elk met één C-atoom"),
W("In 2 NH₃ zitten 3 H-atomen.", False, "NH₃ + NH₃: 3 + 3 = 6 H-atomen"),
W("Een reactievergelijking gebruikt formules in plaats van stofnamen.", True, "Zo begrijpen ook mensen die geen Nederlands spreken het"),
I("Hoeveel H-atomen zitten er in 4 H₂O? ____", "8", "Vier moleculen, elk 2 H = 8", 0),
I("Hoeveel atomen zitten er in totaal in 2 CO₂? ____", "6", "CO₂ heeft 3 atomen. Twee keer 3 = 6", 0),
I("Tel de O-atomen in 3 SO₂: ____", "6", "Drie moleculen, elk 2 O = 6", 0),
O("Waarom mag je bij het kloppend maken een formule niet veranderen?", "andere stof", "Dan krijg je een andere stof.", "Je mag alleen coëfficiënten vóór de formule zetten"),
])

toets(8, "§3.2 Atomen tellen voor en na de pijl", "🔢", [
M("CH₄ + 2 O₂ → CO₂ + 2 H₂O. Hoeveel O-atomen staan er vóór de pijl?", "4", ["2", "3", "6"], "2 O₂ = O₂ + O₂ = 4 O-atomen"),
M("CH₄ + 2 O₂ → CO₂ + 2 H₂O. Hoeveel O-atomen staan er na de pijl?", "4", ["3", "2", "5"], "CO₂ heeft 2, 2 H₂O heeft 2: samen 4"),
M("CH₄ + 2 O₂ → CO₂ + 2 H₂O. Hoeveel H-atomen staan er na de pijl?", "4", ["2", "6", "8"], "2 H₂O = 2 × 2 = 4 H"),
M("N₂ + 3 H₂ → 2 NH₃. Hoeveel H-atomen staan er na de pijl?", "6", ["3", "5", "2"], "2 NH₃ = 2 × 3 = 6"),
M("C₃H₈ + 5 O₂ → 3 CO₂ + 4 H₂O. Hoeveel O-atomen staan er na de pijl?", "10", ["7", "5", "8"], "3 × 2 = 6 uit CO₂, plus 4 uit H₂O = 10"),
M("C₃H₈ + 5 O₂ → 3 CO₂ + 4 H₂O. Hoeveel H-atomen staan er na de pijl?", "8", ["4", "2", "6"], "4 H₂O = 4 × 2 = 8"),
M("Is N₂ + H₂ → NH₃ kloppend?", "Nee, de N en de H kloppen allebei niet", ["Ja, alles klopt", "Nee, alleen de N klopt niet", "Nee, alleen de H klopt niet"], "Voor: 2 N, 2 H. Na: 1 N, 3 H"),
M("Is 2 H₂ + O₂ → 2 H₂O kloppend?", "Ja, 4 H en 2 O aan beide kanten", ["Nee, de H klopt niet", "Nee, de O klopt niet", "Nee, er staat een 2 te veel"], "Voor: 4 H, 2 O. Na: 4 H, 2 O"),
M("Hoeveel atomen zijn er in totaal vóór de pijl in N₂ + 3 H₂ → 2 NH₃?", "8", ["5", "4", "6"], "2 N + 6 H = 8 atomen"),
M("Welke vergelijking is NIET kloppend?", "CH₄ + O₂ → CO₂ + 2 H₂O", ["CH₄ + 2 O₂ → CO₂ + 2 H₂O", "2 H₂ + O₂ → 2 H₂O", "N₂ + 3 H₂ → 2 NH₃"], "Voor 2 O, na 4 O: niet kloppend"),
W("In 2 C₂H₆ zitten 12 H-atomen.", True, "Twee keer 6 = 12"),
W("C + O₂ → CO₂ is kloppend.", True, "1 C en 2 O aan beide kanten"),
W("In 4 H₂O zitten 4 H-atomen.", False, "4 × 2 = 8 H-atomen"),
W("S + O₂ → SO₂ is niet kloppend.", False, "1 S en 2 O aan beide kanten: wel kloppend"),
W("Bij een reactie gaan atomen verloren.", False, "Atomen verdwijnen niet, ze worden anders gerangschikt"),
W("In 3 O₂ zitten 6 O-atomen.", True, "3 × 2 = 6"),
I("2 C₂H₆ + 7 O₂ → 4 CO₂ + 6 H₂O. Hoeveel O-atomen staan er vóór de pijl? ____", "14", "7 × 2 = 14", 0),
I("2 C₂H₆ + 7 O₂ → 4 CO₂ + 6 H₂O. Hoeveel C-atomen staan er na de pijl? ____", "4", "4 CO₂ = 4 C-atomen", 0),
I("C₂H₆O + 3 O₂ → 2 CO₂ + 3 H₂O. Hoeveel O-atomen staan er na de pijl? ____", "7", "2 × 2 + 3 × 1 = 7", 0),
O("Hoe controleer je of een reactievergelijking kloppend is?", "tel/atoomsoort/evenveel", "Je telt van elke atoomsoort de atomen voor en na de pijl.", "Controle uit voorbeeld 2"),
])

toets(9, "§3.2 Kloppend maken: eerste stappen", "🧮", [
M("Maak kloppend: N₂ + 3 H₂ → … NH₃", "2", ["1", "3", "6"], "2 N voor de pijl, dus 2 NH₃"),
M("Maak kloppend: … H₂ + O₂ → 2 H₂O", "2", ["1", "4", "3"], "Na de pijl 4 H, dus 2 H₂"),
M("Maak kloppend: 2 K + F₂ → … KF", "2", ["1", "4", "3"], "2 K en 2 F: 2 KF"),
M("Maak kloppend: H₂ + Cl₂ → … HCl", "2", ["1", "3", "4"], "2 H en 2 Cl: 2 HCl"),
M("Maak kloppend: 2 CO + O₂ → … CO₂", "2", ["1", "3", "4"], "2 C voor de pijl, dus 2 CO₂"),
M("Welke vergelijking voor de vorming van ammoniak is kloppend?", "N₂ + 3 H₂ → 2 NH₃", ["N₂ + H₂ → NH₃", "N + 3 H → NH₃", "N₂ + 3 H₂ → NH₃"], "2 N en 6 H aan beide kanten"),
M("Waar begin je als je niet weet waar je moet beginnen?", "Bij de eerste atoomsoort uit de eerste formule", ["Bij de laatste formule na de pijl", "Bij de zuurstof", "Bij de grootste coëfficiënt"], "Zo staat het in de werkwijze van voorbeeld 2"),
M("Na de pijl staan 2 N-atomen, ervoor 1 (in NO). Wat doe je?", "Een 2 zetten vóór NO", ["NO veranderen in N₂O", "Een kleine 2 achter de N zetten", "Een N na de pijl weghalen"], "Alleen een coëfficiënt vóór de hele formule"),
M("Maak kloppend: 2 NO₂ → N₂ + … O₂", "2", ["1", "4", "3"], "Voor: 4 O. Na: 2 O₂ = 4 O"),
M("Maak kloppend: 2 H₂O₂ → 2 H₂O + … O₂", "1 (niets schrijven)", ["2", "3", "4"], "Voor 4 O, na 2 + 2 = 4 O. Coëfficiënt 1 schrijf je niet"),
W("Bij N₂ + H₂ → NH₃ zet je eerst een 2 vóór NH₃.", True, "De N klopt dan: 2 links en 2 rechts"),
W("Bij het kloppend maken mag je de kleine getallen in een formule veranderen.", False, "Alleen coëfficiënten mogen erbij"),
W("2 K + F₂ → 2 KF is kloppend.", True, "2 K en 2 F aan beide kanten"),
W("H₂ + Cl₂ → HCl is kloppend.", False, "Na de pijl maar 1 H en 1 Cl: zet een 2 voor HCl"),
W("Een coëfficiënt geldt voor de hele formule erachter.", True, "2 H₂O = twee hele moleculen water"),
W("Na het plaatsen van een coëfficiënt hoef je de andere atomen niet meer te tellen.", False, "Neem de geplaatste coëfficiënten meteen mee bij de volgende atoomsoort"),
I("Maak kloppend: 2 H₂O → 2 H₂ + … O₂. Coëfficiënt: ____", "1", "2 O voor de pijl, 1 O₂ = 2 O", 0),
I("Maak kloppend: S + … O₂ → SO₂. Coëfficiënt: ____", "1", "2 O na de pijl, O₂ heeft er 2", 0),
I("Maak kloppend: 2 SO₂ + O₂ → … SO₃. Coëfficiënt: ____", "2", "2 S voor de pijl, dus 2 SO₃", 0),
O("Wat mag je wél veranderen als een vergelijking niet klopt?", "coëfficiënt/getal voor", "Alleen de coëfficiënten vóór de formules.", "Formules blijven gelijk"),
])

toets(10, "§3.2 Kloppend maken: verbranden", "🔥", [
M("CH₄ + O₂ → CO₂ + … H₂O. Welke coëfficiënt maakt de H kloppend?", "2", ["4", "1", "3"], "4 H voor de pijl, H₂O heeft 2 H"),
M("CH₄ + … O₂ → CO₂ + 2 H₂O. Welke coëfficiënt voor O₂?", "2", ["3", "4", "1"], "Na de pijl 2 + 2 = 4 O, dus 2 O₂"),
M("C₃H₈ + O₂ → … CO₂ + H₂O. Welke coëfficiënt maakt de C kloppend?", "3", ["1", "8", "2"], "3 C-atomen in C₃H₈"),
M("C₃H₈ + O₂ → 3 CO₂ + … H₂O. Welke coëfficiënt maakt de H kloppend?", "4", ["8", "2", "3"], "8 H voor de pijl: 4 H₂O"),
M("C₃H₈ + … O₂ → 3 CO₂ + 4 H₂O. Welke coëfficiënt voor O₂?", "5", ["10", "7", "4"], "6 + 4 = 10 O na de pijl, 5 O₂"),
M("Welke vergelijking voor de verbranding van methaan is kloppend?", "CH₄ + 2 O₂ → CO₂ + 2 H₂O", ["CH₄ + O₂ → CO₂ + H₂O", "CH₄ + 2 O₂ → CO₂ + H₂O", "CH₄ + O₂ → CO₂ + 2 H₂O"], "1 C, 4 H, 4 O aan beide kanten"),
M("Welke atoomsoort maak je bij een verbranding meestal als laatste kloppend?", "O, want die zit in drie molecuulsoorten", ["C, want die staat vooraan", "H, want die zit in water", "Maakt niet uit"], "Bewaar een atoomsoort die in 3 of meer stoffen zit voor het laatst"),
M("Alcohol: C₂H₆O + … O₂ → 2 CO₂ + 3 H₂O. Welke coëfficiënt voor O₂?", "3", ["7", "2", "6"], "Na: 4 + 3 = 7 O. Voor al 1 O in alcohol, dus nog 6 = 3 O₂"),
M("Wat ontstaat er bij de volledige verbranding van methaan?", "Koolstofdioxide en water", ["Koolstof en waterstof", "Alleen water", "Koolstofmono-oxide en zuurstof"], "CH₄ + O₂ → CO₂ + H₂O"),
M("Glucose: C₆H₁₂O₆ + 6 O₂ → 6 CO₂ + … H₂O. Welke coëfficiënt voor H₂O?", "6", ["12", "3", "1"], "12 H voor de pijl: 6 H₂O"),
W("C₃H₈ + 5 O₂ → 3 CO₂ + 4 H₂O is kloppend.", True, "3 C, 8 H, 10 O aan beide kanten"),
W("Bij een verbranding is zuurstof een van de beginstoffen.", True, "Verbranden = reageren met zuurstof"),
W("CH₄ + 2 O₂ → CO₂ + H₂O is kloppend.", False, "Na de pijl maar 2 H en 3 O"),
W("Bij propaan maak je eerst de O kloppend.", False, "Eerst C, dan H, de O als laatste"),
W("Bij de O tel je de coëfficiënten die al bij CO₂ en H₂O staan mee.", True, "Neem geplaatste coëfficiënten meteen mee"),
W("Na de pijl in 3 CO₂ + 4 H₂O staan 7 O-atomen.", False, "3 × 2 + 4 × 1 = 10"),
I("Butaan: 2 C₄H₁₀ + 13 O₂ → … CO₂ + 10 H₂O. Coëfficiënt voor CO₂: ____", "8", "2 × 4 = 8 C-atomen", 0),
I("Butaan: 2 C₄H₁₀ + 13 O₂ → 8 CO₂ + … H₂O. Coëfficiënt voor H₂O: ____", "10", "2 × 10 = 20 H, dus 10 H₂O", 0),
I("Glucose: C₆H₁₂O₆ + … O₂ → 6 CO₂ + 6 H₂O. Coëfficiënt voor O₂: ____", "6", "Na: 12 + 6 = 18 O. Voor al 6 in glucose, nog 12 = 6 O₂", 0),
O("Waarom maak je bij een verbranding de O als laatste kloppend?", "drie/meer/meeste stoffen", "O zit in de meeste stoffen.", "O zit in O₂, CO₂ en H₂O"),
])

toets(11, "§3.2 Geen breuken!", "✂️", [
M("Mag er een breuk in een uiteindelijke reactievergelijking staan?", "Nee, halve moleculen bestaan niet", ["Ja, als de rest van de vergelijking klopt", "Alleen bij gassen", "Alleen voor O₂"], "De kleinste hoeveelheid is een heel molecuul"),
M("Mag je tussendoor een breuk als coëfficiënt gebruiken?", "Ja, maar op het eind moet hij weg", ["Nee, nooit", "Ja, en hij mag blijven staan", "Alleen bij waterstof"], "Tussendoor mag, aan het eind niet"),
M("H₂ + ½ O₂ → H₂O. Hoe werk je de breuk weg?", "Alle coëfficiënten keer 2", ["Alleen de ½ met 2 vermenigvuldigen", "De ½ weglaten", "H₂O veranderen in H₂O₂"], "Ook de enen moet je verdubbelen"),
M("H₂ + ½ O₂ → H₂O. Wat wordt de kloppende vergelijking?", "2 H₂ + O₂ → 2 H₂O", ["H₂ + O₂ → H₂O", "2 H₂ + O₂ → H₂O", "H₂ + O₂ → 2 H₂O"], "Alles × 2"),
M("C₂H₆ + O₂ → 2 CO₂ + 3 H₂O. Hoeveel O-atomen staan er na de pijl?", "7", ["5", "6", "10"], "2 × 2 + 3 × 1 = 7"),
M("C₂H₆ + … O₂ → 2 CO₂ + 3 H₂O. Welke coëfficiënt hoort er tussendoor voor O₂?", "3½", ["7", "3", "2½"], "7 O-atomen nodig, O₂ heeft er 2: 3½"),
M("C₂H₆ + 3½ O₂ → 2 CO₂ + 3 H₂O. Wat is de kloppende vergelijking zonder breuk?", "2 C₂H₆ + 7 O₂ → 4 CO₂ + 6 H₂O", ["C₂H₆ + 7 O₂ → 4 CO₂ + 6 H₂O", "2 C₂H₆ + 7 O₂ → 2 CO₂ + 3 H₂O", "C₂H₆ + 3 O₂ → 2 CO₂ + 3 H₂O"], "Alle coëfficiënten (ook de 1) × 2"),
M("Bij een coëfficiënt ⅓ vermenigvuldig je alle coëfficiënten met …", "3", ["2", "6", "⅓"], "Zo staat het in de Let op!"),
M("Iemand schrijft: CO + ½ O₂ → CO₂. Wat moet hij nog doen?", "Alles keer 2: 2 CO + O₂ → 2 CO₂", ["Niets, het klopt al", "½ O₂ veranderen in O", "CO₂ veranderen in CO₃"], "Breuk weg door alles te verdubbelen"),
M("Waarom moet je bij het wegwerken van een breuk ook de 1 vermenigvuldigen?", "Anders klopt de vergelijking niet meer", ["Omdat de 1 een breuk is", "Omdat de 1 anders verdwijnt", "Dat hoeft niet"], "Alle stoffen gaan even hard omhoog"),
W("In een reactievergelijking mag op het eind ½ O₂ blijven staan.", False, "Geen breuken in de uiteindelijke vergelijking"),
W("Bij het wegwerken van ½ vermenigvuldig je alle coëfficiënten met 2.", True, "Ook de enen"),
W("2 C₂H₆ + 7 O₂ → 4 CO₂ + 6 H₂O is kloppend.", True, "4 C, 12 H, 14 O aan beide kanten"),
W("Een half molecuul is de kleinste hoeveelheid van een stof.", False, "De kleinste hoeveelheid is een heel molecuul"),
W("Na het vermenigvuldigen met 2 moet je opnieuw controleren of alles klopt.", True, "Tel nog één keer na"),
W("Bij H₂ + ½ O₂ → H₂O vermenigvuldig je alleen de ½ met 2.", False, "Dan klopt het niet meer. Alles × 2"),
I("CO + ½ O₂ → CO₂ wordt … CO + O₂ → 2 CO₂. Coëfficiënt voor CO: ____", "2", "De 1 voor CO wordt ook × 2", 0),
I("2 C₂H₆ + 7 O₂ → 4 CO₂ + … H₂O. Coëfficiënt voor H₂O: ____", "6", "12 H voor de pijl: 6 H₂O", 0),
I("Ammoniak verbrandt: 4 NH₃ + … O₂ → 2 N₂ + 6 H₂O. Coëfficiënt voor O₂: ____", "3", "6 O na de pijl, dus 3 O₂", 0),
O("Waarom mag er geen breuk in een reactievergelijking staan?", "halve/heel/bestaan", "Halve moleculen bestaan niet.", "Figuur 3.11: eindig zonder breuken"),
])

toets(12, "§3.2 Slim kloppend maken: de tips", "💡", [
M("Met welke atoomsoort begin je volgens de tip?", "Een die maar in twee molecuulsoorten voorkomt", ["Een die in drie molecuulsoorten zit", "Altijd met zuurstof", "Met de niet-ontleedbare stof"], "Tip uit §3.2"),
M("Wat doe je met een niet-ontleedbare stof zoals O₂ of H₂?", "Die maak je als laatste kloppend", ["Die maak je als eerste kloppend", "Die laat je weg", "Die krijgt altijd coëfficiënt 2"], "Eén atoomsoort: aan het eind makkelijk aan te passen"),
M("N₂ + H₂ → NH₃. Welke stof is hier niet-ontleedbaar?", "N₂ en H₂ allebei", ["Alleen NH₃", "Alleen N₂", "Geen van de drie"], "N₂ en H₂ bestaan uit één atoomsoort"),
M("CuO + CH₄ → Cu + CO₂ + H₂O. In hoeveel molecuulsoorten zit O?", "3", ["2", "1", "4"], "CuO, CO₂ en H₂O"),
M("CuO + CH₄ → Cu + CO₂ + H₂O. Welke atoomsoort bewaar je voor het laatst?", "O", ["C", "H", "Cu"], "O zit in drie stoffen"),
M("Wat is de kloppende vergelijking? CuO + CH₄ → Cu + CO₂ + H₂O", "4 CuO + CH₄ → 4 Cu + CO₂ + 2 H₂O", ["CuO + CH₄ → Cu + CO₂ + 2 H₂O", "2 CuO + CH₄ → 2 Cu + CO₂ + 2 H₂O", "4 CuO + CH₄ → 4 Cu + CO₂ + H₂O"], "C: 1. H: 2 H₂O. O: 2 + 2 = 4, dus 4 CuO en 4 Cu"),
M("2 FeCl₃ → 2 Fe + … Cl₂. Welke coëfficiënt voor Cl₂?", "3", ["6", "2", "1½"], "2 × 3 = 6 Cl, dus 3 Cl₂"),
M("Waarom is een niet-ontleedbare stof handig om als laatste te doen?", "Je verandert er geen andere atoomsoort mee", ["Hij heeft altijd coëfficiënt 1", "Hij doet niet mee aan de reactie", "Hij heeft geen fase"], "Een coëfficiënt voor O₂ verandert alleen het aantal O"),
M("P₄ + O₂ → … P₂O₅. Welke coëfficiënt maakt de P kloppend?", "2", ["4", "1", "5"], "4 P voor de pijl, P₂O₅ heeft 2 P"),
M("P₄ + … O₂ → 2 P₂O₅. Welke coëfficiënt voor O₂?", "5", ["10", "2", "4"], "2 × 5 = 10 O, dus 5 O₂"),
W("Een atoomsoort die in drie molecuulsoorten voorkomt, maak je als eerste kloppend.", False, "Die bewaar je voor het laatst"),
W("O₂ is een niet-ontleedbare stof.", True, "Eén atoomsoort"),
W("P₄ + 5 O₂ → 2 P₂O₅ is kloppend.", True, "4 P en 10 O aan beide kanten"),
W("Cu is in CuO + CH₄ → Cu + CO₂ + H₂O de atoomsoort die je als laatste doet.", False, "Cu zit in maar twee stoffen; de O bewaar je voor het laatst"),
W("Bij het kloppend maken controleer je op het eind of alles klopt.", True, "Altijd natellen"),
W("De tips zeggen dat je altijd met H moet beginnen.", False, "Begin met een atoomsoort die in maar twee molecuulsoorten zit"),
I("2 H₂O + 2 F₂ → … HF + O₂. Coëfficiënt voor HF: ____", "4", "4 H voor de pijl: 4 HF (en 4 F klopt ook)", 0),
I("2 NaCl → 2 Na + … Cl₂. Coëfficiënt voor Cl₂: ____", "1", "2 Cl voor de pijl = 1 Cl₂", 0),
I("2 FeCl₃ → … Fe + 3 Cl₂. Coëfficiënt voor Fe: ____", "2", "2 Fe voor de pijl", 0),
O("Waarom bewaar je zuurstof bij een verbranding voor het laatst?", "drie/meer/meeste/niet-ontleedbaar", "O zit in drie stoffen en O₂ is niet-ontleedbaar.", "Twee tips tegelijk"),
])

toets(13, "§3.2 Opstellen: van tekst naar vergelijking", "✍️", [
M("Wat is stap 1 bij het opstellen van een reactievergelijking uit een tekst?", "Een reactieschema maken", ["Meteen alle coëfficiënten invullen", "De massa's uitrekenen", "De formules veranderen"], "Schema → formules → kloppend maken"),
M("Wat is stap 2?", "Het schema omzetten in formules", ["De fasen achter de stoffen weglaten", "Een breuk toevoegen", "De pijl omdraaien"], "Daarna pas kloppend maken"),
M("Waar vind je formules die je niet kent?", "Op het formuleblad achter in het boek", ["Op de pijl", "In de toestandsaanduiding achter de stof", "Nergens, die moet je verzinnen"], "Gebruik het formuleblad"),
M("Stikstof reageert met waterstof tot ammoniak. Welk schema in formules is goed?", "N₂ (g) + H₂ (g) → NH₃ (g)", ["N (g) + H (g) → NH₃ (g)", "NH₃ (g) → N₂ (g) + H₂ (g)", "N₂ (g) + H₂ (g) → N₂H₂ (g)"], "Stikstof is N₂, waterstof H₂"),
M("Waterstofperoxide valt uit elkaar in water en zuurstof. Wat is de kloppende vergelijking?", "2 H₂O₂ → 2 H₂O + O₂", ["H₂O₂ → H₂O + O₂", "H₂O₂ → H₂ + O₂", "2 H₂O₂ → H₂O + O₂"], "4 H en 4 O aan beide kanten"),
M("Het smelten van ijs: welke vergelijking is goed?", "H₂O (s) → H₂O (l)", ["H₂O (l) → H₂O (s)", "H₂O (s) → H₂ (g) + O₂ (g)", "H₂O (l) → H₂O (g)"], "Smelten: vast naar vloeibaar, geen reactie"),
M("Zink reageert met zoutzuur (HCl opgelost). Er ontstaan waterstof en opgelost zinkchloride (ZnCl₂). Welke fase krijgt ZnCl₂?", "(aq)", ["(s)", "(l)", "(g)"], "Het blijft opgelost in water"),
M("Zn (s) + … HCl (aq) → ZnCl₂ (aq) + H₂ (g). Welke coëfficiënt voor HCl?", "2", ["1", "3", "4"], "ZnCl₂ heeft 2 Cl"),
M("Witte fosfor (P₄) reageert met zuurstof tot difosforpentaoxide (P₂O₅). Welke vergelijking is kloppend?", "P₄ + 5 O₂ → 2 P₂O₅", ["P₄ + O₂ → P₂O₅", "P₄ + 5 O₂ → P₂O₅", "P + O₂ → P₂O₅"], "4 P en 10 O aan beide kanten"),
M("Stikstofmono-oxide reageert met ammoniak tot water en stikstof. Wat staat er vóór de pijl?", "NO + NH₃", ["H₂O + N₂", "NO + H₂O", "N₂ + NH₃"], "De stoffen die reageren staan vóór de pijl"),
W("N₂ + 3 H₂ → 2 NH₃ is de kloppende vergelijking voor de vorming van ammoniak.", True, "2 N en 6 H aan beide kanten"),
W("Bij het opstellen maak je eerst het schema kloppend met de stofnamen.", False, "Eerst formules, dan kloppend maken"),
W("Zuurstof schrijf je in een vergelijking als O₂.", True, "Zuurstof bestaat uit O₂-moleculen"),
W("Waterstof schrijf je in een vergelijking als H.", False, "Waterstof is H₂"),
W("Bij een faseverandering zoals smelten blijft de formule van de stof gelijk.", True, "Het is dezelfde stof, alleen een andere fase"),
W("Zn + HCl → ZnCl₂ + H₂ is al kloppend.", False, "Na de pijl 2 Cl en 2 H: zet 2 voor HCl"),
I("6 NO + 4 NH₃ → 6 H₂O + … N₂. Coëfficiënt voor N₂: ____", "5", "6 + 4 = 10 N-atomen = 5 N₂", 0),
I("Vloeibaar ijzerchloride wordt ijzer en chloorgas: 2 FeCl₃ (l) → 2 Fe (l) + … Cl₂ (g). Coëfficiënt: ____", "3", "6 Cl = 3 Cl₂", 0),
I("2 H₂O₂ → 2 H₂O + O₂. Hoeveel O-atomen staan er na de pijl? ____", "4", "2 uit 2 H₂O + 2 uit O₂", 0),
O("Noem de drie stappen bij het opstellen van een reactievergelijking.", "schema/formule/kloppend", "Schema maken, omzetten in formules, kloppend maken.", "Werkwijze voorbeeld 4"),
])

toets(14, "§3.2 Opstellen in context", "🌍", [
M("In een autokatalysator reageren koolstofmono-oxide en stikstofmono-oxide tot koolstofdioxide en stikstof. Wat staat er na de pijl?", "CO₂ + N₂", ["CO + NO", "CO₂ + NO", "C + O₂ + N₂"], "De onschadelijke gassen ontstaan"),
M("Welke vergelijking voor de autokatalysator is kloppend?", "2 CO + 2 NO → 2 CO₂ + N₂", ["CO + NO → CO₂ + N₂", "2 CO + NO → 2 CO₂ + N₂", "CO + 2 NO → CO₂ + N₂"], "2 C, 4 O, 2 N aan beide kanten"),
M("Bij kolenvergassing reageert koolstof met stoom tot waterstof en koolstofmono-oxide. Wat zijn de beginstoffen?", "C en H₂O", ["H₂ en CO", "C en O₂", "CO₂ en H₂O"], "Koolstof en stoom (waterdamp)"),
M("C + H₂O → H₂ + CO. Is dit kloppend?", "Ja, 1 C, 2 H en 1 O aan beide kanten", ["Nee, de H klopt niet", "Nee, de O klopt niet", "Nee, de C klopt niet"], "Al kloppend zonder coëfficiënten"),
M("Fotosynthese: water en koolstofdioxide reageren tot glucose en zuurstof. Welke stoffen staan vóór de pijl?", "H₂O en CO₂", ["C₆H₁₂O₆ en O₂", "H₂O en O₂", "CO₂ en O₂"], "Water en koolstofdioxide reageren"),
M("Welke vergelijking voor de fotosynthese is kloppend?", "6 CO₂ + 6 H₂O → C₆H₁₂O₆ + 6 O₂", ["CO₂ + H₂O → C₆H₁₂O₆ + O₂", "6 CO₂ + 6 H₂O → C₆H₁₂O₆ + O₂", "6 CO₂ + 12 H₂O → C₆H₁₂O₆ + 6 O₂"], "6 C, 12 H, 18 O aan beide kanten"),
M("Uit butaan en stoom maakt de industrie koolstofmono-oxide en waterstof: C₄H₁₀ + … H₂O → 4 CO + 9 H₂. Welke coëfficiënt voor H₂O?", "4", ["9", "2", "5"], "4 O in 4 CO, dus 4 H₂O"),
M("6 C₆H₁₂O₆ → ringvormig suiker + 6 H₂O. Waarom kun je de formule van het ringmolecuul afleiden?", "Alle atomen moeten na de pijl terugkomen", ["De ring heeft altijd zes C", "Water telt niet mee", "De coëfficiënt is 1"], "Wet van behoud: tel wat er overblijft"),
M("Uit watergas maak je alcohol: 2 CO + … H₂ → C₂H₆O + H₂O. Welke coëfficiënt voor H₂?", "4", ["3", "2", "6"], "Na: 6 + 2 = 8 H = 4 H₂"),
M("Welke toestandsaanduiding krijgt stoom in een vergelijking?", "(g)", ["(l)", "(aq)", "(s)"], "Stoom is waterdamp, een gas"),
W("Bij kolenvergassing is waterstof een reactieproduct.", True, "Watergas = waterstof + koolstofmono-oxide"),
W("Bij fotosynthese is zuurstof een beginstof.", False, "Zuurstof ontstaat, het staat na de pijl"),
W("2 CO + 2 NO → 2 CO₂ + N₂ is kloppend.", True, "2 C, 4 O, 2 N aan beide kanten"),
W("Stoom schrijf je als H₂O (l).", False, "Stoom is gasvormig: H₂O (g)"),
W("In 6 CO₂ + 6 H₂O staan 18 O-atomen.", True, "12 + 6 = 18"),
W("Bij een reactie in de katalysator verandert het totale aantal atomen.", False, "Atomen verdwijnen nooit"),
I("6 CO₂ + 6 H₂O → C₆H₁₂O₆ + 6 O₂. Hoeveel O-atomen zitten in 6 O₂? ____", "12", "6 × 2 = 12", 0),
I("C₄H₁₀ + 4 H₂O → 4 CO + 9 H₂. Hoeveel H-atomen staan er vóór de pijl? ____", "18", "10 + 4 × 2 = 18", 0),
I("2 CO + 4 H₂ → C₂H₆O + H₂O. Hoeveel H-atomen staan er na de pijl? ____", "8", "6 in alcohol + 2 in water = 8", 0),
O("Waarom zet je (g) achter stoom in een reactievergelijking?", "gas", "Stoom is een gas.", "Stoom = waterdamp"),
])

toets(15, "§3.2 Eindtoets reactievergelijkingen", "🎯", [
M("Welke van deze beschrijvingen is een reactieschema?", "methaan (g) + zuurstof (g) → koolstofdioxide (g) + water (l)", ["CH₄ (g) + 2 O₂ (g) → CO₂ (g) + 2 H₂O (l)", "2 H₂ (g) + O₂ (g) → 2 H₂O (l)", "N₂ (g) + 3 H₂ (g) → 2 NH₃ (g)"], "Namen met fasen, geen coëfficiënten"),
M("Wat betekent (aq)?", "Opgelost in water", ["Vloeibaar", "Gasvormig", "Vast"], "aqua = water"),
M("Je hebt 3 NH₃. Hoeveel H-atomen zijn dat samen?", "9", ["3", "6", "4"], "NH₃ + NH₃ + NH₃: 3 × 3 = 9"),
M("Maak kloppend: N₂ + … H₂ → 2 NH₃", "3", ["2", "6", "1"], "6 H na de pijl: 3 H₂"),
M("Welke vergelijking is kloppend?", "C₃H₈ + 5 O₂ → 3 CO₂ + 4 H₂O", ["C₃H₈ + O₂ → CO₂ + H₂O", "C₃H₈ + 5 O₂ → 3 CO₂ + 8 H₂O", "C₃H₈ + 3 O₂ → 3 CO₂ + 4 H₂O"], "3 C, 8 H, 10 O aan beide kanten"),
M("Wat doe je met C₂H₆ + 3½ O₂ → 2 CO₂ + 3 H₂O?", "Alle coëfficiënten met 2 vermenigvuldigen", ["De ½ weglaten", "O₂ veranderen in O", "Alleen 3½ met 2 vermenigvuldigen"], "Geen breuk aan het eind, ook de 1 × 2"),
M("Welke atoomsoort maak je in CuO + CH₄ → Cu + CO₂ + H₂O als laatste kloppend?", "O", ["C", "Cu", "H"], "O zit in drie molecuulsoorten"),
M("Hoe zet je 2 H₂ + O₂ → 2 H₂O om in woorden?", "Twee moleculen waterstof en één molecuul zuurstof geven twee moleculen water", ["Twee atomen waterstof en één atoom zuurstof geven water", "Waterstof en zuurstof geven twee keer zoveel water", "Vier moleculen waterstof geven twee moleculen water"], "Coëfficiënten tellen moleculen"),
M("2 K + F₂ → … KF. Welke coëfficiënt?", "2", ["1", "3", "4"], "2 K en 2 F: 2 KF"),
M("Zink reageert met zoutzuur tot zinkchloride-oplossing en waterstofgas. Welk deel is goed?", "ZnCl₂ (aq) + H₂ (g)", ["ZnCl₂ (s) + H (g)", "ZnCl (aq) + H₂ (l)", "ZnCl₂ (g) + H₂ (aq)"], "Opgelost = (aq), waterstof is H₂ gas"),
W("Een reactievergelijking heeft formules en is kloppend.", True, "Dat is het verschil met een schema"),
W("De coëfficiënt 1 schrijf je niet op.", True, "Geen getal = één molecuul"),
W("In 2 H₂O zitten 2 H-atomen.", False, "H₂O + H₂O = 4 H-atomen"),
W("Je mag een breuk in de uiteindelijke vergelijking laten staan.", False, "Halve moleculen bestaan niet"),
W("Bij een reactie zijn er na de pijl evenveel atomen van elke soort als ervoor.", True, "Atomen verdwijnen niet"),
W("Bij het kloppend maken verander je CO in CO₂ als dat beter uitkomt.", False, "Formules nooit veranderen"),
I("CH₄ + 2 O₂ → CO₂ + 2 H₂O. Hoeveel O-atomen staan er na de pijl? ____", "4", "2 uit CO₂ en 2 uit 2 H₂O", 0),
I("2 H₂O₂ → 2 H₂O + … O₂. Coëfficiënt voor O₂: ____", "1", "4 O voor, 2 uit water + 2 uit O₂", 0),
I("P₄ + 5 O₂ → … P₂O₅. Coëfficiënt voor P₂O₅: ____", "2", "4 P voor de pijl", 0),
O("Wat telt een coëfficiënt in een reactievergelijking?", "molecu", "Het aantal moleculen van die stof.", "De index telt atomen in één molecuul"),
])


def main():
    paden = {nr: os.path.join(B.ROOT, f"examen_h3_{nr}.js") for nr in T}
    assert not any(os.path.exists(p) for p in paden.values()), "toets bestaat al — nooit overschrijven"
    for nr, (titel, icoon, vr) in T.items():
        soort = [v["type"] for v in vr]
        assert [soort.count(s) for s in ("mc", "waaronwaar", "invul", "open")] == [10, 6, 3, 1], (nr, [soort.count(s) for s in ("mc", "waaronwaar", "invul", "open")])
        assert sum(v.get("antwoord") is False for v in vr if v["type"] == "waaronwaar") == 3, (nr, "3 onwaar")
        vr = B.plaats([dict(v) for v in vr], random.Random(f"sch_h3_2_20261205_{nr}"))
        ex = {"id": f"ex-h3-sch-h3-{nr}", "titel": f"Toets {nr} — {titel}", "vak": "Scheikunde · HAVO 3 (H3.2)", "hoofdstuk": 3,
              "paragraaf": "3.2", "icoon": icoon, "duurMin": 25,
              "vragen": [{"id": f"sch-h3-{nr}_v{i}", **v} for i, v in enumerate(vr, 1)]}
        if "--dry" in os.sys.argv:
            print(nr, "ok, langste %d/%d" % B.langste_aandeel(vr)); continue
        with open(paden[nr], "x", encoding="utf-8") as f:
            f.write("/* Examen conform DURU ENGINE_SPEC (HAVO 3 Scheikunde H3 §3.2) — gegenereerd door tools/gen_scheikunde_h3_2_6_15.py */\n")
            f.write("DURU.registerExamen(" + json.dumps(ex, ensure_ascii=False, indent=2) + ");\n")
        print(nr, "langste %d/%d" % B.langste_aandeel(vr))


if __name__ == "__main__":
    main()
