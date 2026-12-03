#!/usr/bin/env python3
"""Scheikunde H2: 5 zwakte-toetsen ex-h3-sch-h2-123…127 (2026-12-02), uit Duru's actuele fouten.
123 §2.1 moleculen/fasen + modellen, 124 §2.2 stoffen/verbinding/molecuulmodellen,
125 §2.3 coëfficiënt × index (uitschrijven) + naamgeving + molecuulmassa, 126 §2.4 atoombouw/neutronen/isotopen/atoommodellen, 127 gemengd H2 (mix).
Opbouw: per toets 10 zwak (vooraan, kleine stappen) / 6 overig / 4 herhaling; 10 mc, 6 w-o (3 onwaar), 3 invul, 1 open.
Formules Unicode; invul nooit een formule. Schrijft met mode 'x': bestaande toets wordt nooit overschreven.
"""
import importlib.util, json, os, random

_s = importlib.util.spec_from_file_location("basis", os.path.join(os.path.dirname(os.path.abspath(__file__)), "gen_scheikunde_basis.py"))
B = importlib.util.module_from_spec(_s); _s.loader.exec_module(B)
M, W, I, O = B.M, B.W, B.I, B.O
T = {}


def toets(nr, par, titel, icoon, zwak, overig, herhaling):
    assert (len(zwak), len(overig), len(herhaling)) == (10, 6, 4), (nr, len(zwak), len(overig), len(herhaling))
    T[nr] = (par, titel, icoon, zwak + overig + herhaling)


toets(123, "2.1", "§2.1 Botsende moleculen en modellen", "🫧", [
M("Een gasmolecuul vliegt tegen een ander gasmolecuul aan. Wat gebeurt er met die twee?", "Ze kaatsen terug en gaan uit elkaar", ["Ze blijven aan elkaar zitten tot één geheel", "Ze smelten samen tot één molecuul", "Ze blijven stilstaan op die plek"], "In een gas botsen moleculen soms, maar ze blijven niet bij elkaar"),
W("In een gas komen moleculen nooit met elkaar in botsing.", False, "Ze botsen zo nu en dan, en vliegen dan weer uit elkaar"),
M("Met een goed model kun je meer dan verklaren. Wat nog meer?", "Voorspellen wat er gaat gebeuren", ["Alles tot in detail nabootsen", "De werkelijkheid vervangen", "Bewijzen dat er niets verandert"], "Een model helpt ook om te voorspellen"),
W("Een model laat altijd een aantal details van de werkelijkheid weg.", True, "Een model is versimpeld, anders was het de werkelijkheid zelf"),
M("Welk voorbeeld is ook een model, maar dan van iets heel groots?", "Een schaalmodel van het zonnestelsel", ["Een foto van een watermolecuul", "Een echte planeet", "Een suikerklont in thee"], "Modellen gebruik je voor heel kleine én heel grote dingen"),
M("Je verwarmt water en ziet damp. Wat verklaart het bolletjesmodel hiervan?", "De moleculen bewegen sneller en gaan uit elkaar", ["Het water wordt een andere stof", "De moleculen worden zelf kleiner", "Er verdwijnen moleculen uit het water"], "Het model verklaart wat je ziet (macro) met bewegende moleculen (micro)"),
W("Een zuivere stof bevat verschillende soorten moleculen door elkaar.", False, "Alle moleculen van een zuivere stof zijn gelijk"),
I("Moleculen zie je niet. Het bolletjesmodel verklaart je waarneming met het ____niveau.", "micro", "Wat je ziet is macro, de moleculen zijn micro"),
O("Waarom is het bolletjesmodel niet de werkelijkheid zelf?", "versimpel/vereenvoudig/details/niet alles/niet precies", "Het is een versimpelde weergave.", "Echte moleculen zijn geen bolletjes"),
M("Wat zegt het model over de moleculen van één zuivere stof?", "Ze zijn allemaal gelijk", ["Elk molecuul is anders", "Ze verschillen per fase", "De helft bestaat uit andere atomen"], "Eén zuivere stof is één soort molecuul"),
], [
M("Je legt een ijsblokje op tafel. Wat doen de moleculen erin?", "Ze trillen op hun plek", ["Ze bewegen vrij langs elkaar", "Ze staan helemaal stil", "Ze botsen met grote snelheid"], "Vaste stof: trillen op één plek"),
M("Hoe heet het als waterdamp bij vorst direct ijs op een raam wordt?", "Rijpen", ["Sublimeren", "Stollen", "Condenseren"], "Gas naar vast is rijpen, sublimeren is andersom"),
W("Bij sublimeren gaat een stof van vast naar vloeibaar.", False, "Sublimeren is van vast direct naar gas"),
I("Gaat een stof van gas naar vloeistof, dan ____ hij.", "condenseert", "Gas naar vloeistof = condenseren"),
M("In welke fase zitten de moleculen het verst uit elkaar?", "In de gasfase", ["In de vloeibare fase", "In de vaste fase", "In alle fasen even ver"], "In een gas is er veel ruimte tussen de moleculen"),
W("In een vloeistof raken de moleculen elkaar nog wel.", True, "Ze zitten tegen elkaar maar bewegen langs elkaar"),
], [
M("Een ballon is gevuld met neon. Hoe zit dat gas op microniveau in elkaar?", "Het bestaat uit losse neonatomen", ["Het bestaat uit paren neonatomen", "Het bestaat uit kleine neondruppels", "Het bestaat uit neonmoleculen van drie atomen"], "Edelgassen en metalen: losse atomen"),
M("Je hebt drie moleculen ammoniak, 3 NH₃. Hoeveel atomen zijn dat in totaal?", "12", ["9", "4", "7"], "NH₃ + NH₃ + NH₃: drie keer 4 atomen = 12"),
I("Een natriumatoom heeft massagetal 23 en 11 protonen. Aantal neutronen: ____", "12", "23 − 11 = 12"),
W("Een neutraal atoom bevat evenveel 1+ als 1− deeltjes.", True, "Protonen en elektronen heffen elkaar op"),
])

toets(124, "2.2", "§2.2 Verbinding of niet? Atomen in modellen", "🧩", [
M("Welke stof hieronder bestaat uit twee of meer atoomsoorten?", "Ammoniak (NH₃)", ["Chloor (Cl₂)", "Neon (Ne)", "IJzer (Fe)"], "Alleen ammoniak heeft meer dan één atoomsoort"),
W("De stof O₂ is een verbinding.", False, "O₂ heeft één atoomsoort, dus geen verbinding"),
M("Waarom is zuurstof (O₂) geen verbinding?", "Er zit maar één atoomsoort in", ["Het is een gas", "Er zijn maar twee atomen", "Het is een molecuul"], "Een verbinding heeft minstens twee atoomsoorten"),
I("Hoeveel atoomsoorten zitten er in glucose, C₆H₁₂O₆? ____", "3", "Koolstof, waterstof en zuurstof. De 6 en 12 zijn aantallen atomen"),
M("In een reactievergelijking staat een losse N. Wat bedoel je daarmee?", "Eén stikstofatoom", ["De stof stikstof", "Een stikstofmolecuul", "Twee stikstofatomen"], "De stof stikstof is N₂. De losse N is één atoom"),
W("Elke stof is opgebouwd uit moleculen.", False, "Metalen en edelgassen bestaan uit losse atomen"),
M("Hoe liggen de atomen in het space-filling model?", "Tegen elkaar aan", ["Met stokjes verbonden", "Ver uit elkaar", "In een vast rooster"], "Daar zie je de verbindingen niet, de bollen raken elkaar"),
M("In modellen is koolstof zwart en zuurstof rood. Welke kleur heeft waterstof?", "Wit", ["Zwart", "Rood", "Groen"], "Afspraak: C zwart, H wit, O rood"),
W("Neon bestaat op microniveau uit losse atomen.", True, "Neon is een edelgas"),
O("Waarom is H₂O een verbinding?", "twee/verschillende/atoomsoort", "Er zitten twee verschillende atoomsoorten in.", "Waterstof en zuurstof"),
], [
M("Welk model gebruik je om een groot molecuul als glucose te laten zien?", "Het ball-stickmodel", ["Het space-filling model", "Het krentenbolmodel", "Het model van Dalton"], "Met stokjes zie je welke atomen verbonden zijn"),
W("Het space-filling model toont de verbindingen tussen atomen als stokjes.", False, "Stokjes horen bij ball-stick"),
M("Welke stof is niet-ontleedbaar?", "Waterstof", ["Water", "Ammoniak", "Methaan"], "Waterstof (H₂) heeft één atoomsoort"),
I("Hoeveel atoomsoorten zitten er in CO₂? ____", "2", "Koolstof en zuurstof"),
M("Wat krijg je als je water ontleedt?", "Waterstof en zuurstof", ["Alleen waterstof", "Alleen zuurstof", "Koolstof en zuurstof"], "Water bestaat uit H en O"),
W("Eén zuurstofmolecuul is gebouwd uit twee O-atomen.", True, "O₂ = twee O-atomen"),
], [
M("Een bakje bevat twee alcoholmoleculen (C₂H₆O). Hoeveel atomen zijn dat in totaal?", "18", ["9", "12", "11"], "C₂H₆O heeft 9 atomen. Twee keer 9 = 18"),
M("In een zuurstof-17-atoom zitten 8 protonen. Hoeveel neutronen zijn er?", "9", ["8", "17", "25"], "17 − 8 = 9"),
I("Rutherford presenteerde zijn model met een kern in het jaar ____.", "1911", "Goudfolie-experiment", 0),
W("Een atoom is als geheel neutraal.", True, "Evenveel 1+ als 1−"),
])

toets(125, "2.3", "§2.3 Uitschrijven, naam en massa", "✍️", [
M("Stap 1: schrijf 3 NH₃ uit.", "NH₃ + NH₃ + NH₃", ["N₃H₉", "NH₉", "N₃H₃"], "De coëfficiënt 3 zegt: drie moleculen NH₃"),
M("Stap 2: hoeveel atomen heeft één molecuul NH₃?", "4", ["3", "1", "12"], "1 N + 3 H = 4. De N zonder index telt mee"),
I("Stap 3: samen bevatten 3 NH₃ ____ atomen.", "12", "Drie keer 4 atomen = 12"),
M("Je schenkt 2 moleculen alcohol, 2 C₂H₆O. Hoeveel H-atomen zijn dat samen?", "12", ["6", "2", "8"], "C₂H₆O + C₂H₆O: tweemaal 6 H = 12"),
O("Wat telt de coëfficiënt vóór een formule?", "molecu", "Hoeveel moleculen er zijn.", "De index telt atomen in één molecuul"),
W("In 4 CO₂ zitten in totaal 8 atomen.", False, "CO₂ heeft 3 atomen. Vier keer 3 = 12"),
M("Hoe heet SiF₄?", "Siliciumtetrafluoride", ["Monosiliciumtetrafluoride", "Siliciumfluoride", "Tetrasiliciumfluoride"], "Vooraan geen mono, vier F = tetra"),
W("Zwaveldioxide heeft twee S-atomen.", False, "Vooraan geen voorvoegsel = één S. Het dioxide slaat op twee O"),
I("Lachgas is N₂O. Reken de massa van één molecuul uit (N = 14,01 u; O = 16,00 u): ____ u", "44,02", "2 × 14,01 + 16,00 = 44,02 u", 0.01),
M("Lena rekent N₂O uit als 14,01 + 2 × 16,00 = 46,01 u. Wat deed ze fout?", "De index 2 bij de O gezet in plaats van bij de N", ["De massa van N verkeerd opgezocht", "Eén O vergeten mee te tellen", "De atomen met elkaar vermenigvuldigd"], "Dan reken je NO₂ uit"),
], [
M("Hoeveel atomen tel je in 5 H₂O?", "15", ["3", "7", "10"], "Drie atomen per molecuul, vijf keer"),
W("Bij de tweede atoomsoort in een naam noem je mono wel.", True, "Daarom koolstofmono-oxide"),
M("Welke naam hoort bij P₂O₅?", "Difosforpentaoxide", ["Fosforpentaoxide", "Difosforoxide", "Pentafosfordioxide"], "Di bij P, penta bij O"),
I("Molecuulmassa van CH₄ (C = 12,01 u; H = 1,008 u): ____ u", "16,04", "12,01 + 4 × 1,008 = 16,042 ≈ 16,04 u", 0.01),
W("PCl₅ heet monofosforpentachloride.", False, "Vooraan laat je mono weg: fosforpentachloride"),
M("Welke formule hoort bij distikstoftrioxide?", "N₂O₃", ["NO₃", "N₃O₂", "N₂O₂"], "Di = twee N, tri = drie O"),
], [
M("Een chlooratoom heeft 17 protonen en massagetal 35. Hoeveel neutronen?", "18", ["17", "35", "52"], "35 − 17 = 18"),
M("In welk deel van het atoom zitten de elektronen?", "In de wolk om de kern", ["In de kern zelf", "Tussen de neutronen", "Vast aan de protonen"], "Model van Rutherford"),
W("De molecuulmassa van O₂ is 32,00 u (O = 16,00 u).", True, "2 × 16,00 = 32,00 u"),
W("Groep 18 heet de edelgassen.", True, "Groep 17 zijn de halogenen"),
])

toets(126, "2.4", "§2.4 Neutronen, isotopen en atoommodellen", "🔭", [
M("Stap 1: Na-23 heeft atoomnummer 11. Wat betekent die 11?", "Het aantal protonen", ["Het aantal neutronen", "Het massagetal", "De massa in u"], "Atoomnummer = aantal protonen"),
I("Stap 2: neutronen in Na-23 = 23 − 11 = ____", "12", "Massagetal min atoomnummer"),
M("Een kaliumatoom heeft atoomnummer 19 en massagetal 39. Hoeveel neutronen?", "20", ["19", "39", "58"], "39 − 19 = 20. Optellen geeft 58, dat is fout"),
W("Elk atoom heeft evenveel neutronen als protonen.", False, "Het aantal neutronen hoeft niet gelijk te zijn aan het aantal protonen"),
M("Waarop staan de atoomsoorten in het periodiek systeem geordend?", "Op atoomnummer", ["Op massagetal", "Op aantal neutronen", "Op alfabet"], "Van klein naar groot atoomnummer"),
I("Broom: de helft van de atomen weegt 79 u en de andere helft 81 u. Gemiddelde atoommassa: ____ u", "80", "0,50 × 79 + 0,50 × 81 = 80 u", 0.01),
W("Je vindt het aantal neutronen door atoomnummer en massagetal op te tellen.", False, "Je trekt ze af: massagetal − atoomnummer"),
M("Kim noemt de atoomkern 'een proton'. Wat klopt er wél?", "De kern bevat protonen én neutronen", ["De kern is één groot proton", "De kern bevat alleen neutronen", "De kern bevat ook elektronen"], "Kern is niet hetzelfde als proton"),
O("Als de kern een mug in een stadion is, wat zegt dat over een atoom?", "leeg/ruimte", "Een atoom is bijna helemaal lege ruimte.", "Meer dan 99% is leeg"),
M("Wat is de lading van een heel atoom?", "0, het is neutraal", ["1+", "1−", "Dat verschilt per atoom"], "Protonen en elektronen heffen elkaar op"),
], [
M("Welk atoommodel vergelijk je met een krentenbol, waarin de elektronen de krenten zijn?", "Thomson", ["Dalton", "Rutherford", "Mendelejev"], "De elektronen zijn de krenten"),
I("Rutherford kwam met zijn kernmodel in het jaar ____.", "1911", "Goudfolie-experiment", 0),
W("Dalton zag het atoom als een massief bolletje.", True, "Zo ook zijn model uit 1808"),
M("Wat deed Mendelejev?", "Hij ordende de atoomsoorten in een tabel", ["Hij ontdekte alle atoomsoorten zelf", "Hij ontdekte het elektron", "Hij ontdekte de atoomkern"], "Het periodiek systeem"),
W("Alle atoomsoorten in zijn tabel waren door Mendelejev zelf ontdekt.", False, "Hij ordende bekende atoomsoorten en liet plaatsen vrij"),
M("Wat hebben isotopen van één atoomsoort gelijk?", "Het aantal protonen", ["Het aantal neutronen", "Het massagetal", "De massa in u"], "Zelfde atoomnummer"),
], [
M("Hoeveel O-atomen tel je in 3 SO₂?", "6", ["2", "3", "9"], "SO₂ + SO₂ + SO₂: drie keer 2 O"),
M("Welke molecuulmassa heeft N₂O (N = 14,01 u; O = 16,00 u)?", "44,02 u", ["46,01 u", "30,01 u", "58,03 u"], "2 × 14,01 + 16,00. 46,01 hoort bij NO₂"),
W("Gasmoleculen kunnen elkaar raken en vliegen daarna weer weg.", True, "Daarna vliegen ze weer uit elkaar"),
W("Metalen bestaan uit losse atomen.", True, "Geen moleculen"),
])

toets(127, "mix", "Eindtoets H2: alles door elkaar (3)", "🎯", [
M("Hoeveel atomen tel je in 2 C₂H₄O₂?", "16", ["8", "6", "10"], "C₂H₄O₂ heeft 8 atomen. Twee keer 8 = 16"),
I("In 4 CO₂ zitten ____ O-atomen.", "8", "CO₂ + CO₂ + CO₂ + CO₂: vier keer 2 O"),
M("Massagetal 65, atoomnummer 30: hoeveel neutronen zitten er in dit zinkatoom?", "35", ["30", "65", "95"], "65 − 30 = 35"),
W("Chloor heeft 17 protonen, dus altijd ook 17 neutronen.", False, "Neutronen zijn niet altijd gelijk aan protonen"),
M("Welke stof hieronder bevat maar één atoomsoort?", "Stikstof (N₂)", ["Water (H₂O)", "Methaan (CH₄)", "Ammoniak (NH₃)"], "N₂ heeft maar één atoomsoort"),
W("De naam van SF₆ is monozwavelhexafluoride.", False, "Vooraan geen mono: zwavelhexafluoride"),
M("Welke naam hoort bij SF₄?", "Zwaveltetrafluoride", ["Monozwaveltetrafluoride", "Zwavelfluoride", "Tetrazwavelfluoride"], "Vooraan één S zonder mono, vier F = tetra"),
I("Molecuulmassa van NO₂ (N = 14,01 u; O = 16,00 u): ____ u", "46,01", "14,01 + 2 × 16,00 = 46,01 u", 0.01),
O("Waarom is de atoomkern niet hetzelfde als een proton?", "neutron", "De kern bevat ook neutronen.", "Protonen én neutronen"),
M("Wie kwam in 1911 met het atoommodel met een kern?", "Rutherford", ["Thomson", "Dalton", "Mendelejev"], "Goudfolie-experiment"),
], [
W("Gasmoleculen kunnen botsen en vliegen dan weer uit elkaar.", True, "Ze blijven niet bij elkaar"),
M("Wat zegt de mug-in-een-stadion over een atoom?", "Het is bijna helemaal lege ruimte", ["De kern is even groot als de wolk", "Het bestaat vooral uit protonen", "De mug is een elektron"], "De kern is piepklein"),
W("De zwarte bollen in een molecuulmodel zijn koolstofatomen.", True, "Afspraak: C zwart, H wit, O rood"),
I("Van een atoomsoort heeft driekwart massa 35 u en een kwart 37 u. Gemiddelde massa: ____ u", "35,5", "0,75 × 35 + 0,25 × 37 = 35,5 u", 0.01),
M("Waaruit bestaat een stuk zilver op microniveau?", "Losse zilveratomen", ["Zilvermoleculen", "Paren van zilveratomen", "Kleine zilverdruppels"], "Metalen: losse atomen"),
W("De elektronen zitten in de kern van het atoom.", False, "Ze zitten in een wolk rond de kern"),
], [
M("Wat is de lading van een neutron?", "Geen lading", ["1+", "1−", "2+"], "Neutron = neutraal"),
M("Hoe heet het gas dat je uitademt, CO₂, systematisch?", "Koolstofdioxide", ["Monokoolstofdioxide", "Koolstofmono-oxide", "Dikoolstofoxide"], "Vooraan geen mono"),
M("Wat doen de moleculen in een stuk ijs?", "Ze trillen op hun plek", ["Ze staan stil", "Ze bewegen langs elkaar", "Ze vliegen rond"], "Vaste fase: trillen"),
W("Protonen en elektronen komen in een neutraal atoom in gelijke aantallen voor.", True, "Daarom is het neutraal"),
])


def main():
    paden = {nr: os.path.join(B.ROOT, f"examen_h2_{nr}.js") for nr in T}
    assert not any(os.path.exists(p) for p in paden.values()), "toets bestaat al — nooit overschrijven"
    for nr, (par, titel, icoon, vr) in T.items():
        soort = [v["type"] for v in vr]
        assert [soort.count(s) for s in ("mc", "waaronwaar", "invul", "open")] == [10, 6, 3, 1], (nr, [soort.count(s) for s in ("mc", "waaronwaar", "invul", "open")])
        assert sum(v.get("antwoord") is False for v in vr if v["type"] == "waaronwaar") == 3, (nr, "3 onwaar")
        vr = B.plaats([dict(v) for v in vr], random.Random(f"sch_h2_zwakte_20261202_{nr}"))
        ex = {"id": f"ex-h3-sch-h2-{nr}", "titel": f"Toets {nr} — {titel}", "vak": "Scheikunde · HAVO 3 (H2)", "hoofdstuk": 2,
              "paragraaf": par, "icoon": icoon, "duurMin": 25,
              "vragen": [{"id": f"sch-h2-{nr}_v{i}", **v} for i, v in enumerate(vr, 1)]}
        if "--dry" in os.sys.argv:
            print(nr, "ok, langste %d/%d" % B.langste_aandeel(vr)); continue
        with open(paden[nr], "x", encoding="utf-8") as f:
            f.write("/* Examen conform DURU ENGINE_SPEC (HAVO 3 Scheikunde H2) — gegenereerd door tools/gen_scheikunde_h2_zwakte_123_127.py */\n")
            f.write("DURU.registerExamen(" + json.dumps(ex, ensure_ascii=False, indent=2) + ");\n")
        print(nr, "langste %d/%d" % B.langste_aandeel(vr))


if __name__ == "__main__":
    main()
