#!/usr/bin/env python3
"""Scheikunde H2: 10 paragraaftoetsen ex-h3-sch-h2-128…137 (2026-12-03): §2.1 128–132, §2.2 133–137.
Elke toets eigen invalshoek, ~1/3 op Duru's zwakke punten; 10 mc / 6 w-o (3 onwaar) / 3 invul / 1 open.
Formules Unicode; invul nooit een formule. Mode 'x': bestaande toets wordt nooit overschreven.
"""
import importlib.util, json, os, random

_s = importlib.util.spec_from_file_location("basis", os.path.join(os.path.dirname(os.path.abspath(__file__)), "gen_scheikunde_basis.py"))
B = importlib.util.module_from_spec(_s); _s.loader.exec_module(B)
M, W, I, O = B.M, B.W, B.I, B.O
T = {}


def toets(nr, par, titel, icoon, vragen):
    T[nr] = (par, titel, icoon, vragen)


toets(128, "2.1", "§2.1 Waarnemen of verklaren: macro en micro", "🔭", [
M("Je ziet dat een ijsblokje in je hand verdwijnt in een plasje. Op welk niveau beschrijf je dat?", "Macroniveau", ["Microniveau", "Atoomniveau", "Modelniveau"], "Wat je met je ogen ziet, is macro"),
M("Waar verklaar je het smelten van ijs mee?", "Met bewegende moleculen op microniveau", ["Met de kleur van het ijs", "Met de temperatuur van de kamer alleen", "Met een nieuwe stof die ontstaat"], "Micro verklaart wat je macro ziet"),
M("Welk deel van de uitspraak is macro? 'Het water is troebel, want er zweven kleine deeltjes in.'", "Het water is troebel", ["Er zweven kleine deeltjes", "Er zijn deeltjes in het water", "Allebei de delen"], "Troebel zie je, de deeltjes zelf niet"),
M("Het bolletjesmodel laat zien hoe moleculen zich gedragen. Wat verklaart dat model?", "Eigenschappen die je op macroniveau waarneemt", ["Alleen eigenschappen op microniveau", "Niets, het is maar een tekening", "Alleen kleuren"], "Het model koppelt micro aan macro"),
M("Welke eigenschap meet je op macroniveau?", "Het kookpunt van alcohol", ["De grootte van één molecuul", "De snelheid van één molecuul", "De vorm van één molecuul"], "Een kookpunt kun je meten"),
M("Iemand zet koffie in de keuken. Waarom ruik je dat even later in de woonkamer?", "Geurmoleculen bewegen door de lucht naar je neus", ["De koffie verdampt tot een andere stof", "Je neus voelt de warmte van het kopje", "De geur blijft bij het kopje hangen"], "Geurmoleculen verplaatsen zich"),
M("Hoeveel moleculen zitten er ongeveer in één druppel water?", "Een enorm aantal, veel meer dan je kunt tellen", ["Een paar honderd", "Ongeveer duizend", "Een miljoen"], "Moleculen zijn extreem klein, dus het zijn er heel veel"),
M("Wat bedoelt een scheikundige met 'de eigenschappen van een stof'?", "Wat je van die stof kunt waarnemen of meten", ["Alleen hoe de moleculen eruitzien", "De naam van de stof", "De fabriek waar hij vandaan komt"], "Eigenschappen horen bij macro"),
M("Wat is een voordeel van een goed model naast verklaren?", "Je kunt ermee voorspellen", ["Je hoeft niet meer te meten", "Je ziet de echte moleculen", "Je krijgt altijd het exacte antwoord"], "Een model voorspelt ook"),
M("Een leerling zegt: 'Water bestaat uit blauwe bolletjes.' Wat is het verschil met de echte situatie?", "Het model laat details weg, zoals kleur en vorm", ["Water bestaat echt uit blauwe bolletjes", "Moleculen zijn altijd rond", "Moleculen hebben altijd een kleur"], "Een model is vereenvoudigd"),
W("Een tekening met bolletjes van een vloeistof is een model.", True, "Het is een vereenvoudigde weergave"),
W("Met het bolletjesmodel kun je macro-eigenschappen niet verklaren.", False, "Juist wel: het verklaart wat je waarneemt"),
W("Een kookpunt is een eigenschap op macroniveau.", True, "Je kunt het meten"),
W("Geur komt op microniveau door bewegende deeltjes.", True, "Geurmoleculen bereiken je neus"),
W("Een model hoeft nooit iets weg te laten.", False, "Modellen zijn altijd een vereenvoudiging"),
W("Op microniveau zie je met een gewone microscoop losse moleculen.", False, "Moleculen zijn te klein voor een gewone microscoop"),
I("Geur, kleur en smaak neem je waar met je ____.", "zintuigen", "Zintuigen nemen macro waar"),
I("Een triljoen is een 1 met ____ nullen.", "18", "Zo klein zijn moleculen, zo veel zijn het er"),
I("Koffie ruik je met je ____zintuig.", "reuk", "Reuk = neus"),
O("Wat verklaart het bolletjesmodel?", "macro/waarneming/eigenschap/wat je ziet", "Wat je op macroniveau waarneemt.", "Micro verklaart macro"),
])

toets(129, "2.1", "§2.1 Hoe bewegen moleculen in vast, vloeibaar en gas?", "🌡️", [
M("Een spijker ligt stil op de grond. Wat doen de deeltjes erin?", "Ze trillen op hun plek", ["Ze staan helemaal stil", "Ze vliegen rond", "Ze schuiven langs elkaar"], "Een vaste stof staat op microniveau niet stil"),
M("Waarom behoudt een vaste stof zijn vorm?", "De moleculen zitten vast op hun plaats", ["De moleculen staan stil", "De moleculen vliegen alle kanten op", "De moleculen zijn groter geworden"], "Ze trillen op hun plek, maar verlaten die niet"),
M("Wat gebeurt er in een gas als twee moleculen elkaar raken?", "Ze botsen en kaatsen weer weg", ["Ze plakken aan elkaar vast", "Ze verdwijnen", "Ze smelten samen"], "Botsen, dan weer uit elkaar"),
M("Hoe liggen de moleculen in water in een glas?", "Dicht bij elkaar maar ze kunnen langs elkaar", ["Netjes gestapeld op vaste plekken", "Ver uit elkaar en vrij vliegend", "Helemaal stilstaand tegen elkaar"], "Vloeistof: tegen elkaar, wel beweeglijk"),
M("Wat is een gevolg van de grote afstand tussen de moleculen in een gas?", "Je kunt het gas samenpersen", ["Het gas heeft een vaste vorm", "Het gas is altijd zichtbaar", "Het gas is zwaarder dan een vloeistof"], "Er is veel ruimte tussen"),
M("In welke fase zijn de moleculen netjes geordend?", "In de vaste fase", ["In de vloeistoffase", "In de gasfase", "In alle fasen"], "Vast: geordend"),
M("Wat gebeurt er met de beweging van moleculen als je een stof verwarmt?", "Ze bewegen sneller", ["Ze bewegen langzamer", "Ze stoppen", "Ze worden groter"], "Warmte = meer beweging"),
M("Welke tekening hoort bij een gas?", "Bolletjes ver uit elkaar, verspreid", ["Bolletjes netjes in rijen", "Bolletjes dicht bij elkaar, rommelig", "Bolletjes aan elkaar vast als een ketting"], "Gas: grote ruimte tussen de moleculen"),
M("Waarom kun je een vloeistof gieten?", "De moleculen schuiven langs elkaar", ["De moleculen zitten vast", "De moleculen zijn verdwenen", "De moleculen vliegen los"], "Vloeibaar: beweeglijk"),
M("Wat blijft hetzelfde als een stof van vast naar vloeibaar gaat?", "De soort moleculen", ["De afstand tussen de moleculen", "De regelmaat waarmee ze liggen", "De beweging van de moleculen"], "Alleen de ordening verandert"),
W("In een vaste stof bewegen de moleculen helemaal niet.", False, "Ze trillen op hun plek"),
W("Komen twee gasmoleculen elkaar tegen, dan botsen ze.", True, "Daarna vliegen ze weer weg"),
W("Tussen vloeistofmoleculen zit net zoveel ruimte als tussen gasmoleculen.", False, "In een gas zitten ze veel verder uit elkaar"),
W("Vloeistofmoleculen kunnen langs elkaar bewegen.", True, "Daardoor stroomt een vloeistof"),
W("Een vaste stof heeft een vaste vorm door de geordende moleculen.", True, "Ze zitten op vaste plekken"),
W("Als gasmoleculen botsen, blijven ze aan elkaar zitten.", False, "Ze kaatsen weer weg"),
I("Moleculen in een vaste stof liggen in een vaste ____: netjes gestapeld.", "ordening", "Geordend"),
I("Als twee gasmoleculen elkaar raken, noem je dat een ____.", "botsing", "Botsen en weer weg"),
I("Water in een glas is in de ____ fase.", "vloeibare", "Vloeistof"),
O("Wat doen de moleculen in een stuk koper op tafel?", "trill/plek/plaats", "Ze trillen op hun plaats.", "Ze staan niet stil"),
])

toets(130, "2.1", "§2.1 Faseovergangen op microniveau", "🧊", [
M("Wat gebeurt er op microniveau als ijs smelt?", "De moleculen gaan losser bewegen", ["De moleculen verdwijnen", "De moleculen worden andere moleculen", "De moleculen staan stil"], "Alleen de beweging verandert"),
M("Waterdamp raakt een koud raam en wordt druppels. Hoe heet die overgang?", "Condenseren", ["Sublimeren", "Smelten", "Stollen"], "Gas naar vloeistof is condenseren"),
M("Een stof gaat van de vaste fase rechtstreeks naar de gasfase. Welk woord hoort daarbij?", "Sublimeren", ["Condenseren", "Stollen", "Verdampen"], "Sublimeren slaat de vloeistoffase over"),
M("Op een koude ruit wordt waterdamp rechtstreeks ijs. Welk woord hoort daarbij?", "Rijpen", ["Sublimeren", "Smelten", "Stollen"], "Sublimeren is andersom"),
M("Wat gebeurt er met het aantal moleculen als water in damp verandert?", "Dat blijft hetzelfde", ["Dat wordt kleiner", "Dat wordt groter", "Dat wordt nul"], "Moleculen verdwijnen niet"),
M("Welke fase-overgang hoort bij een beslagen spiegel in de badkamer?", "Waterdamp condenseert tot waterdruppels", ["Water sublimeert tot damp", "IJs smelt tot water", "Water stolt tot ijs"], "Gas wordt vloeistof"),
M("Wat verandert er op microniveau als een vloeistof stolt?", "De moleculen gaan netjes op hun plek zitten", ["De moleculen gaan sneller bewegen", "De moleculen vliegen uit elkaar", "De moleculen worden kleiner"], "Stollen: vloeistof wordt vast"),
M("Een blokje droogijs verdwijnt op tafel zonder dat er een plas ontstaat. Hoe heet dat?", "Sublimeren", ["Stollen", "Condenseren", "Rijpen"], "Vast naar gas"),
M("Bij welke overgang vergroten de afstanden tussen de moleculen het sterkst?", "Van vloeistof naar gas", ["Van gas naar vloeistof", "Van vloeistof naar vast", "Van gas naar vast"], "Verdampen: ze vliegen uit elkaar"),
M("Water in een pan wordt waterdamp. Wat is er dan op microniveau veranderd?", "De afstand en beweging van de moleculen", ["De soort moleculen", "De samenstelling van de moleculen", "Het aantal atoomsoorten"], "Alleen de fase verandert"),
W("Bij smelten veranderen de moleculen in andere moleculen.", False, "Het zijn dezelfde moleculen, andere fase"),
W("Bij condenseren komen de moleculen dichter bij elkaar.", True, "Damp wordt druppels"),
W("Sublimeren is de overgang van gas naar vast.", False, "Dat is rijpen; sublimeren is vast naar gas"),
W("Bij stollen gaan de moleculen langzamer bewegen.", True, "Minder beweging, ze zitten op een plek"),
W("Na het koken zijn er minder watermoleculen dan ervoor.", False, "Het aantal blijft gelijk"),
W("Verdampen en condenseren zijn elkaars tegenovergestelde.", True, "Vloeistof naar gas en gas naar vloeistof"),
I("Als het ijs is ____, zie je alleen nog water.", "gesmolten", "Smelten"),
I("Vloeibaar kaarsvet is bij afkoelen weer ____.", "gestold", "Stollen"),
I("De waterdamp is ontstaan doordat het water is ____.", "verdampt", "Verdampen"),
O("Wat verandert er bij verdampen met de afstand tussen de moleculen?", "groter/verder/toe", "De moleculen komen veel verder uit elkaar.", "Gas = ruim"),
])

toets(131, "2.1", "§2.1 Wat is een model?", "🧭", [
M("Wat verstaat een scheikundige onder een model?", "Een vereenvoudigde voorstelling", ["Een foto van een molecuul", "Een exacte kopie van de echte stof op schaal", "Een bewezen feit"], "Een model laat details weg"),
M("Waarom is een bolletjesmodel nuttig?", "Het verklaart en voorspelt wat je ziet", ["Het toont de echte vorm", "Het klopt in elk detail", "Het vervangt elk experiment in het lab"], "Verklaren én voorspellen"),
M("Welk voorbeeld is een model van iets wat te groot is om in één keer te zien?", "Een tekening van het zonnestelsel", ["Een foto van een watermolecuul", "Een echte planeet", "Een bolletjestekening van een gas in een fles"], "Ook voor heel grote dingen"),
M("Wat laat het bolletjesmodel weg?", "Details zoals vorm en kleur", ["Alle moleculen", "De beweging van de deeltjes", "Het verschil tussen vast en gas"], "Een model is versimpeld"),
M("Een leerling zegt: 'Het model voorspelt dat verwarmd water sneller gaat bewegen.' Wat kan hij daarnaast nog meer met het model?", "Gedrag van andere stoffen voorspellen", ["Losse moleculen zien", "Het experiment overslaan", "Alle stoffen precies nabootsen"], "Een goed model voorspelt ook"),
M("Een wegenkaart is ook een model. Waarom?", "Het geeft een versimpeld beeld", ["Het toont alle bomen", "Het is precies zo groot als het hele land", "Het is een luchtfoto"], "Details worden weggelaten"),
M("Wat doe je met een model als een waarneming er niet bij past?", "Je past het model aan", ["Je negeert de waarneming", "Je gooit de meting weg", "Je verandert de werkelijkheid"], "Modellen zijn niet definitief"),
M("Wat is het verschil tussen echt water en een model van water?", "Echte moleculen zijn geen gekleurde bolletjes", ["Het model is groter", "Het model bevat altijd meer moleculen dan water", "Er is geen verschil"], "Het model is een vereenvoudiging"),
M("Waarom tekenen scheikundigen vaak bolletjes?", "Het is simpel en legt genoeg uit", ["Moleculen zijn echt zichtbare bolletjes", "Het model klopt dan altijd", "Er bestaan geen andere vormen"], "Eenvoud is het doel"),
M("Welke eigenschap hoort bij elk model?", "Het is een vereenvoudiging", ["Het is gelijk aan de werkelijkheid", "Het laat geen detail weg", "Het wordt nooit bijgesteld"], "Elk model laat iets weg"),
W("Een model hoeft nooit aangepast te worden.", False, "Bij nieuwe waarnemingen pas je het model aan"),
W("Het bolletjesmodel verklaart waarnemingen op macroniveau.", True, "Het koppelt micro aan macro"),
W("Een model is dezelfde als de werkelijkheid.", False, "Het is een vereenvoudiging"),
W("Een model kan ook voor iets heel groots gelden.", True, "Zoals een zonnestelsel"),
W("Met een model kun je ook voorspellen.", True, "Dat is een groot voordeel"),
W("Een kaart van Nederland laat elke boom zien.", False, "Details worden weggelaten"),
I("Het zonnestelsel is heel groot, daarom bouw je een ____ op kleine schaal.", "schaalmodel", "Een model voor iets groots"),
I("Een bolletjesmodel gebruik je om waarnemingen te ____.", "verklaren", "Verklaren en voorspellen"),
I("Een kaart is een ____ weergave van een land.", "versimpelde", "Details vallen weg"),
O("Waarom is een model niet de werkelijkheid?", "versimpel/vereenvoudig/details/niet alles", "Het laat details weg.", "Het is een vereenvoudiging"),
])

toets(132, "2.1", "§2.1 Tekeningen lezen en toepassen", "🖼️", [
M("Een tekening toont één soort bolletjes die dicht bij elkaar liggen en rommelig zijn. Welke fase is dit?", "Vloeistof", ["Vaste stof", "Gas", "Een mengsel"], "Bij elkaar, geen vaste ordening"),
M("Een tekening toont twee soorten bolletjes door elkaar. Wat laat dit zien?", "Een mengsel", ["Een zuivere stof", "Een verbinding", "Een atoom"], "Twee soorten deeltjes"),
M("Een tekening toont bolletjes in nette rijen, dicht tegen elkaar. Welke fase?", "Vaste stof", ["Vloeistof", "Gas", "Mengsel"], "Geordend = vast"),
M("In een tekening van een gas staan de moleculen ver uit elkaar. Wat zeg je dan over de beweging?", "Ze vliegen rond en botsen soms", ["Ze staan stil", "Ze zitten vast", "Ze trillen op hun plek"], "Gas: vrij"),
M("Je schudt een flesje parfum open en iemand aan de andere kant ruikt het. Wat is het micro-verhaal?", "Parfummoleculen bewegen door de lucht", ["De vloeistof beweegt door de lucht", "De geur verandert in een gas zonder moleculen", "De parfum wordt een andere stof"], "Moleculen verplaatsen zich"),
M("Wat zie je niet op macroniveau?", "De beweging van één molecuul", ["De kleur van een stof", "Het kookpunt van een stof", "Of een stof vast is"], "Moleculen zijn micro"),
M("Een tekening toont nog steeds dezelfde bolletjes na verwarmen, maar verder uit elkaar. Wat is er veranderd?", "De fase", ["De stof", "De soort moleculen", "Het aantal atoomsoorten"], "Alleen afstand"),
M("Wat betekent: 'op macroniveau is het troebel'?", "Je kunt het met je ogen zien", ["Je ziet de moleculen", "Er zijn geen moleculen", "Het is een zuivere stof"], "Troebel is waarneembaar"),
M("Welke vraag beantwoord je op microniveau?", "Hoe bewegen de moleculen in deze stof?", ["Welke kleur heeft de stof?", "Wat is het kookpunt?", "Hoe ruikt de stof?"], "Moleculen = micro"),
M("Een model van een gas toont alle moleculen even groot en rond. Wat is daar de beperking van?", "Echte moleculen hebben verschillende vormen", ["Gasmoleculen zijn niet even groot als het model", "Gasmoleculen bewegen niet", "Gas heeft geen moleculen"], "Een model laat details weg"),
W("In een tekening van een vloeistof liggen de bolletjes ver uit elkaar.", False, "Dat is een gas"),
W("Twee soorten bolletjes door elkaar horen bij een mengsel.", True, "Meer dan één soort molecuul"),
W("Een tekening van een vaste stof toont bolletjes in een regelmatig patroon.", True, "Vast = geordend"),
W("In een gas bewegen de moleculen langzaam en zitten ze tegen elkaar.", False, "Ze zitten ver uit elkaar"),
W("Geur kun je alleen op microniveau verklaren, waarnemen doe je macro.", True, "Geur ruik je, de moleculen verklaren het"),
W("Moleculen kun je zien met je blote ogen als je goed kijkt.", False, "Ze zijn veel te klein"),
I("In een vaste stof zijn de moleculen netjes ____.", "geordend", "Geordend"),
I("Een troebele vloeistof is een ____ op macroniveau.", "waarneming", "Je ziet het"),
I("In een gas zit veel ____ tussen de moleculen.", "ruimte", "Ver uit elkaar"),
O("Waarom is een tekening van bolletjes een model?", "versimpel/vereenvoudig/details", "Het is een vereenvoudigde voorstelling.", "Het laat details weg"),
])

toets(133, "2.2", "§2.2 Zuivere stof of mengsel op microniveau", "🥤", [
M("Wat geldt voor een zuivere stof op microniveau?", "Alle moleculen zijn hetzelfde", ["Er zijn twee soorten moleculen", "Er zijn geen moleculen", "De moleculen verschillen per fase"], "Eén soort molecuul"),
M("Hoe herken je op een microtekening een mengsel?", "Er zijn meerdere soorten bolletjes", ["Alle bolletjes zijn hetzelfde", "Er is maar één bolletje", "Alle bolletjes zitten vast"], "Meer soorten"),
M("Welke stof is een mengsel?", "Cola", ["Gedestilleerd water", "Zuivere alcohol", "Suiker"], "Cola bevat veel soorten moleculen"),
M("Mag je van 'colamoleculen' spreken?", "Nee, cola bestaat uit verschillende soorten moleculen", ["Ja, cola is een zuivere stof", "Ja, alle cola-deeltjes zijn hetzelfde", "Nee, cola heeft geen moleculen"], "Cola is een mengsel"),
M("Waarom is lucht een mengsel?", "Lucht bevat verschillende soorten moleculen", ["Lucht bevat maar één soort molecuul", "Lucht is onzichtbaar", "Lucht is een gas"], "Stikstof, zuurstof, enzovoort"),
M("Suiker wordt in thee geroerd. Wat gebeurt er met de suikermoleculen?", "De suikermoleculen verspreiden zich tussen de watermoleculen", ["De suiker verandert in water", "De suikermoleculen verdwijnen", "De suiker wordt een atoom"], "Er ontstaat een mengsel"),
M("Welk bewijs op macroniveau wijst op een zuivere stof?", "Een vast kookpunt", ["Een kookbereik", "Een kleurverloop", "Een troebel uiterlijk"], "Zuivere stoffen hebben één kookpunt"),
M("Je ziet bij het koken van een vloeistof dat de temperatuur blijft stijgen. Wat vermoed je?", "Het is een mengsel", ["Het is een zuivere stof", "Het is een atoom", "Het is een metaal"], "Mengsel: kookbereik"),
M("Welke van deze vloeistoffen is een zuivere stof?", "Zuivere alcohol", ["Frisdrank", "Koffie", "Zeewater"], "Zuivere stof"),
M("Wat zie je op een tekening van een zuivere stof?", "Eén soort bolletjes", ["Twee soorten bolletjes", "Alleen losse atomen", "Geen bolletjes"], "Eén soort deeltje"),
W("Een mengsel kan bestaan uit twee of meer soorten moleculen.", True, "Dat is de definitie"),
W("Suikerwater is een zuivere stof.", False, "Het is een mengsel"),
W("Een zuivere stof heeft één soort moleculen.", True, "Overal hetzelfde"),
W("Je kunt altijd aan de kleur zien of iets zuiver is.", False, "Dat kun je niet altijd zien"),
W("Bij oplossen blijven de moleculen van de opgeloste stof bestaan.", True, "Ze verspreiden zich"),
W("Frisdrank bestaat op microniveau uit maar één soort molecuul.", False, "Het bevat water, suiker en meer"),
I("Suiker in water noem je een ____.", "oplossing", "Mengsel van stoffen"),
I("In lucht zit naast zuurstof vooral ____.", "stikstof", "Stikstofgas"),
I("Cola bevat naast water en suiker ook ____moleculen.", "fosforzuur", "Cola is een mengsel"),
O("Waarom is zeewater een mengsel?", "meer/verschillend/soort/zout", "Het bevat verschillende soorten deeltjes.", "Water en zout"),
])

toets(134, "2.2", "§2.2 Verbinding of niet-ontleedbare stof?", "⚗️", [
M("Wanneer noem je een stof een verbinding?", "Een stof met minstens twee atoomsoorten", ["Een stof met één atoomsoort", "Een mengsel van stoffen", "Een stof zonder moleculen"], "Meer dan één atoomsoort"),
M("Welke stof uit dit rijtje is een verbinding?", "Methaan (CH₄)", ["Zuurstof (O₂)", "Stikstof (N₂)", "Chloor (Cl₂)"], "Koolstof en waterstof"),
M("Waarom is O₂ geen verbinding?", "Er zit maar één atoomsoort in", ["Het is een gas", "Het bestaat uit twee atomen", "Het zit in de lucht"], "Eén atoomsoort"),
M("Hoeveel atoomsoorten zitten er in een molecuul water (H₂O)?", "2", ["1", "3", "4"], "Waterstof en zuurstof"),
M("Welke stof laat zich niet in andere stoffen splitsen?", "Waterstof", ["Water", "Ammoniak", "Methaan"], "Eén atoomsoort"),
M("Hoeveel atoomsoorten bevat ammoniak (NH₃)?", "2", ["1", "3", "4"], "Stikstof en waterstof"),
M("Wat heb je als je een stof ontleedt?", "Je maakt er andere stoffen van", ["Je maakt een mengsel", "Je maakt een atoom kleiner", "Je haalt de moleculen weg"], "Ontleden = splitsen in andere stoffen"),
M("Welke reeks bevat alleen niet-ontleedbare stoffen?", "Waterstof, zuurstof, stikstof", ["Water, waterstof, zuurstof", "Methaan, stikstof, zuurstof", "Ammoniak, chloor, zuurstof"], "Eén atoomsoort"),
M("Je ziet in een formule C₂H₆O. Hoeveel atoomsoorten zijn dit?", "3", ["2", "6", "9"], "Koolstof, waterstof, zuurstof; de cijfers tellen atomen"),
M("Welke van deze stoffen heeft alleen atomen van één soort?", "Stikstof (N₂)", ["Koolstofdioxide (CO₂)", "Water (H₂O)", "Ammoniak (NH₃)"], "Eén atoomsoort"),
W("Chloorgas (Cl₂) bestaat uit twee atomen en is een verbinding.", False, "Eén atoomsoort"),
W("Elke stof met twee atomen per molecuul is een verbinding.", False, "O₂ heeft twee atomen maar één atoomsoort"),
W("CO₂ is een verbinding.", True, "Koolstof en zuurstof"),
W("Water is een verbinding.", True, "Twee atoomsoorten"),
W("Een niet-ontleedbare stof heeft altijd twee atoomsoorten.", False, "Eén atoomsoort"),
W("Een verbinding kan in andere stoffen worden gesplitst.", True, "In stoffen met minder atoomsoorten"),
I("Koolstofdioxide bestaat uit zuurstof en ____.", "koolstof", "C en O"),
I("Het aantal atoomsoorten in glucose, C₆H₁₂O₆, is ____.", "drie", "Koolstof, waterstof, zuurstof", 0),
I("Waterstof kun je niet ____ in andere stoffen.", "ontleden", "Eén atoomsoort"),
O("Waarom hoort stikstofgas niet bij de verbindingen?", "één/een/1/enkel", "Er zit maar één atoomsoort in.", "N₂ bestaat alleen uit N"),
])

toets(135, "2.2", "§2.2 Molecuulmodellen en kleuren", "🎨", [
M("Welke kleur heeft een waterstofatoom in een molecuulmodel?", "Wit", ["Zwart", "Rood", "Blauw"], "H = wit"),
M("Welke kleur heeft een zuurstofatoom in een molecuulmodel?", "Rood", ["Wit", "Zwart", "Groen"], "O = rood"),
M("Welke kleur heeft een koolstofatoom in een molecuulmodel?", "Zwart", ["Wit", "Rood", "Blauw"], "C = zwart"),
M("Hoe zijn de atomen in het space-filling model getekend?", "Tegen elkaar aan", ["Met stokjes aan elkaar", "Ver uit elkaar", "Als losse deeltjes"], "De bollen raken elkaar"),
M("Hoe zijn de atomen in het ball-stickmodel verbonden?", "Met stokjes", ["Ze raken elkaar", "Ze staan los", "Ze zijn aan elkaar gesmolten"], "Stokjes laten zien wat verbonden is"),
M("Welk model laat het beste zien welke atomen aan elkaar vastzitten?", "Het ball-stickmodel", ["Het space-filling model", "Het deeltjesmodel", "Het fasemodel"], "Je ziet de stokjes"),
M("Een molecuulmodel toont één zwart bolletje met vier witte bolletjes eraan. Wat is dit?", "CH₄", ["H₂O", "CO₂", "NH₃"], "Eén C en vier H"),
M("Een model toont één rood en twee witte bolletjes. Welke stof is dit?", "Water", ["Koolstofdioxide", "Methaan", "Ammoniak"], "O met twee H"),
M("Waarom zijn kleuren in molecuulmodellen handig?", "Je ziet direct welke atoomsoort het is", ["Moleculen hebben die kleuren echt", "Het model wordt er sterker van", "Je ziet dan de grootte"], "Afspraak, geen werkelijkheid"),
M("Zijn de kleuren in een molecuulmodel de echte kleuren van atomen?", "Nee, het is een afspraak", ["Ja, atomen hebben die kleuren echt", "Ja, maar alleen koolstof", "Alleen bij gassen"], "Afspraak"),
W("In een space-filling model staan de atomen los van elkaar.", False, "Ze raken elkaar"),
W("Een rode bol in een molecuulmodel is een waterstofatoom.", False, "Rood is zuurstof, waterstof is wit"),
W("Een zwarte bol in een molecuulmodel is een koolstofatoom.", True, "C = zwart"),
W("Een rode bol is een stikstofatoom.", False, "Rood is zuurstof"),
W("Het ball-stickmodel laat de verbindingen zien met stokjes.", True, "Dat is de naam"),
W("Een molecuulmodel is een model, dus het laat details weg.", True, "Ook molecuulmodellen vereenvoudigen"),
I("Hoeveel atomen heeft een watermolecuul?", "3", "Eén O en twee H"),
I("Een molecuul methaan heeft één C-atoom en ____ H-atomen.", "4", "CH₄"),
I("Hoeveel atoomsoorten zitten er in een watermolecuul?", "2", "Waterstof en zuurstof"),
O("Waarom gebruik je het ball-stickmodel voor een groot molecuul?", "stok/verbind/zien/welke", "Je ziet welke atomen aan elkaar vastzitten.", "Stokjes laten verbindingen zien"),
])

toets(136, "2.2", "§2.2 Losse atomen: metalen en edelgassen", "🪙", [
M("Waaruit bestaat een stuk koper op microniveau?", "Losse koperatomen", ["Kopermoleculen", "Koperdruppels", "Paren koperatomen"], "Metalen: losse atomen"),
M("Waaruit bestaat het edelgas helium?", "Losse heliumatomen", ["Heliummoleculen met twee atomen", "Heliumdruppels", "Heliumverbindingen"], "Edelgassen: losse atomen"),
M("In een reactievergelijking staat een losse N. Wat is dat?", "Eén stikstofatoom", ["Een stikstofmolecuul", "De stof stikstof", "Twee stikstofatomen"], "N₂ is de stof"),
M("Welke stof bestaat niet uit moleculen?", "IJzer", ["Water", "Methaan", "Zuurstof"], "Metaal"),
M("Wat is de uitspraak die klopt?", "Niet alle stoffen bestaan uit moleculen", ["Alle stoffen bestaan uit moleculen", "Moleculen bestaan niet", "Alleen gassen bestaan uit moleculen"], "Metalen en edelgassen niet"),
M("Welke reeks bevat alleen stoffen met losse atomen?", "Goud, zilver, neon", ["Water, goud, neon", "Zuurstof, zilver, neon", "Goud, stikstof, neon"], "Metalen en edelgas"),
M("Argon staat in groep 18. Hoe zit argongas in elkaar?", "Het bestaat uit losse argonatomen", ["Het bestaat uit argonmoleculen", "Het bestaat uit argondruppels", "Het bestaat uit een verbinding"], "Edelgas"),
M("Wat betekent N₂ in vergelijking met N?", "N₂ is een molecuul, N is één atoom", ["N₂ is een atoom, N is een molecuul", "Beide zijn een molecuul", "Beide zijn een atoom"], "Index telt atomen in één molecuul"),
M("Waarom spreek je bij een stuk aluminium niet van 'aluminiummoleculen'?", "Aluminium bestaat uit losse atomen", ["Aluminium is een gas", "Aluminium bestaat uit mengsels", "Aluminium is een verbinding"], "Metaal"),
M("Je hebt een ballon met neon. Wat vind je op microniveau?", "Losse neonatomen", ["Neonmoleculen met drie atomen", "Paren neonatomen", "Neondruppels"], "Edelgas"),
W("Een stuk zilver bestaat uit zilvermoleculen.", False, "Metalen bestaan uit losse atomen"),
W("In een ballon met argon vliegen losse atomen rond.", True, "Edelgas"),
W("Elke stof bestaat uit moleculen.", False, "Metalen en edelgassen niet"),
W("Een losse N in een vergelijking staat voor één atoom.", True, "Atoom, geen stof"),
W("Helium bestaat uit moleculen met twee atomen.", False, "Losse atomen"),
W("IJzer bestaat uit losse atomen.", True, "Metaal"),
I("Een deeltje helium bestaat uit ____ atoom.", "1|één|een", "Losse atomen"),
I("Neon, argon en helium heten samen de ____.", "edelgassen", "Groep 18"),
I("Een blikje van tin bestaat uit losse ____atomen.", "tin", "Metaal"),
O("Waarom bestaat een stuk koper niet uit moleculen?", "atoom/atomen/los", "Een metaal bestaat uit losse atomen.", "Geen moleculen"),
])

toets(137, "2.2", "§2.2 Eindtoets: alles door elkaar", "🎯", [
M("Welke van deze vier stoffen bestaat uit meerdere atoomsoorten?", "Ammoniak (NH₃)", ["Waterstof (H₂)", "Zuurstof (O₂)", "Stikstof (N₂)"], "Twee atoomsoorten"),
M("Hoeveel atoomsoorten zitten in C₂H₆O?", "3", ["2", "6", "9"], "Koolstof, waterstof, zuurstof"),
M("Welke atoomsoort stelt een zwarte bol voor in de modellen?", "Koolstof", ["Waterstof", "Zuurstof", "Stikstof"], "C zwart"),
M("Wat zie je in een space-filling model niet?", "Stokjes tussen de atomen", ["De atomen zelf", "De kleuren van de atomen", "De vorm van het molecuul"], "Bollen raken elkaar"),
M("Je hebt een bakje zuivere stof. Wat zeg je over de moleculen erin?", "Ze zijn allemaal hetzelfde", ["Ze hebben allemaal een andere vorm", "Ze verschillen in het aantal atoomsoorten", "Ze zijn allemaal losse atomen"], "Eén soort molecuul"),
M("Waaruit bestaat het metaal lood?", "Losse atomen", ["Moleculen", "Druppels", "Mengsels"], "Metaal"),
M("Wat doen de deeltjes in een stuk ijs?", "Ze trillen op hun plek", ["Ze staan stil", "Ze vliegen rond", "Ze glijden langs elkaar"], "Vast"),
M("Wat gebeurt er bij een botsing tussen twee gasmoleculen?", "Ze kaatsen terug", ["Ze blijven plakken", "Ze smelten samen", "Ze verdwijnen"], "Gas botst"),
M("Welke fase-overgang is van gas naar vloeistof?", "Condenseren", ["Sublimeren", "Smelten", "Rijpen"], "Damp wordt druppels"),
M("Wat is waar over een model?", "Het laat details weg", ["Het is de werkelijkheid", "Het is altijd compleet", "Het hoeft nooit te veranderen"], "Vereenvoudigd"),
W("Zuurstofgas (O₂) is een verbinding.", False, "Eén atoomsoort"),
W("Methaan is een verbinding.", True, "Koolstof en waterstof"),
W("Een losse N in een reactievergelijking is één atoom.", True, "Atoom"),
W("Zuivere stoffen bestaan altijd uit moleculen.", False, "Metalen en edelgassen niet"),
W("In een ball-stickmodel zitten stokjes tussen de bollen.", True, "Verbindingen"),
W("Een gas staat op microniveau stil.", False, "De moleculen vliegen rond"),
I("In totaal tel je in CH₄ ____ atomen.", "5", "Eén C en vier H"),
I("Ammoniak kun je ____ in stikstof en waterstof.", "ontleden", "Twee atoomsoorten"),
I("Een vloeistof wordt vast. Die overgang heet ____.", "stollen", "Faseovergang"),
O("Waarom is chloorgas (Cl₂) geen verbinding?", "één/1/enkel/slechts", "Er is maar één atoomsoort.", "H₂ bestaat alleen uit H"),
])


def main():
    paden = {nr: os.path.join(B.ROOT, f"examen_h2_{nr}.js") for nr in T}
    assert not any(os.path.exists(p) for p in paden.values()) or "--dry" in os.sys.argv, "toets bestaat al — nooit overschrijven"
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
            f.write("/* Examen conform DURU ENGINE_SPEC (HAVO 3 Scheikunde H2) — gegenereerd door tools/gen_scheikunde_h2_paragraaf_128_137.py */\n")
            f.write("DURU.registerExamen(" + json.dumps(ex, ensure_ascii=False, indent=2) + ");\n")
        print(nr, "langste %d/%d" % B.langste_aandeel(vr))


if __name__ == "__main__":
    main()
