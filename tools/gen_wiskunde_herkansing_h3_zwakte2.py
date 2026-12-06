"""Wiskunde Herkansing H3 — zwakte-ronde 2 (2026-12-05): 5 toetsen × 20 vragen, examen_212…216,
ex-wiskunde-herkansing-h3-30…34, hoofdstuk 91, paragraaf mix.
Weging (zwakte.py --hf=91 --fouten na 151…160, alle gemaakt):
  Twee rondes onveranderd → andere aanpak, in genummerde stappen vooraan:
    hangbrug minimaal: Duru geeft steeds het losse getal (hoogte bij P) → stap 1 zelfde hoogte, stap 2 midden invullen;
    brug OP: Duru geeft de tophoogte T → stap 1 top-a, stap 2 OP = 2·p; tunnel LEEG → tunstap / midden-hoogte;
    top → formule (figuur) fout → met tip "vul de x van de top in".
  Daarna fout-typen (−b/2a teken, top uit nulpunten, y-snijpunt, %-afname, terugrekenen, symmetrie, haakjes b) + herhaling.
Gebruik: python3 tools/gen_wiskunde_herkansing_h3_zwakte2.py havo3/wiskunde/js/data <bestaande-vragen.json>
⚠️ Niet opnieuw draaien op gepubliceerde ids."""
import json, random, sys
from fractions import Fraction as F
import gen_wiskunde_herkansing_h3 as K
import gen_wiskunde_herkansing_h3_zwakte  # registreert hb/hc/mid/tst in K.NIEUW
from gen_wiskunde_herkansing_h3_gemengd import maak, norm
from gen_wiskunde_h1_paragraaf_exams import IN, WO, fmt, keuze
H1 = K.H1

def hb_param(rng):
    while True:
        k = keuze(rng, [F(1, 40), F(1, 20), F(1, 25), F(1, 50)]); d = keuze(rng, [20, 24, 30, 40, 50]); n0 = rng.randint(15, 40)
        m = k * d; mn = n0 - k * F(d, 2) ** 2
        if mn > 2 and m.denominator <= 100: return k, d, n0, m, mn

def co(x): return "" if x == 1 else fmt(x)

def hb_kop(k, m, n0):
    return (f"Bij een hangbrug hoort de formule h = {fmt(k)}a² − {co(m)}a + {n0}. Hierin is h de hoogte boven de grond in meters "
            f"en a de afstand in meters vanaf punt P (a = 0).")

def hangbrug_stappen(rng):   # twee vragen, zelfde getallen, blijven naast elkaar
    k, d, n0, m, mn = hb_param(rng)
    s1 = IN(hb_kop(k, m, n0) + f" Bij P is h = {n0}. Stap 1: bij welke andere a is de brug óók {n0} m hoog? "
            f"(Los op: {fmt(k)}a² − {co(m)}a = 0.)", K.sk(d),
            f"{fmt(k)}a² − {co(m)}a = 0 → a({fmt(k)}a − {fmt(m)}) = 0 → a = 0 of a = {fmt(m)} : {fmt(k)} = {d}. "
            f"Bij a = 0 en bij a = {d} is de brug even hoog ({n0} m).")
    s2 = IN(hb_kop(k, m, n0) + f" De brug is {n0} m hoog bij a = 0 en bij a = {d}. Het laagste punt ligt precies in het midden. "
            "Stap 2: bereken a van het midden en vul die in. Hoeveel meter hangt de brug minimaal boven de grond?", K.sk(mn),
            f"Midden: a = {d} : 2 = {fmt(F(d, 2))}. h = {fmt(k)} · {fmt(F(d, 2))}² − {fmt(m)} · {fmt(F(d, 2))} + {n0} = {fmt(mn)}. "
            f"Let op: {n0} is de hoogte bij P (het begin), niet het laagste punt.")
    s1["_paar"] = s2["_paar"] = True
    return [s1, s2]

def hangbrug_wo(rng):
    k, d, n0, m, mn = hb_param(rng)
    if rng.random() < 0.5:
        return WO(hb_kop(k, m, n0) + f" Bewering: de brug hangt minimaal {n0} m boven de grond.", False,
                  f"{n0} m is de hoogte bij P (a = 0). Het laagste punt ligt midden tussen a = 0 en a = {d}: "
                  f"bij a = {fmt(F(d, 2))} is h = {fmt(mn)} m.")
    return WO(hb_kop(k, m, n0) + f" Bewering: het laagste punt van de brug ligt bij a = {fmt(F(d, 2))}.", True,
              f"{fmt(k)}a² − {co(m)}a = 0 geeft a = 0 of a = {d}; daar is de brug even hoog. Het laagste punt ligt in het midden: a = {fmt(F(d, 2))}.")

def brug_stappen(rng):
    c, p, T, A = K.brug_param(rng)
    s1 = IN(K.brug_kop(c, p, T) + f" Stap 1: de top ligt waar (a − {p})² = 0. Bij welke a ligt de top?", str(p),
            f"(a − {p})² = 0 als a − {p} = 0, dus a = {p}. Daar is de boog het hoogst: h = {T} m.")
    s2 = IN(K.brug_kop(c, p, T) + f" De top ligt bij a = {p}. P is even hoog als O. Stap 2: O ligt {p} m links van de top, "
            "P ligt even ver rechts. Bereken OP in meters.", str(2 * p),
            f"OP = {p} + {p} = {2 * p} m. Let op: {T} is de hoogte van de top, geen afstand.")
    s1["_paar"] = s2["_paar"] = True
    return [s1, s2]

def tunnel_midden(rng):
    while True:
        s = keuze(rng, [F(4, 5), F(1, 2), F(2, 5), F(1, 4), F(3, 5), F(1)]); W = keuze(rng, [4, 6, 8, 10, 12, 14])
        r = s * W; H = s * F(W, 2) ** 2
        if r.denominator <= 10 and H.denominator <= 100: break
    f = f"h = {fmt(r)}a − {'' if s == 1 else fmt(s)}a²"; M = F(W, 2)
    return IN(f"Een tunnelboog hoort bij {f} (h en a in meters, a vanaf de linkermuur). De tunnel loopt van a = 0 tot a = {W}. "
              "Het hoogste punt ligt in het midden. Bereken a van het midden en vul die in: hoeveel meter is de tunnel daar hoog?", K.sk(H),
              f"Midden: a = {W} : 2 = {fmt(M)}. h = {fmt(r)} · {fmt(M)} − {'' if s == 1 else fmt(s) + ' · '}{fmt(M)}² = {fmt(r * M)} − {fmt(s * M * M)} = {fmt(H)} m.")

TIP = " Tip: vul de x van de top in bij elke formule; alleen bij de goede formule komt de y van de top eruit."
def wf_tip(rng):
    v = K.bouw("H2|wf", rng); v["vraag"] += TIP; return v

K.NIEUW.update({"hbwo": hangbrug_wo, "tmid": tunnel_midden, "wft": wf_tip})

FOUT = ["H2|tx", "N|mid", "H2|gx", "H2|gy", "H1X|q14_contextformule", "H1|q14_procent", "H1|q14_terug", "H1X|q14_procent_terug",
        "H2|ts", "H2|sa", "H2|gb", "N|hbwo", "H1|q12_grafiek"]
HERHAAL = ["N|hb", "N|hc", "H1|q12_x", "N|df", "N|dmT", "H2|snx", "H2|kop", "H2|smal", "N|sa2", "N|bh", "H2|tunB", "H2|syas"]

def paar(fn, rng, gezien):
    for _ in range(400):
        try: v = fn(rng)
        except AssertionError: continue
        if all(norm(x["vraag"]) not in gezien for x in v):
            gezien.update(norm(x["vraag"]) for x in v); return v
    raise SystemExit(f"geen uniek paar: {fn.__name__}")

def kies(slots, rng, gezien, n):
    pool = slots[:]; rng.shuffle(pool); uit = []
    for s in pool:
        if len(uit) == n: break
        if (v := maak(s, rng, gezien)): uit.append(v)
    assert len(uit) == n, slots
    return uit

if __name__ == "__main__":
    OUT = sys.argv[1]
    gezien = {norm(t) for t in json.load(open(sys.argv[2]))}
    for k in range(5):
        nr = 212 + k; rng = random.Random(212000 + k * 97)
        eerst = paar(hangbrug_stappen, rng, gezien) + paar(brug_stappen, rng, gezien)
        eerst += [maak(("N|tst", "N|tmid")[k % 2], rng, gezien), maak("N|wft", rng, gezien)]
        assert all(eerst)
        rest = kies(FOUT, rng, gezien, 8) + kies(HERHAAL, rng, gezien, 6); rng.shuffle(rest)
        vragen = eerst + rest
        for v in vragen: v.pop("_paar", None)
        assert len(vragen) == 20
        mcs = [v for v in vragen if v["type"] == "mc"]
        while True:   # gate kural 16
            p = H1.mc_volgorde(rng, len(mcs)) if len(mcs) >= 5 else rng.sample(range(4), len(mcs))
            if len(p) < 6 or not any(all(a == p[i - q] for i, a in enumerate(p) if i >= q) for q in (2, 3, 4)): break
        pos = iter(p)
        for v in mcs:
            o = v.pop("_opts"); rst = o[1:]; rng.shuffle(rst); j = next(pos); rst.insert(j, o[0]); v["opties"] = rst; v["antwoord"] = j
        titel = f"Herkansing H3 · Stap voor stap {k + 1} — brug, tunnel, top"
        ex = {"id": f"ex-wiskunde-herkansing-h3-{k + 30}", "hoofdstuk": 91, "paragraaf": "mix", "titel": titel,
              "vak": "Wiskunde · Herkansing H3", "icoon": "🪜", "duurMin": 35, "vragen": vragen}
        with open(f"{OUT}/examen_{nr}.js", "x") as fh:
            fh.write(f"/* Duru's Wiskunde (HAVO 3) — {titel}\n   Gegenereerd met tools/gen_wiskunde_herkansing_h3_zwakte2.py */\n"
                     "DURU.registerExamen(" + json.dumps(ex, ensure_ascii=False, indent=2) + ");\n")
    print("geschreven: examen_212 … 216")
