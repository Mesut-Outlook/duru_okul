"""Wiskunde Herkansing H3 gemengd (2026-12-02): 10 toetsen × 20 vragen over alle 9 herkansing-toetsvragen,
met dezelfde bouwstenen als gen_wiskunde_herkansing_h3.py. examen_141…150, ex-wiskunde-herkansing-h3-10…19, hoofdstuk 91.
Weging (zwakte.py --hf=91, 2026-12-02): context/brug (vraag 8) en exp. groei (vraag 3) 3×, nog niet geoefend 4/7/8 vooraan; rest 2×.
Gebruik: python3 tools/gen_wiskunde_herkansing_h3_gemengd.py havo3/wiskunde/js/data <bestaande-vragen.json>
⚠️ Niet opnieuw draaien op gepubliceerde ids."""
import json, random, re, sys
import gen_wiskunde_herkansing_h3 as K
H1 = K.H1

AANTAL = {8: 3, 7: 2, 4: 2, 3: 3, 1: 2, 6: 2, 5: 2, 2: 2, 9: 2}   # volgorde = volgorde in de toets
norm = lambda t: " ".join(t.lower().split())

def maak(slot, rng, gezien):
    for _ in range(400):
        try: v = K.H1X_slot(slot, rng) if slot.startswith("H1X|") else K.bouw(slot, rng)
        except AssertionError: continue
        if re.search(r"(^|[\s(=])-\d|− -", v["vraag"] + v["uitleg"] + json.dumps(v.get("_opts", ""), ensure_ascii=False)): continue
        if norm(v["vraag"]) not in gezien: gezien.add(norm(v["vraag"])); return v
    return None

if __name__ == "__main__":
    OUT = sys.argv[1]
    gezien = {norm(t) for t in json.load(open(sys.argv[2]))}
    for k in range(10):
        nr = 141 + k; rng = random.Random(141000 + k * 89); vragen = []
        for t, n in AANTAL.items():
            pool = [s for s in K.TOETSEN[t - 1][1] if s != "SNIJ"]
            rng.shuffle(pool); gekozen = []
            for s in pool + pool:   # slot op → volgend slot van dezelfde toetsvraag
                if len(gekozen) == n: break
                if (v := maak(s, rng, gezien)): gekozen.append(v)
            assert len(gekozen) == n, (t, nr)
            vragen += gekozen
        assert len(vragen) == 20
        mcs = [v for v in vragen if v["type"] == "mc"]
        while True:   # gate kural 16: ook periode 2–4 over de hele reeks (mc_volgorde mist die bij 6 mc)
            p = H1.mc_volgorde(rng, len(mcs)) if len(mcs) >= 5 else rng.sample(range(4), len(mcs))
            if len(p) < 6 or not any(all(a == p[i - q] for i, a in enumerate(p) if i >= q) for q in (2, 3, 4)): break
        pos = iter(p)
        for v in mcs:
            o = v.pop("_opts"); rst = o[1:]; rng.shuffle(rst); j = next(pos); rst.insert(j, o[0]); v["opties"] = rst; v["antwoord"] = j
        titel = f"Herkansing H3 · Gemengd {k + 1} — alle toetsvragen"
        ex = {"id": f"ex-wiskunde-herkansing-h3-{k + 10}", "hoofdstuk": 91, "paragraaf": "mix", "titel": titel,
              "vak": "Wiskunde · Herkansing H3", "icoon": "🔁", "duurMin": 35, "vragen": vragen}
        with open(f"{OUT}/examen_{nr}.js", "x") as fh:
            fh.write(f"/* Duru's Wiskunde (HAVO 3) — {titel}\n   Gegenereerd met tools/gen_wiskunde_herkansing_h3_gemengd.py */\n"
                     "DURU.registerExamen(" + json.dumps(ex, ensure_ascii=False, indent=2) + ");\n")
    print("geschreven: examen_141 … 150")
