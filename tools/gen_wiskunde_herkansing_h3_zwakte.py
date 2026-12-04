"""Wiskunde Herkansing H3 — zwakte-ronde (2026-12-04): 10 toetsen × 20 vragen, examen_151…160,
ex-wiskunde-herkansing-h3-20…29, hoofdstuk 91, paragraaf mix. Bouwstenen uit gen_wiskunde_herkansing_h3.py.
Weging (zwakte.py --hf=91 na 141…150, alle 10 gemaakt, ort. 76%):
  LEEG → vooraan in kleine stappen: haakjes wegwerken (40%), top uit nulpunten / tunnel (gx, tunB).
  FOUT → exp. terugrekenen (×/: en komma), formule bij %-afname, lijnen-snijpunt via startgetallen,
         topvorm-teken (wf), x_top = −b/2a teken, substitueren los getal (teken).
  + 4 overige onderdelen, + 4 herhaling (verbeterd: groeifactor, snijpunt x, nulpunten, brug max/OP).
Gebruik: python3 tools/gen_wiskunde_herkansing_h3_zwakte.py havo3/wiskunde/js/data <bestaande-vragen.json>
⚠️ Niet opnieuw draaien op gepubliceerde ids."""
import json, random, sys
from fractions import Fraction as F
import gen_wiskunde_herkansing_h3 as K
from gen_wiskunde_herkansing_h3_gemengd import maak, norm
from gen_wiskunde_h1_paragraaf_exams import IN, fmt, keuze
H1 = K.H1

def pr(c): return fmt(c) if c >= 0 else f"({fmt(c)})"

def term(c, x="x"):   # "+ 3x" / "− 3x" / "+ x"
    s = "+" if c > 0 else "−"; a = abs(c)
    return f"{s} {'' if a == 1 and x else fmt(a)}{x}"

# --- kleine stappen haakjes: y = (x + p)(x + q), eerst alleen de losse stappen ---
def hstap(rng, wat):
    while (p := (pq := rng.sample([-7, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6, 8], 2))[0]) + (q := pq[1]) == 0: pass
    f = f"y = (x {term(p, '')})(x {term(q, '')})".replace("( ", "(")
    uit = (f"Elke term uit het eerste haakje keer elke term uit het tweede: x · x = x², x · {pr(q)} = {fmt(q)}x, "
           f"{fmt(p)} · x = {fmt(p)}x, {fmt(p)} · {pr(q)} = {fmt(p * q)}. Samen: y = x² {term(p + q)} {'+' if p * q > 0 else '−'} {abs(p * q)}"
           )
    if wat == "b":
        return IN(f"Schrijf {f} zonder haakjes: y = x² + …x + …. Welk getal staat er vóór x? (Tip: tel de twee getallen in de haakjes op.)",
                  K.sk(p + q), uit + f". Vóór x staat {fmt(p)} + {pr(q)} = {fmt(p + q)}.")
    return IN(f"Schrijf {f} zonder haakjes: y = x² + …x + …. Welk getal staat er los? (Tip: vermenigvuldig de twee getallen in de haakjes.)",
              K.sk(p * q), uit + f". Los getal = {fmt(p)} · {pr(q)} = {fmt(p * q)}" + ("; min keer min is plus." if p < 0 and q < 0 else "; plus keer min is min." if p * q < 0 else "."))

# --- kleine stap top: midden tussen de nulpunten ---
def midden(rng):
    while True:
        a, b = sorted(rng.sample(range(-9, 13), 2))
        if (a + b) % 2 == 0 or rng.random() < 0.3: break
    m = F(a + b, 2)
    return IN(f"Een parabool snijdt de x-as in x = {fmt(a)} en x = {fmt(b)}. De top ligt precies in het midden tussen die twee punten. "
              "Bereken de x-coördinaat van de top. Een breuk of decimaal getal mag.", K.sk(m),
              f"Midden = (eerste + tweede) : 2 = ({fmt(a)} + {fmt(b)}) : 2 = {fmt(a + b)} : 2 = {fmt(m)}. "
              "Zo vind je ook de top van een tunnelboog of van y = a(x − p)(x − q): eerst de nulpunten, dan het midden.")

# --- kleine stappen tunnel: h = c·a − d·a² → a buiten haakjes → breedte ---
def tunstap(rng):
    while True:
        d = keuze(rng, [F(1, 4), F(1, 2), F(2, 5), F(3, 5), F(3, 4), F(4, 5), F(1), F(6, 5), F(3, 2), F(2)]); w = rng.randint(4, 16)
        c = d * w
        if c.denominator in (1, 2, 5, 10) and c < 25: break
    f = f"h = {fmt(c)}a − {'' if d == 1 else fmt(d)}a²"
    return IN(f"Een tunnelboog hoort bij {f} (h en a in meters, a vanaf de linkermuur). Stap 1: haal a buiten haakjes: h = a({fmt(c)} − {'' if d == 1 else fmt(d)}a). "
              f"Stap 2: h = 0 als a = 0 of als {fmt(c)} − {'' if d == 1 else fmt(d)}a = 0. Bereken die tweede a: hoe breed is de tunnel in meters?", K.sk(w),
              f"{fmt(c)} − {'' if d == 1 else fmt(d)}a = 0 → {'' if d == 1 else fmt(d)}a = {fmt(c)} → a = {fmt(c)} : {fmt(d)} = {w}. "
              f"De tunnel loopt van a = 0 tot a = {w}, dus {w} m breed. Het hoogste punt ligt in het midden, bij a = {fmt(F(w, 2))}.")

K.NIEUW.update({"hb": lambda r: hstap(r, "b"), "hc": lambda r: hstap(r, "c"), "mid": midden, "tst": tunstap})

EERST = ["N|hb", "N|hc", "H2|gb", "N|mid", "H2|gx"]   # + tunnel (tunB/tst/tunH)          # LEEG-zwak, kleine stappen eerst
TERUG = ["H1|q14_terug", "H1X|q14_terug2", "H1X|q14_procent_terug", "N|dt"]
FOUT = ["H1X|q14_contextformule", "H1|q12_grafiek", "H2|wf", "H2|tx", "N|sa2"]
OVERIG = ["H2|kop", "H2|smal", "H2|syas", "H2|ts", "N|sdmc", "N|dv", "H2|tab:T", "H2|tab:F", "N|bh", "H2|brug", "H2|h21", "H2|tunH", "H2|gy", "H2|gmc"]
HERHAAL = ["N|df", "H1|q12_x", "H2|snx", "N|korf", "N|bmax", "N|bop", "H1|q13_coef", "H2|mc21", "N|dmT", "H2|sa"]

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
    for k in range(10):
        nr = 151 + k; rng = random.Random(151000 + k * 83)
        eerst = [maak(s, rng, gezien) for s in EERST[:5] + [("H2|tunB", "N|tst", "H2|tunH")[k % 3] if k < 7 else "N|tst"]]; assert all(eerst)
        rest = [maak(TERUG[k % 4], rng, gezien)] + kies(FOUT, rng, gezien, 5) + kies(OVERIG, rng, gezien, 4) + kies(HERHAAL, rng, gezien, 4)
        assert all(rest); rng.shuffle(rest); vragen = eerst + rest
        assert len(vragen) == 20
        mcs = [v for v in vragen if v["type"] == "mc"]
        while True:   # gate kural 16
            p = H1.mc_volgorde(rng, len(mcs)) if len(mcs) >= 5 else rng.sample(range(4), len(mcs))
            if len(p) < 6 or not any(all(a == p[i - q] for i, a in enumerate(p) if i >= q) for q in (2, 3, 4)): break
        pos = iter(p)
        for v in mcs:
            o = v.pop("_opts"); rst = o[1:]; rng.shuffle(rst); j = next(pos); rst.insert(j, o[0]); v["opties"] = rst; v["antwoord"] = j
        titel = f"Herkansing H3 · Zwakke punten {k + 1} — haakjes, top, groei"
        ex = {"id": f"ex-wiskunde-herkansing-h3-{k + 20}", "hoofdstuk": 91, "paragraaf": "mix", "titel": titel,
              "vak": "Wiskunde · Herkansing H3", "icoon": "🎯", "duurMin": 35, "vragen": vragen}
        with open(f"{OUT}/examen_{nr}.js", "x") as fh:
            fh.write(f"/* Duru's Wiskunde (HAVO 3) — {titel}\n   Gegenereerd met tools/gen_wiskunde_herkansing_h3_zwakte.py */\n"
                     "DURU.registerExamen(" + json.dumps(ex, ensure_ascii=False, indent=2) + ");\n")
    print("geschreven: examen_151 … 160")
