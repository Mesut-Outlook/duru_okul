"""Wiskunde Herkansing H3 (2026-11-29): 9 toetsen × 10 vragen, één per toetsvraag uit de herkansing-artifact
(https://claude.ai/artifact/4Db4r8E9C15dgs91Lg5Pyv): 1 snijpunt lijnen, 2 substitueren, 3 exponentiële groei (twee dorpen),
4 haakjes & berg/dal, 5 parabolen herkennen, 6 top, 7 nulpunten (tunnel), 8 brug (topvorm), 9 tabel.
examen_132…140, ex-wiskunde-herkansing-h3-1…9, hoofdstuk 91 (label "Herkansing H3").
10 vragen i.p.v. 20: bewuste keuze van de gebruiker (gate kural 9-istisna in gate_uitzonderingen.json).
Gebruik: python3 tools/gen_wiskunde_herkansing_h3.py havo3/wiskunde/js/data <bestaande-vragen.json>
⚠️ Niet opnieuw draaien op gepubliceerde ids: de inhoud van een gemaakte toets mag niet veranderen."""
import json, os, random, re, sys
from fractions import Fraction as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_wiskunde_h1_paragraaf_exams as H1
import gen_wiskunde_h1_14_15_extra as H1X
import gen_wiskunde_h1_lijnen_snijpunt as LS
import gen_wiskunde_gemengd_20261120 as G
from gen_wiskunde_h1_paragraaf_exams import MC, IN, WO, fmt, hk, keuze

def sk(x): return H1.num_ans(F(x)) or LS.sleutel(F(x))

# ---------- 2. Substitueren: "druk p uit in q" (t elimineren, toetsvraag 2b) ----------
def subst_param(rng):
    k = keuze(rng, [2, 3, 4]); j = keuze(rng, [1, 2, 3]); n = rng.randint(1, 9); r = rng.randint(6, 18)
    return k, j, k * j, n, r          # A: (kj)t − p = n ; B: kt + q = r  →  p = j·r − n − j·q

def subst_uitleg(k, j, mm, n, r):
    c = j * r - n
    keer = f"{mm}t = {j} · {k}t = {j}({r} − q) = {j * r} − {j}q" if j > 1 else ""
    return (f"Maak eerst {k}t vrij uit B: {k}t = {r} − q. Schrijf A als p = {mm}t − {n}. "
            f"{keer + '. ' if keer else ''}Dus p = {j * r} − {j}q − {n} = {fmt(c)} − {j}q.".replace(" 1q", " q"))

def q_subst_druk_mc(rng):
    k, j, mm, n, r = subst_param(rng); c = j * r - n
    jq = "q" if j == 1 else f"{j}q"
    goed = f"p = {fmt(c)} − {jq}"
    fout = [f"p = {fmt(j * r + n)} − {jq}", f"p = {fmt(c)} + {jq}", f"p = {fmt(r - n)} − {jq}", f"p = {fmt(c)} − {j * k}q", f"p = {fmt(-c)} + {jq}"]
    return MC(f"Gegeven zijn A: {mm}t − p = {n} en B: {k}t + q = {r}. Substitueer formule B in formule A en druk p uit in q.",
              goed, fout, subst_uitleg(k, j, mm, n, r))

def q_subst_druk_in(rng, wat):
    k, j, mm, n, r = subst_param(rng); c = j * r - n
    if wat == "c":
        return IN(f"Gegeven zijn A: {mm}t − p = {n} en B: {k}t + q = {r}. Substitueer B in A en schrijf als p = … + …q. Welk getal staat er los (zonder q)?",
                  sk(c), subst_uitleg(k, j, mm, n, r))
    return IN(f"Gegeven zijn A: {mm}t − p = {n} en B: {k}t + q = {r}. Substitueer B in A en schrijf als p = … + …q. Welk getal staat er vóór q? Let op het teken.",
              sk(-j), subst_uitleg(k, j, mm, n, r))

def q_subst_a(rng):   # toetsvraag 2a: P: b = m·t + c, M: t = p·a + q  → invul coëfficiënt of constante
    P, T, A = keuze(rng, [("b", "t", "a"), ("K", "n", "p"), ("W", "q", "r"), ("y", "x", "u")])
    m = keuze(rng, [2, 3, 4, 5, -2, -3]); c = keuze(rng, [-5, -4, -2, 1, 2, 3, 5, 7]); p = keuze(rng, [-3, -2, 2, 3, 4]); q = keuze(rng, [-6, -4, -1, 2, 3, 5, 6])
    inner = H1.expr(F(p), F(q), A)
    uit = (f"Vervang {T} door ({inner}), met haakjes: {P} = {m}({inner}) {'+' if c > 0 else '−'} {abs(c)} = "
           f"{H1.expr(F(m * p), F(m * q), A)} {'+' if c > 0 else '−'} {abs(c)} = {H1.expr(F(m * p), F(m * q + c), A)}. "
           f"Het getal vóór de haakjes keer álle termen, ook het losse getal.")
    if rng.random() < 0.5:
        return IN(f"Substitueer M: {T} = {inner} in P: {P} = {H1.expr(F(m), F(c), T)} en vereenvoudig tot {P} = …{A} + …. Welk getal staat er los (zonder {A})?",
                  sk(m * q + c), uit)
    return IN(f"Substitueer M: {T} = {inner} in P: {P} = {H1.expr(F(m), F(c), T)} en vereenvoudig tot {P} = …{A} + …. Welk getal staat er vóór {A}?",
              sk(m * p), uit)

# ---------- 3. Exponentiële groei: twee dorpen met een eigen beginjaar (toetsvraag 3) ----------
def dorpen(rng):
    while True:
        YA = rng.randint(2014, 2019); gA = keuze(rng, [1.02, 1.03, 1.04, 1.05, 1.06]); NA = rng.randint(15, 40) * 100 + keuze(rng, [0, 20, 40, 60, 80])
        YB = YA + keuze(rng, [1, 2, 3]); pB = keuze(rng, [6, 7, 8, 9, 10]); gB = 1 + pB / 100; NB = NA + rng.randint(3, 12) * 100 + keuze(rng, [0, 20, 60])
        A = lambda y: NA * gA ** (y - YA); B = lambda y: NB * gB ** (y - YB)
        Yf = YB + rng.randint(5, 9); Yp = YA - rng.randint(2, 4); Yc = YA - rng.randint(3, 7)
        if B(Yf) - A(Yf) < 50: continue
        if abs(A(Yc) - B(Yc)) / max(A(Yc), B(Yc)) < 0.03: continue
        return dict(YA=YA, gA=gA, NA=NA, YB=YB, pB=pB, gB=gB, NB=NB, A=A, B=B, Yf=Yf, Yp=Yp, Yc=Yc)

def g(x): return fmt(F(str(x)))
def dorp_intro(d):
    return (f"In {d['YA']} had dorp A {d['NA']} inwoners; het aantal groeit exponentieel met groeifactor {g(d['gA'])}. "
            f"In {d['YB']} had dorp B {d['NB']} inwoners; dat aantal groeit exponentieel met {d['pB']}% per jaar. ")

def q_dorp_verschil(rng):
    d = dorpen(rng); Yf = d["Yf"]; a, b = d["A"](Yf), d["B"](Yf); v = round(b - a)
    return IN(dorp_intro(d) + f"Hoeveel inwoners heeft dorp B in {Yf} meer dan dorp A? Rond af op een geheel getal.", str(v),
              f"Tel de jaren per dorp vanaf zijn eigen beginjaar: A {Yf - d['YA']} jaar, B {Yf - d['YB']} jaar. "
              f"Groeifactor B = 1 + {g(d['pB'] / 100)} = {g(d['gB'])}. A: {d['NA']} · {g(d['gA'])}^{Yf - d['YA']} ≈ {fmt(F(str(round(a, 1))))}; "
              f"B: {d['NB']} · {g(d['gB'])}^{Yf - d['YB']} ≈ {fmt(F(str(round(b, 1))))}. Verschil ≈ {v}.", tol=3)

def q_dorp_terug(rng):
    d = dorpen(rng); Yp = d["Yp"]; t = d["YA"] - Yp; w = round(d["A"](Yp))
    return IN(dorp_intro(d) + f"Hoeveel inwoners had dorp A in {Yp}? Rond af op een geheel getal.", str(w),
              f"{Yp} ligt {t} jaar vóór {d['YA']}: terug in de tijd = delen. {d['NA']} : {g(d['gA'])}^{t} ≈ {w}.", tol=1.5)

def q_dorp_meeste(rng, waar):
    d = dorpen(rng); Yc = d["Yc"]; a, b = d["A"](Yc), d["B"](Yc)
    groot, klein = ("A", "B") if a > b else ("B", "A")
    beweer = groot if waar else klein
    return WO(dorp_intro(d) + f"Bewering: in {Yc} had dorp {beweer} meer inwoners dan dorp {'B' if beweer == 'A' else 'A'}.", waar,
              f"Terugrekenen (delen): A {d['YA'] - Yc} jaar terug: {d['NA']} : {g(d['gA'])}^{d['YA'] - Yc} ≈ {round(a)}; "
              f"B {d['YB'] - Yc} jaar terug: {d['NB']} : {g(d['gB'])}^{d['YB'] - Yc} ≈ {round(b)}. Dorp {groot} had er meer.")

def q_dorp_factor(rng):
    p = keuze(rng, [3, 4, 6, 7, 8, 9, 12, 15]); af = rng.random() < 0.35
    gf = F(100 - p, 100) if af else F(100 + p, 100)
    fout = [fmt(F(p, 100)), fmt(F(100 + p, 100) if af else F(100 - p, 100)), fmt(F(p, 10) + 1), fmt(F(p))]
    return MC(f"Het aantal inwoners van een dorp {'neemt' if not af else 'neemt'} elk jaar met {p}% {'toe' if not af else 'af'}. Wat is de groeifactor per jaar?",
              fmt(gf), fout, f"{'+' if not af else '−'}{p}% → groeifactor 1 {'+' if not af else '−'} {fmt(F(p, 100))} = {fmt(gf)}.")

# ---------- 8. Brug in topvorm h = −c(a − p)² + T (toetsvraag 6) ----------
def brug_param(rng):
    while True:
        c = keuze(rng, [F(1, 500), F(1, 250), F(1, 200), F(1, 100), F(1, 50)]); p = keuze(rng, [30, 40, 50, 60, 75, 80, 90, 100]); T = rng.randint(20, 45)
        if c * p * p >= T: continue
        A = p - keuze(rng, [10, 20, 30, 40])
        if A > 0: return c, p, T, A

def brug_f(c, p, T): return f"h = −{fmt(c)}(a − {p})² + {T}"
def brug_kop(c, p, T):
    return f"Het wegdek van een brug gaat van punt O naar punt P. Met {brug_f(c, p, T)} bereken je de hoogte h in meters van de boog boven het wegdek, op a meter van O."

def q_brug_hoogte(rng):
    c, p, T, A = brug_param(rng); h = -c * (A - p) ** 2 + T
    return IN(brug_kop(c, p, T) + f" Hoeveel meter hoog is de boog op {A} meter van O?", sk(h),
              f"a = {A}: h = −{fmt(c)} · ({A} − {p})² + {T} = −{fmt(c)} · ({fmt(A - p)})² + {T} = −{fmt(c)} · {(A - p) ** 2} + {T} = {fmt(-c * (A - p) ** 2)} + {T} = {fmt(h)}. "
              f"Let op: ({fmt(A - p)})² is positief.")

def q_brug_OP(rng):
    c, p, T, A = brug_param(rng)
    return IN(brug_kop(c, p, T) + " De boog is boven P even hoog als boven O. Bereken OP in meters.", str(2 * p),
              f"De top ligt bij a = {p} (dan is het kwadraat 0). O ligt {p} m links van de top, P even hoog dus {p} m rechts: OP = 2 · {p} = {2 * p} m.")

def q_brug_max(rng):
    c, p, T, A = brug_param(rng)
    return IN(brug_kop(c, p, T) + " Hoeveel meter is de boog op zijn hoogste punt?", str(T),
              f"Het hoogste punt is de top: bij a = {p} is (a − {p})² = 0, dus h = {T} m.")

def brug_zonder(rng, wat):
    c, p, T, A = brug_param(rng); b, c0 = 2 * c * p, -c * p * p + T
    uit = (f"(a − {p})² = a² − {2 * p}a + {p * p}. Keer −{fmt(c)}: −{fmt(c)}a² + {fmt(b)}a − {fmt(c * p * p)}. "
           f"Dan + {T}: h = −{fmt(c)}a² + {fmt(b)}a {'+' if c0 >= 0 else '−'} {fmt(abs(c0))}.")
    if wat == "b":
        return IN(brug_kop(c, p, T) + " Schrijf de formule zonder haakjes: h = …a² + …a + …. Welk getal staat er vóór a?", sk(b), uit)
    return IN(brug_kop(c, p, T) + " Schrijf de formule zonder haakjes: h = …a² + …a + …. Welk getal staat er los (zonder a)?", sk(c0), uit)

def q_korf(rng):
    while True:
        k = keuze(rng, [F(-3, 4), F(-1, 2), F(-1, 4)]); s = keuze(rng, [F(2), F(F(9, 4)), F(F(5, 2))]); d = keuze(rng, [3, 4, 5]); H = F(3)
        b = (H - s - k * d * d) / d
        if b.denominator in (1, 2, 4, 5) and 0 < b < 6: break
    f = G.kw(k, b, s, "a", "h")
    return WO(f"De bovenkant van een korf hangt 3 meter hoog. De baan van de bal is {f}, met h de hoogte in meters en a de afstand in meters vanaf de speler. "
              f"De speler staat {d} meter van de korf. Bewering: op {d} meter afstand is de bal precies 3 meter hoog.", True,
              f"a = {d}: h = {fmt(k)} · {d * d} + {fmt(b)} · {d} + {fmt(s)} = {fmt(k * d * d)} + {fmt(b * d)} + {fmt(s)} = 3. Dat is precies de hoogte van de korf.")

NIEUW = {"sdmc": q_subst_druk_mc, "sdc": lambda r: q_subst_druk_in(r, "c"), "sdq": lambda r: q_subst_druk_in(r, "q"), "sa2": q_subst_a,
         "dv": q_dorp_verschil, "dt": q_dorp_terug, "dmT": lambda r: q_dorp_meeste(r, True), "dmF": lambda r: q_dorp_meeste(r, False), "df": q_dorp_factor,
         "bh": q_brug_hoogte, "bop": q_brug_OP, "bmax": q_brug_max, "bzb": lambda r: brug_zonder(r, "b"), "bzc": lambda r: brug_zonder(r, "c"), "korf": q_korf}

def bouw(slot, rng):
    bron, _, rest = slot.partition("|")
    if bron == "N": return NIEUW[rest](rng)
    return G.bouw_slot(slot, rng)   # H1|naam[:T/F] of H2|naam[:T/F]

# (titel, slots) — 10 vragen; "SNIJ" = één figuur met l, m, x en y van S (4 vragen, Duru_Matematik-format)
TOETSEN = [
    ("Vraag 1 — Lijnen en hun snijpunt", ["SNIJ", "H1|q11_grafiek_formule", "H1|q11_b_punten", "H1|q12_vergelijking", "H1|q12_x", "H1|q12_y", "H1|q12_grafiek"]),
    ("Vraag 2 — Formules substitueren", ["N|sa2", "N|sa2", "H1|q13_sub", "H1|q13_haakjes:F", "N|sdmc", "N|sdc", "N|sdq", "H1|q13_herleid", "H1|q13_coef", "N|sdmc"]),
    ("Vraag 3 — Exponentiële groei", ["N|df", "H1X|q14_contextformule", "H1|q14_vooruit", "H1|q14_terug", "H1X|q14_terug2", "H1X|q14_procent_terug", "N|dv", "N|dt", "N|dmT", "N|dmF"]),
    ("Vraag 4 — Haakjes wegwerken, berg of dal", ["H2|gb", "H2|gc", "H2|gmc", "H2|h21", "H2|mc21", "H2|hwo21:T", "H2|hwo21:F", "H2|h21", "H2|mc21", "H2|gb"]),
    ("Vraag 5 — Formule bij parabool zoeken", ["H2|kop", "H2|kop", "H2|wf", "H2|smal", "H2|breed", "H2|oors", "H2|yas", "H2|syas", "H2|lig:F", "H2|sm:T"]),
    ("Vraag 6 — De top van een parabool", ["H2|tx", "H2|ty", "H2|tmc", "H2|tmc", "H2|ty", "H2|zh", "H2|brug", "H2|brug", "H2|zh", "H2|tx"]),
    ("Vraag 7 — Nulpunten door ontbinden (tunnel)", ["H2|tunB", "H2|tunH", "H2|tunB", "H2|tunH", "H2|snx", "H2|snx", "H2|gx", "H2|gy", "H2|tunB", "H2|tunH"]),
    ("Vraag 8 — Toepassing: de brug", ["N|bh", "N|bh", "N|bzb", "N|bzc", "N|bop", "N|bmax", "H2|pmc", "H2|hmA", "H2|ctx_begin", "N|korf"]),
    ("Vraag 9 — Tabel maken en parabool tekenen", ["H2|tw", "H2|tw", "H2|tw", "H2|ts", "H2|ts", "H2|sa", "H2|tab:T", "H2|tab:F", "H2|wf", "H2|tab:F"]),
]

def H1X_slot(slot, rng):
    naam = slot.split("|")[1]; return getattr(H1X, naam)(rng)

if __name__ == "__main__":
    OUT = sys.argv[1]
    norm = lambda t: " ".join(t.lower().split())
    GEZIEN = {norm(t) for t in json.load(open(sys.argv[2]))}
    for k, (naam, slots) in enumerate(TOETSEN):
        nr = 132 + k; rng = random.Random(132000 + k * 97)
        vragen = []
        for slot in slots:
            if slot == "SNIJ":
                blok = LS.snij_opgave(rng, 1, rng.randint(0, 6))
                for v in blok: assert norm(v["vraag"]) not in GEZIEN; GEZIEN.add(norm(v["vraag"]))
                vragen += blok; continue
            for _ in range(400):
                try: v = H1X_slot(slot, rng) if slot.startswith("H1X|") else bouw(slot, rng)
                except AssertionError: continue
                if re.search(r"(^|[\s(=])-\d|− -", v["vraag"] + v["uitleg"] + json.dumps(v.get("_opts", ""), ensure_ascii=False)): continue  # ASCII-min
                if norm(v["vraag"]) not in GEZIEN: break
            else: raise SystemExit(f"geen unieke vraag: {slot}")
            GEZIEN.add(norm(v["vraag"]))
            if v["type"] == "invul": assert v["antwoord"], v
            vragen.append(v)
        assert len(vragen) == 10, (naam, len(vragen))
        mcs = [v for v in vragen if v["type"] == "mc"]
        pos = iter(H1.mc_volgorde(rng, len(mcs)) if len(mcs) >= 5 else rng.sample(range(4), len(mcs)))
        for v in mcs:
            o = v.pop("_opts"); rst = o[1:]; rng.shuffle(rst); j = next(pos); rst.insert(j, o[0]); v["opties"] = rst; v["antwoord"] = j
        titel = f"Herkansing H3 · {naam}"
        ex = {"id": f"ex-wiskunde-herkansing-h3-{k + 1}", "hoofdstuk": 91, "paragraaf": str(k + 1), "titel": titel,
              "vak": "Wiskunde · Herkansing H3", "icoon": "🔁", "duurMin": 20, "vragen": vragen}
        kop = (f"/* =========================================================\n   Duru's Wiskunde (HAVO 3) — {titel}\n"
               "   Bron: herkansing-oefenwerk (artifact 4Db4r8E9C15dgs91Lg5Pyv), toetsvraag " + str(k + 1) + " met andere getallen\n"
               "   Gegenereerd met tools/gen_wiskunde_herkansing_h3.py\n   ========================================================= */\n")
        with open(f"{OUT}/examen_{nr}.js", "w") as fh:
            fh.write(kop + "DURU.registerExamen(" + json.dumps(ex, ensure_ascii=False, indent=2) + ");\n")
    print("geschreven: examen_132 … 140")
