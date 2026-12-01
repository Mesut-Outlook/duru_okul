#!/usr/bin/env python3
"""Frans H2 · oefentoetsen naar de oefentoets 'chapitre 2 3havo' (inbox/2026-2027/frans/Frans_H2_Deneme sinavi).
Stof: à/de + bepaald lidwoord, regelmatige werkwoorden op -ir (présent + passé composé).
Duru's fouten op het blad: nous grandons, vous réfléchiez, les enfants grandit, ils remplent, mes parents a choissent,
passé composé zonder voltooid deelwoord → meervoud (-issons/-issez/-issent) en 'ont + -i' krijgen extra gewicht.

  python3 tools/gen_frans_h2_oefentoets.py         → havo3/frans/js/data/examen_81.js … examen_100.js
invul = exact:true (anders telt 'finis' goed in 'finissons').  2026-12-01
"""
import json, random, re, glob, os, unicodedata

D = os.path.join(os.path.dirname(__file__), '..', 'havo3', 'frans', 'js', 'data')
EERSTE = 81

def kaal(s): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s)).strip().lower()
def zonder_accent(s): return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')
def alts(a):
    z = zonder_accent(a)
    return a if z == a else f"{a}|{z}"

GEZIEN = set()
for f in glob.glob(os.path.join(D, '*.js')):
    if re.search(r'examen_(8[1-9]|9\d|100)\.js$', f): continue
    for m in re.finditer(r'"vraag":\s*"((?:[^"\\]|\\.)*)"', open(f, encoding='utf-8').read()):
        GEZIEN.add(kaal(json.loads('"' + m.group(1) + '"')))

# ---------- à / de + bepaald lidwoord ----------
# (woord, geslacht m/f/v/p, NL)  v = begint met klinker of stomme h → l'
PLAATS = [
    ("cinéma", "m", "de bioscoop"), ("parc", "m", "het park"), ("musée", "m", "het museum"),
    ("collège", "m", "school"), ("stade", "m", "het stadion"), ("supermarché", "m", "de supermarkt"),
    ("marché", "m", "de markt"), ("théâtre", "m", "het theater"), ("zoo", "m", "de dierentuin"),
    ("club de foot", "m", "de voetbalclub"), ("centre-ville", "m", "het centrum"), ("concert", "m", "het concert"),
    ("piscine", "f", "het zwembad"), ("plage", "f", "het strand"), ("bibliothèque", "f", "de bibliotheek"),
    ("boulangerie", "f", "de bakkerij"), ("gare", "f", "het station"), ("mer", "f", "de zee"),
    ("montagne", "f", "de bergen"), ("cantine", "f", "de kantine"), ("pharmacie", "f", "de apotheek"),
    ("fête", "f", "het feest"), ("campagne", "f", "het platteland"),
    ("école", "v", "school"), ("hôpital", "v", "het ziekenhuis"), ("hôtel", "v", "het hotel"),
    ("aéroport", "v", "het vliegveld"), ("église", "v", "de kerk"), ("épicerie", "v", "de kruidenier"),
    ("université", "v", "de universiteit"), ("office de tourisme", "v", "de VVV"), ("arrêt de bus", "v", "de bushalte"),
    ("magasins", "p", "de winkels"), ("cours de danse", "p", "de danslessen"), ("Pays-Bas", "p", "Nederland"),
    ("concerts", "p", "de concerten"),
]
PERSOON = [
    ("garçon", "m", "de jongen"), ("professeur", "m", "de leraar"), ("voisin", "m", "de buurman"),
    ("directeur", "m", "de directeur"), ("boulanger", "m", "de bakker"), ("médecin", "m", "de dokter"),
    ("fille", "f", "het meisje"), ("professeure", "f", "de lerares"), ("voisine", "f", "de buurvrouw"),
    ("directrice", "f", "de directrice"), ("boulangère", "f", "de bakkersvrouw"),
    ("élève", "v", "de leerling"), ("enfant", "v", "het kind"), ("ami", "v", "de vriend"),
    ("amie", "v", "de vriendin"), ("entraîneur", "v", "de trainer"), ("oncle", "v", "de oom"),
    ("parents", "p", "de ouders"), ("enfants", "p", "de kinderen"), ("voisins", "p", "de buren"),
    ("élèves", "p", "de leerlingen"), ("filles", "p", "de meisjes"), ("joueurs", "p", "de spelers"),
]
SPORT = [("foot", "m"), ("tennis", "m"), ("basket", "m"), ("volley", "m"), ("badminton", "m"), ("ping-pong", "m"),
         ("pétanque", "f"), ("cartes", "p"), ("jeux vidéo", "p"), ("échecs", "p")]
LW = {"m": "le", "f": "la", "v": "l'", "p": "les"}
VORM = {"à": {"m": "au", "f": "à la", "v": "à l'", "p": "aux"}, "de": {"m": "du", "f": "de la", "v": "de l'", "p": "des"}}
PLAUS = {"à": {"m": ["à le", "à", "aux"], "f": ["au", "aux", "à le"], "v": ["à la", "au", "aux"], "p": ["à les", "au", "à la"]},
         "de": {"m": ["de le", "de", "des"], "f": ["du", "des", "de le"], "v": ["de la", "du", "des"], "p": ["de les", "du", "de la"]}}
FOUT = {"à": {"m": "à le", "f": "à la", "v": "à l'", "p": "à les"}, "de": {"m": "de le", "f": "de la", "v": "de l'", "p": "de les"}}

# (template FR, NL-template of None, toegestane geslachten, bron)  {x} = woord, {nl} = NL
A_PLAATS = [("Je vais ___ {x}.", "Ik ga naar {nl}.", "mfvp"), ("Nous sommes ___ {x}.", None, "mfvp"),
            ("Tu vas ___ {x} après les cours ?", "Ga jij na school naar {nl}?", "mfvp"), ("On se retrouve ___ {x} à quatre heures.", None, "mfv"),
            ("Ils vont ___ {x} samedi.", "Zij gaan zaterdag naar {nl}.", "mfvp"), ("Vous allez ___ {x} demain ?", None, "mfvp"),
            ("Je reste ___ {x} tout l'après-midi.", None, "mfv"), ("Mes amis sont ___ {x}.", None, "mfvp")]
A_PERSOON = [("Elle parle ___ {x}.", "Zij praat met {nl}.", "mfvp"), ("Je donne le livre ___ {x}.", "Ik geef het boek aan {nl}.", "mfvp"),
             ("Tu poses une question ___ {x}.", None, "mfvp"), ("Nous écrivons un message ___ {x}.", None, "mfvp"),
             ("Il téléphone ___ {x}.", "Hij belt {nl}.", "mfvp")]
A_SPORT = [("Je joue ___ {x} avec mes amis.", None), ("Nous jouons ___ {x} le mercredi.", None), ("Tu joues ___ {x} ce week-end ?", None)]
D_PLAATS = [("Elle revient ___ {x}.", "Zij komt terug van {nl}.", "mfvp"), ("J'habite près ___ {x}.", "Ik woon dichtbij {nl}.", "mfvp"),
            ("Le chat dort à côté ___ {x}.", "De kat slaapt naast {nl}.", "mfvp"), ("Nous sortons ___ {x} à six heures.", None, "mfv"),
            ("C'est l'entrée ___ {x}.", "Dat is de ingang van {nl}.", "mfv"), ("Il y a un café en face ___ {x}.", None, "mfvp"),
            ("Ils rentrent ___ {x} à pied.", None, "mfvp")]
D_PERSOON = [("C'est le sac ___ {x}.", "Het is de tas van {nl}.", "mfvp"), ("Voici la voiture ___ {x}.", "Hier is de auto van {nl}.", "mfvp"),
             ("C'est le livre ___ {x}.", "Het is het boek van {nl}.", "mfvp"), ("J'aime bien le chien ___ {x}.", None, "mfvp"),
             ("Où est le vélo ___ {x} ?", "Waar is de fiets van {nl}?", "mfvp"), ("C'est la maison ___ {x}.", None, "mfvp"),
             ("Tu as le numéro ___ {x} ?", None, "mfvp")]

def lw_uitleg(prep, x, g):
    vorm = VORM[prep][g]
    reden = {"m": f"{x} is mannelijk (le {x})", "f": f"{x} is vrouwelijk (la {x})",
             "v": f"{x} begint met een klinker of stomme h (l'{x})", "p": f"{x} is meervoud (les {x})"}[g]
    samen = {"m": f"{prep} + le wordt <b>{vorm}</b>", "p": f"{prep} + les wordt <b>{vorm}</b>",
             "f": f"{prep} + la blijft <b>{vorm}</b>", "v": f"{prep} + l' blijft <b>{vorm}</b>"}[g]
    return f"{samen}: {reden}."

ZINNEN = set(); TPL = {}
def lw_item(rng, prep, bron):
    if prep == "à" and bron == "sport":
        t, _ = rng.choice(A_SPORT); x, g = rng.choice(SPORT); nl = None
    else:
        lijst = {("à", "plaats"): A_PLAATS, ("à", "persoon"): A_PERSOON, ("de", "plaats"): D_PLAATS, ("de", "persoon"): D_PERSOON}[(prep, bron)]
        t, tnl, gs = rng.choice(lijst)
        x, g, nl = rng.choice([w for w in (PLAATS if bron == "plaats" else PERSOON) if w[1] in gs])
        if t.startswith("C'est l'entrée") and x in ("fête", "concert", "marché", "campagne", "montagne", "mer", "plage"): return None
    if TPL.get(t, 0) >= 3: return None
    LAATST.append(("zin", t, x)); LAATST.append(("tpl", t))
    return dict(prep=prep, t=t, x=x, g=g, nl=nl, tnl=(tnl if bron != "sport" else None))

def zin(it, vorm):
    return it["t"].replace("___", vorm).replace("{x}", it["x"]).replace("' ", "'")

def q_lw_inv(rng, prep, bron, hint=None):
    it = lw_item(rng, prep, bron)
    if not it: return None
    g, x = it["g"], it["x"]
    hint = hint or rng.choice(["combi", "lw"])
    h = f"({prep} + {LW[g]})" if hint == "combi" else (f"({LW[g]}{x})" if g == "v" else f"({LW[g]} {x})")
    vraag = f"Vul in: {it['t'].replace('{x}', x)} <i>{h}</i>"
    return dict(type="invul", vraag=vraag, antwoord=alts(VORM[prep][g]), exact=True,
                uitleg=f"{lw_uitleg(prep, x, g)} → <i>{zin(it, VORM[prep][g])}</i>"), {VORM[prep][g]}

def mc(rng, vraag, goed, fout, uitleg):
    opts = [goed] + fout
    rng.shuffle(opts)
    return dict(type="mc", vraag=vraag, opties=opts, antwoord=opts.index(goed), uitleg=uitleg)

def q_lw_mc(rng, prep, bron, gemengd=False):
    it = lw_item(rng, prep, bron)
    if not it: return None
    g, x = it["g"], it["x"]
    goed = VORM[prep][g]
    if gemengd:
        ander = "de" if prep == "à" else "à"
        fout = [VORM[ander][g]] + rng.sample(PLAUS[prep][g], 2)
    else:
        fout = list(PLAUS[prep][g])
    vraag = f"Kies: {it['t'].replace('{x}', x)}"
    return mc(rng, vraag, goed, fout, f"{lw_uitleg(prep, x, g)} → <i>{zin(it, goed)}</i>"), set()

def q_lw_wow(rng, prep, bron):
    it = lw_item(rng, prep, bron)
    if not it: return None
    g, x = it["g"], it["x"]
    goed = VORM[prep][g]
    juist = rng.random() < 0.45
    if juist: vorm = goed
    else:
        vorm = rng.choice(PLAUS[prep][g])
    z = zin(it, vorm)
    u = ("Waar. " if juist else f"Onwaar. Het moet zijn: <i>{zin(it, goed)}</i> ") + lw_uitleg(prep, x, g)
    return dict(type="waaronwaar", vraag=f"Deze zin is goed: <i>{z}</i>", antwoord=juist, uitleg=u), set()

def q_lw_nl(rng, prep, bron):
    it = lw_item(rng, prep, bron)
    if not it or not it["tnl"]: return None
    g, x = it["g"], it["x"]
    goed = zin(it, VORM[prep][g])
    ander = "de" if prep == "à" else "à"
    fout = [zin(it, VORM[ander][g])] + [zin(it, f) for f in rng.sample(PLAUS[prep][g], 2)]
    vraag = f"Welke Franse zin is goed?<br><i>{it['tnl'].format(nl=it['nl'])}</i>"
    return mc(rng, vraag, goed, fout, lw_uitleg(prep, x, g)), set()

BEGRIP = [
    lambda r: mc(r, "Wat wordt <b>à + le</b>?", "au", ["à le", "aux", "du"], "à + le wordt samengevoegd tot <b>au</b> (je vais au cinéma)."),
    lambda r: mc(r, "Wat wordt <b>de + les</b>?", "des", ["de les", "du", "aux"], "de + les wordt samengevoegd tot <b>des</b> (le chien des voisins)."),
    lambda r: mc(r, "Waarom schrijf je <i>à l'école</i> en niet <i>à la école</i>?", "école begint met een klinker",
                 ["école is mannelijk", "école is meervoud", "na à mag nooit la staan"],
                 "Voor een klinker of stomme h wordt le/la → <b>l'</b>; à + l' blijft <b>à l'</b>."),
    lambda r: dict(type="waaronwaar", vraag="<b>à + la</b> blijft gewoon <b>à la</b>: er wordt niets samengevoegd.", antwoord=True,
                   uitleg="Waar. Alleen à + le (au) en à + les (aux) worden samengevoegd; à la en à l' blijven."),
    lambda r: dict(type="waaronwaar", vraag="<b>de + le</b> blijft gewoon <b>de le</b>.", antwoord=False,
                   uitleg="Onwaar. de + le wordt samengevoegd tot <b>du</b> (l'entrée du collège)."),
    lambda r: mc(r, "Of je au, à la, à l' of aux gebruikt, hangt af van …", "het woord dat erachter komt",
                 ["het werkwoord ervoor", "het onderwerp van de zin", "de tijd van de zin"],
                 "Kijk naar het woord erachter: mannelijk, vrouwelijk, klinker of meervoud?"),
    lambda r: mc(r, "Wat wordt <b>de + l'</b>?", "de l'", ["du", "des", "de la"], "de + l' blijft <b>de l'</b> (le jeu de l'enfant)."),
    lambda r: dict(type="waaronwaar", vraag="<b>à + les</b> wordt <b>aux</b>.", antwoord=True,
                   uitleg="Waar. à + les → <b>aux</b> (il va aux matchs)."),
]

# ---------- werkwoorden op -ir ----------
WW = {"finir": "eindigen / afmaken", "choisir": "kiezen", "réussir": "slagen (voor)", "remplir": "(in)vullen",
      "grandir": "groeien", "réfléchir": "nadenken", "rougir": "blozen"}
AANV = {
    "finir": ["le travail", "le livre", "l'exercice en dix minutes", "le repas", "la leçon",
              "le puzzle ensemble", "le match", "le projet", "la vaisselle", "le gâteau"],
    "choisir": ["un cadeau pour la fête", "un film", "une glace à la fraise", "le restaurant", "une activité",
                "un sport", "la musique de la fête", "un livre à la bibliothèque", "une couleur", "le menu du jour"],
    "réussir": ["l'examen de français", "le test de maths", "l'exercice facilement", "le contrôle", "le permis",
                "la recette du gâteau", "le saut en longueur", "l'interro d'anglais", "le concours de danse", "la photo"],
    "remplir": ["les bouteilles d'eau", "le formulaire", "le questionnaire", "le verre de lait", "le sac de sport",
                "la fiche d'inscription", "le seau d'eau", "la piscine gonflable", "le frigo", "la grille du jeu"],
    "grandir": ["très vite", "dans une grande ville", "à la campagne", "vite", "dans un petit village",
                "près de la mer", "en Belgique", "beaucoup", "aux Pays-Bas", "sans problème"],
    "réfléchir": ["avant de répondre", "à la question du professeur", "longtemps", "au problème", "à l'exercice",
                  "à un cadeau", "à la fête", "avant de choisir", "au voyage", "en silence"],
    "rougir": ["facilement", "devant la classe", "très vite", "quand le prof pose une question", "pendant l'exposé",
               "à la fête", "au théâtre", "pour un rien", "devant le jury", "de plaisir"],
}
# (onderwerp, persoon-index 0..5)  0 je 1 tu 2 il 3 nous 4 vous 5 ils
OND = [("Je", 0), ("Tu", 1), ("Il", 2), ("Elle", 2), ("On", 2), ("Léa", 2), ("Mon frère", 2),
       ("Nous", 3), ("Ma sœur et moi, nous", 3), ("Vous", 4), ("Ils", 5), ("Elles", 5), ("Mes amis", 5),
       ("Les enfants", 5), ("Mes parents", 5), ("Les élèves", 5)]
MV = [o for o in OND if o[1] >= 3]
UIT = ["is", "is", "it", "issons", "issez", "issent"]
AVOIR = ["ai", "as", "a", "avons", "avez", "ont"]
PNAAM = ["je", "tu", "il/elle/on", "nous", "vous", "ils/elles"]

def pres(ww, p): return ww[:-2] + UIT[p]
def pc(ww, p): return f"{AVOIR[p]} {ww[:-2]}i"
def klein(o): return o if o == "Léa" else o[0].lower() + o[1:]
def je(o, vorm): return "J'" if o == "Je" and vorm[0] in "aeiouéè" else o + " "

LAATST = []
GEBRUIKT = set()   # (soort, ww, aanvulling): elke combinatie één keer per vraagtype (anders KOPYA)
def kies(rng, soort, meervoud=False, ww=None):
    for _ in range(200):
        w = ww or rng.choice(list(WW))
        a = rng.choice(AANV[w])
        if (soort, w, a) in GEBRUIKT or ("zin", w, a) in ZINNEN: continue
        o, p = rng.choice(MV if meervoud or rng.random() < 0.55 else OND)
        if o == "Je" and soort.startswith("C"): pass
        LAATST.append((soort, w, a)); LAATST.append(("zin", w, a))
        return w, a, o, p
    raise RuntimeError("pool op")

def pres_uitleg(w, p, o):
    return f"{w} → stam <b>{w[:-2]}</b> + uitgang <b>-{UIT[p]}</b> bij {PNAAM[p]}" + (f" ({o} = {PNAAM[p]})" if o.lower() not in PNAAM[p].split('/') and not o.endswith("nous") else "") + f": <b>{pres(w, p)}</b>."

def q_p_inv(rng, meervoud=False):
    w, a, o, p = kies(rng, "Pinv", meervoud)
    v = pres(w, p)
    return dict(type="invul", vraag=f"Présent: ({w}) {o} ___ {a}.", antwoord=alts(v), exact=True,
                uitleg=pres_uitleg(w, p, o) + f" → <i>{o} {v} {a}.</i>"), {v}

def pres_fout(w, p):
    st = w[:-2]
    pool = {pres(w, q) for q in range(6)} | {st + "ons", st + "ez", st + "ent", st + "it"}
    if w == "réfléchir": pool.add("réfléchiez")
    pool.discard(pres(w, p))
    return pool

def q_p_mc(rng, meervoud=False):
    w, a, o, p = kies(rng, "Pmc", meervoud)
    goed = pres(w, p)
    pool = sorted(pres_fout(w, p))
    voorkeur = [f for f in pool if f in (w[:-2] + {3: "ons", 4: "ez", 5: "ent"}.get(p, "it"), w[:-2] + "it", pres(w, 5), pres(w, 3))]
    fout = (voorkeur + rng.sample(pool, len(pool)))
    fout = list(dict.fromkeys(fout))[:3]
    return mc(rng, f"Welke vorm is goed? ({w}, présent)<br>{o} ___ {a}.", goed, fout,
              pres_uitleg(w, p, o)), set()

def q_p_wow(rng):
    w, a, o, p = kies(rng, "Pwow")
    goed = pres(w, p)
    juist = rng.random() < 0.45
    vorm = goed if juist else rng.choice(sorted(pres_fout(w, p)))
    u = ("Waar. " if juist else f"Onwaar. Het moet zijn: <i>{o} {goed} {a}.</i> ") + pres_uitleg(w, p, o)
    return dict(type="waaronwaar", vraag=f"Deze zin is goed: <i>{o} {vorm} {a}.</i>", antwoord=juist, uitleg=u), set()

def q_p_ond(rng):
    w, a, _, _ = kies(rng, "Pond")
    p = rng.choice([1, 2, 3, 4, 5])
    vorm = pres(w, p)
    goed = {1: "Tu", 2: "Il", 3: "Nous", 4: "Vous", 5: "Ils"}[p]
    fout = [x for x in ["Je", "Il", "Nous", "Vous", "Ils"] if x != goed and not (p == 1 and x == "Je")][:3] if p != 1 else ["Il", "Nous", "Ils"]
    fout = rng.sample([x for x in ["Il", "Nous", "Vous", "Ils"] if x != goed], 3) if p != 1 else fout
    return mc(rng, f"Welk onderwerp past bij deze vorm?<br>___ {vorm} {a}.", goed, fout,
              f"De uitgang <b>-{UIT[p]}</b> hoort bij {PNAAM[p]}: <i>{goed} {vorm} {a}.</i>"), set()

TIJD_PC = ["Hier,", "Hier soir,", "La semaine dernière,", "Samedi dernier,", "Ce matin,", "L'année dernière,"]
TIJD_GR = ["L'année dernière,", "Cet été,", "Pendant les vacances,"]
TIJD_PR = ["Maintenant,", "Tous les jours,", "D'habitude,", "Aujourd'hui,", "Chaque semaine,"]

def pc_uitleg(w, p):
    return f"passé composé = avoir ({AVOIR[p]}) + voltooid deelwoord op <b>-i</b>: {w} → <b>{w[:-2]}i</b>."

def q_c_inv(rng):
    w, a, o, p = kies(rng, "Cinv", meervoud=rng.random() < 0.5)
    t = rng.choice(TIJD_GR if w == "grandir" else TIJD_PC)
    v = pc(w, p)
    oo = klein(o)
    if o == "Je":
        zin_ = f"{t} j'___ {a}."; ans = alts(v) + "|" + alts("j'" + v)
        vol = f"{t} j'{v} {a}."
    else:
        zin_ = f"{t} {oo} ___ {a}."; ans = alts(v); vol = f"{t} {oo} {v} {a}."
    return dict(type="invul", vraag=f"Passé composé: ({w}) {zin_}", antwoord=ans, exact=True,
                uitleg=pc_uitleg(w, p) + f" → <i>{vol}</i>"), {v}

def pc_fout(w, p):
    pp = w[:-2] + "i"
    return [f"{AVOIR[p]} {pp}t", f"{AVOIR[p]} {pp}s", f"{AVOIR[2 if p == 5 else 5]} {pp}", f"{AVOIR[p]} {w[:-2]}é"]

def q_c_mc(rng):
    w, a, o, p = kies(rng, "Cmc", meervoud=rng.random() < 0.6)
    t = rng.choice(TIJD_GR if w == "grandir" else TIJD_PC)
    goed = pc(w, p)
    fout = list(dict.fromkeys(f for f in pc_fout(w, p) if f != goed))
    fout = rng.sample(fout, 3)
    oo = klein(o)
    if o == "Je": oo = "j'"
    zin_ = f"{t} {oo}{'' if o == 'Je' else ' '}___ {a}."
    return mc(rng, f"Welke vorm is goed? ({w}, passé composé)<br>{zin_}", goed, fout, pc_uitleg(w, p)), set()

def q_c_wow(rng):
    w, a, o, p = kies(rng, "Cwow")
    t = rng.choice(TIJD_GR if w == "grandir" else TIJD_PC)
    goed = pc(w, p)
    juist = rng.random() < 0.45
    vorm = goed if juist else rng.choice(pc_fout(w, p))
    def z(vv):
        if o == "Je": return f"{t} j'{vv} {a}."
        oo = klein(o)
        return f"{t} {oo} {vv} {a}."
    u = ("Waar. " if juist else f"Onwaar. Het moet zijn: <i>{z(goed)}</i> ") + pc_uitleg(w, p)
    return dict(type="waaronwaar", vraag=f"Deze zin is goed: <i>{z(vorm)}</i>", antwoord=juist, uitleg=u), set()

def q_c_tijd(rng):
    w, a, o, p = kies(rng, "Ctijd", meervoud=rng.random() < 0.6, ww=rng.choice([x for x in WW if x != "grandir"]))
    if o == "Je": o, p = "Nous", 3
    oo = klein(o)
    verleden = rng.random() < 0.55
    t = rng.choice((TIJD_GR if w == "grandir" else TIJD_PC) if verleden else TIJD_PR)
    goed = pc(w, p) if verleden else pres(w, p)
    ander = pres(w, p) if verleden else pc(w, p)
    fout = [ander, f"{AVOIR[p]} {w[:-2]}it", pres(w, 2) if p != 2 else pres(w, 5)]
    fout = list(dict.fromkeys(f for f in fout if f != goed))[:3]
    u = (f"<b>{t[:-1]}</b> = verleden tijd → passé composé. " + pc_uitleg(w, p)) if verleden else \
        (f"<b>{t[:-1]}</b> = nu / gewoonte → présent. " + pres_uitleg(w, p, o))
    return mc(rng, f"Kies de juiste tijd en vorm ({w}).<br>{t} {oo} ___ {a}.", goed, fout, u), set()

PP_POOL = []
for w in WW:
    PP_POOL.append(lambda r, w=w: mc(r, f"Wat is het voltooid deelwoord van <b>{w}</b>?", w[:-2] + "i",
                                     [w[:-2] + "it", w[:-2] + "is", w[:-2] + "é"],
                                     f"Werkwoorden op -ir: voltooid deelwoord op <b>-i</b> → {w[:-2]}i."))
    PP_POOL.append(lambda r, w=w: dict(type="waaronwaar", vraag=f"Het voltooid deelwoord van <b>{w}</b> is <b>{w[:-2]}it</b>.",
                                       antwoord=False, uitleg=f"Onwaar. Het voltooid deelwoord eindigt op <b>-i</b>: {w[:-2]}i (zonder t)."))

# ---------- originele oefentoets ----------
ORIG_LW = [("Je vais ___ cinéma avec mes amis.", "à", "m", "cinéma"), ("Elle parle ___ professeure de français.", "à", "f", "professeure"),
           ("Nous sommes ___ école.", "à", "v", "école"), ("Ils vont ___ magasins du centre-ville.", "à", "p", "magasins"),
           ("C'est le sac ___ garçon.", "de", "m", "garçon"), ("Voici la voiture ___ parents.", "de", "p", "parents"),
           ("Elle revient ___ piscine.", "de", "f", "piscine"), ("C'est le livre ___ élève.", "de", "v", "élève"),
           ("Tu vas ___ bibliothèque après les cours.", "à", "f", "bibliothèque"), ("Il parle ___ enfants de sa classe.", "à", "p", "enfants"),
           ("C'est la porte ___ appartement.", "de", "v", "appartement"), ("Nous sommes ___ parc avec nos amis.", "à", "m", "parc")]
ORIG_P = [("choisir", "Je", 0, "un cadeau pour ma mère"), ("finir", "Tu", 1, "tes devoirs après l'école"), ("réussir", "Elle", 2, "toujours ses examens"),
          ("grandir", "Nous", 3, "dans une grande ville"), ("réfléchir", "Vous", 4, "avant de répondre"), ("remplir", "Ils", 5, "leurs bouteilles d'eau"),
          ("rougir", "Il", 2, "quand il est gêné"), ("choisir", "Mes amis", 5, "un film pour ce soir"), ("finir", "Nous", 3, "le travail ensemble"),
          ("réussir", "Tu", 1, "facilement cet exercice"), ("grandir", "Les enfants", 5, "très vite"), ("réfléchir", "Je", 0, "à la question du professeur")]
ORIG_C = [("choisir", "J'", 0, "un nouveau livre"), ("finir", "Tu", 1, "tes devoirs hier soir"), ("réussir", "Elle", 2, "son examen de français"),
          ("remplir", "Nous", 3, "les bouteilles d'eau"), ("grandir", "Ils", 5, "dans un petit village"), ("réfléchir", "Vous", 4, "longtemps avant de répondre"),
          ("rougir", "Il", 2, "quand la professeure lui a parlé"), ("choisir", "Mes parents", 5, "un restaurant pour ce soir")]

def orig_lw(t, prep, g, x):
    return dict(type="invul", vraag=f"Vul in: {t} <i>({prep} + {LW[g]})</i>", antwoord=alts(VORM[prep][g]), exact=True,
                uitleg=f"{lw_uitleg(prep, x, g)} → <i>{t.replace('___', VORM[prep][g]).replace(chr(39) + ' ', chr(39))}</i>")
def orig_p(w, o, p, a):
    v = pres(w, p)
    return dict(type="invul", vraag=f"Présent: ({w}) {o} ___ {a}.", antwoord=alts(v), exact=True,
                uitleg=pres_uitleg(w, p, o) + f" → <i>{o} {v} {a}.</i>")
def orig_c(w, o, p, a):
    v = pc(w, p)
    if o == "J'":
        return dict(type="invul", vraag=f"Passé composé: ({w}) J'___ {a}.", antwoord=alts(v) + "|" + alts("j'" + v), exact=True,
                    uitleg=pc_uitleg(w, p) + f" → <i>J'{v} {a}.</i>")
    return dict(type="invul", vraag=f"Passé composé: ({w}) {o} ___ {a}.", antwoord=alts(v), exact=True,
                uitleg=pc_uitleg(w, p) + f" → <i>{o} {v} {a}.</i>")
for w, o, p, a in ORIG_P + [(w, o, p, a) for w, o, p, a in ORIG_C]:
    for s in ("Pinv", "Pmc", "Pwow", "Cinv", "Cmc", "Cwow", "Ctijd"): GEBRUIKT.add((s, w, a))

# ---------- toetsen ----------
def S(n, f): return [f] * n
PL, PE, SP = "plaats", "persoon", "sport"
A_INV = lambda r: q_lw_inv(r, "à", r.choice([PL, PL, PE, SP]))
D_INV = lambda r: q_lw_inv(r, "de", r.choice([PL, PE, PE]))
A_MC = lambda r: q_lw_mc(r, "à", r.choice([PL, PE, SP]))
D_MC = lambda r: q_lw_mc(r, "de", r.choice([PL, PE]))
AD_MC = lambda r: q_lw_mc(r, r.choice(["à", "de"]), r.choice([PL, PE]), gemengd=True)
A_WOW = lambda r: q_lw_wow(r, "à", r.choice([PL, PE, SP]))
D_WOW = lambda r: q_lw_wow(r, "de", r.choice([PL, PE]))
A_NL = lambda r: q_lw_nl(r, "à", r.choice([PL, PE]))
D_NL = lambda r: q_lw_nl(r, "de", r.choice([PL, PE]))
AD_NL = lambda r: q_lw_nl(r, r.choice(["à", "de"]), r.choice([PL, PE]))
BEG = "BEG"; PP = "PP"
P_INV = lambda r: q_p_inv(r); P_INV_MV = lambda r: q_p_inv(r, True)
P_MC = lambda r: q_p_mc(r); P_MC_MV = lambda r: q_p_mc(r, True)

TOETSEN = [
    ("À + bepaald lidwoord (1)", S(8, A_INV) + S(5, A_MC) + S(4, A_WOW) + S(2, A_NL) + [BEG]),
    ("À + bepaald lidwoord (2)", S(8, A_INV) + S(5, A_MC) + S(4, A_WOW) + S(2, A_NL) + [BEG]),
    ("De + bepaald lidwoord (1)", S(8, D_INV) + S(5, D_MC) + S(4, D_WOW) + S(2, D_NL) + [BEG]),
    ("De + bepaald lidwoord (2)", S(8, D_INV) + S(5, D_MC) + S(4, D_WOW) + S(2, D_NL) + [BEG]),
    ("À en de gemengd (1)", S(4, A_INV) + S(4, D_INV) + S(5, AD_MC) + S(2, A_WOW) + S(2, D_WOW) + S(2, AD_NL) + [BEG]),
    ("À en de gemengd (2)", S(4, A_INV) + S(4, D_INV) + S(5, AD_MC) + S(2, A_WOW) + S(2, D_WOW) + S(2, AD_NL) + [BEG]),
    ("Werkwoorden op -ir · présent (1)", S(10, P_INV) + S(5, P_MC) + S(3, q_p_wow) + S(2, q_p_ond)),
    ("Werkwoorden op -ir · présent (2)", S(10, P_INV) + S(5, P_MC) + S(3, q_p_wow) + S(2, q_p_ond)),
    ("Werkwoorden op -ir · nous, vous, ils (-iss-)", S(11, P_INV_MV) + S(6, P_MC_MV) + S(3, q_p_wow)),
    ("Werkwoorden op -ir · passé composé (1)", S(9, q_c_inv) + S(5, q_c_mc) + S(3, q_c_wow) + S(2, PP) + S(1, q_c_tijd)),
    ("Werkwoorden op -ir · passé composé (2)", S(9, q_c_inv) + S(5, q_c_mc) + S(3, q_c_wow) + S(2, PP) + S(1, q_c_tijd)),
    ("-ir: présent of passé composé? (1)", S(5, P_INV) + S(5, q_c_inv) + S(2, P_MC) + S(2, q_c_mc) + S(4, q_c_tijd) + [q_p_wow, q_c_wow]),
    ("-ir: présent of passé composé? (2)", S(5, P_INV) + S(5, q_c_inv) + S(2, P_MC) + S(2, q_c_mc) + S(4, q_c_tijd) + [q_p_wow, q_c_wow]),
    ("ORIG_A", None), ("ORIG_B", None),
] + [(f"Oefentoets H2 · gemengd {k}", S(3, A_INV) + S(3, D_INV) + S(2, AD_MC) + S(4, P_INV) + S(2, P_MC) + S(3, q_c_inv)
      + [q_c_mc, q_c_tijd, None]) for k in "ABCDE"]

TITEL = {"ORIG_A": "Oefentoets H2 · zoals op school (à/de + passé composé)", "ORIG_B": "Oefentoets H2 · zoals op school (présent -ir)"}

def woorden_in(antw, tekst):
    return any(re.search(r'(^|[^a-zà-ÿ0-9])' + re.escape(a.lower()) + r'($|[^a-zà-ÿ0-9])', tekst) for a in antw if len(a) >= 4)

def woordset(t): return set(re.findall(r'[a-zà-ÿ0-9]{4,}', re.sub(r'<[^>]+>', ' ', t.lower())))
NIEUW = []
def kopie(t):
    a = woordset(t)
    if len(a) < 4: return False
    return any(len(b) >= 4 and len(a & b) / len(a | b) >= 0.7 for b in NIEUW)
def balanceer(rng, vragen):
    mcs = [v for v in vragen if v["type"] == "mc"]
    pos = [i % 4 for i in range(len(mcs))]
    while True:   # gate 16: geen periode, < 60% '+1'-stappen
        rng.shuffle(pos)
        stap = sum(pos[i + 1] == (pos[i] + 1) % 4 for i in range(len(pos) - 1)) / max(1, len(pos) - 1)
        per = any(all(pos[i] == pos[i - q] for i in range(q, len(pos))) for q in (2, 3, 4))
        if len(pos) < 6 or (stap < 0.5 and not per): break
    for v, p in zip(mcs, pos):
        goed = v["opties"][v["antwoord"]]; rest = [o for o in v["opties"] if o != goed]
        v["opties"] = rest[:p] + [goed] + rest[p:]; v["antwoord"] = p
LW_VORMEN = set(VORM["à"].values()) | set(VORM["de"].values())
def bouw(rng, slots):
    vragen, antw, teksten = [], [], []
    ZINNEN.clear(); TPL.clear()
    beg = [b for b in BEGRIP]; rng.shuffle(beg)
    for s in sorted(slots, key=lambda f: f not in (A_NL, D_NL, AD_NL)):
        for _ in range(300):
            LAATST.clear()
            if s is BEG:
                if not BEGRIP_RIJ: raise RuntimeError("begrip op")
                q, a = BEGRIP_RIJ.pop()(rng), set()
            elif s is PP:
                q, a = PP_RIJ.pop()(rng), set()
            elif s is None:
                q, a = rng.choice([A_WOW, D_WOW, q_p_wow, q_c_wow])(rng) or (None, None)
            else:
                res = s(rng)
                if not res: continue
                q, a = res
            if q is None: continue
            k = kaal(q["vraag"])
            if k in GEZIEN or kopie(q["vraag"]): continue
            tekst = kaal(" ".join([q["vraag"]] + q.get("opties", [])))
            a = {x for x in a if x not in LW_VORMEN}  # gesloten set van 8 vormen: staat onvermijdelijk in de opties
            if woorden_in(a, " ".join(teksten)) or any(woorden_in(b, tekst) for b in antw): continue
            if any(k_ in ZINNEN for k_ in LAATST if k_[0] == "zin"): continue
            for k_ in LAATST:
                if k_[0] == "tpl": TPL[k_[1]] = TPL.get(k_[1], 0) + 1
            GEBRUIKT.update(k_ for k_ in LAATST if k_[0] not in ("zin", "tpl")); ZINNEN.update(k_ for k_ in LAATST if k_[0] == "zin")
            NIEUW.append(woordset(q["vraag"])); GEZIEN.add(k); vragen.append(q); antw.append(a); teksten.append(tekst)
            break
        else:
            raise RuntimeError(f"geen vraag voor {s}")
    return vragen

NIEUW.extend(woordset(orig_p(*x)["vraag"]) for x in ORIG_P)
NIEUW.extend(woordset(orig_c(*x)["vraag"]) for x in ORIG_C)
r0 = random.Random(20261201)
BEGRIP_RIJ = list(BEGRIP); r0.shuffle(BEGRIP_RIJ)
PP_RIJ = list(PP_POOL); r0.shuffle(PP_RIJ)

for k, (titel, slots) in enumerate(TOETSEN):
    nr = EERSTE + k
    rng = random.Random(81000 + k * 131)
    if titel == "ORIG_A":
        vragen = [orig_lw(*x) for x in ORIG_LW] + [orig_c(*x) for x in ORIG_C]
    elif titel == "ORIG_B":
        extra = bouw(rng, S(4, AD_MC) + S(2, A_WOW) + S(2, D_WOW))
        vragen = [orig_p(*x) for x in ORIG_P] + extra
    else:
        vragen = bouw(rng, slots)
        rng.shuffle(vragen)
    for v in vragen: GEZIEN.add(kaal(v["vraag"]))
    balanceer(rng, vragen)
    assert len(vragen) == 20, (titel, len(vragen))
    ex = {"id": f"ex-h3-frans-{nr}", "hoofdstuk": 2, "hoofdstukTitel": "Unité 2 — Du temps pour moi",
          "titel": TITEL.get(titel, f"Oefentoets H2 · {titel}" if not titel.startswith("Oefentoets") else titel),
          "vak": "Frans · HAVO 3", "icoon": "📝", "duurMin": 20, "vragen": vragen}
    kop = (f"/* {ex['titel']}\n   Naar de oefentoets chapitre 2 (à/de + lidwoord, -ir présent/passé composé) — "
           f"gegenereerd door tools/gen_frans_h2_oefentoets.py (2026-12-01) */\n")
    open(os.path.join(D, f"examen_{nr}.js"), "w", encoding="utf-8").write(
        kop + "DURU.registerExamen(" + json.dumps(ex, ensure_ascii=False, indent=2) + ");\n")
    print(nr, ex["titel"])
