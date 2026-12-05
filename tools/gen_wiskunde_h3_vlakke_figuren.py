"""Wiskunde H3 Vlakke figuren (HAVO 3, Noordhoff, boek blz. 87–119) — 2026-12-05.
Per paragraaf 10 proeftoetsen van 20 vragen (§3.1–§3.5 → examen_161…210, ex-wiskunde-vlakke-3<p>-1…10),
een begrippentoets (examen_211, ex-wiskunde-vlakke-begrippen-1) en het onderwerp 'Begrippen & Kernconcepten'.
Teken-opdrachten uit het boek zijn omgezet naar nakijkbare vragen (coördinaten bij spiegelen, passeropening,
driehoeksongelijkheid, factor, hoeken). Alle lengtes met Fraction; hoeken uit de echte figuur-geometrie.
§3.6 Gemengde opdrachten (wiskunde B-indruk) is bewust niet apart gedaan.
Gebruik: python3 tools/gen_wiskunde_h3_vlakke_figuren.py havo3/wiskunde/js/data
⚠️ Niet opnieuw draaien op gepubliceerde ids: de inhoud van een gemaakte toets mag niet veranderen."""
import json, math, os, random, subprocess, sys
from fractions import Fraction as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_wiskunde_h1_paragraaf_exams import fmt, svg_tabel, MC, WO, IN, num_ans, mc_volgorde
from gen_wiskunde_h1_lijnen_snijpunt import sleutel

def n(x): return fmt(F(x))
def keuze(rng, l): return l[rng.randrange(len(l))]
def gr(x): return f"{n(x)}°"
SUB = str.maketrans("1234", "₁₂₃₄")
def h(p, k): return f"∠{p}{str(k).translate(SUB)}"          # ∠A₁
NAMEN3 = ["ABC", "PQR", "KLM", "DEF", "XYZ", "STU", "GHI"]
def drie(rng, behalve=()):
    return keuze(rng, [t for t in NAMEN3 if t not in behalve])

# =====================================================================
# SVG (geen <marker>/url(#…): breekt in Safari-iframe)
# =====================================================================
INK, VUL, ACC, ROOD = "#1f2937", "#fde7ef", "#c2185b", "#dc2626"

class Doek:
    """Wiskundige coördinaten → pixels (y omhoog), automatisch passend."""
    def __init__(self, punten, W=320, H=230, pad=30):
        xs = [p[0] for p in punten]; ys = [p[1] for p in punten]
        bx, by = (max(xs) - min(xs)) or 1, (max(ys) - min(ys)) or 1
        self.s = min((W - 2 * pad) / bx, (H - 2 * pad) / by)
        self.W, self.H = round(bx * self.s + 2 * pad), round(by * self.s + 2 * pad)
        self.x0, self.y1, self.pad = min(xs), max(ys), pad
        self.o = []
    def p(self, q): return (self.pad + (q[0] - self.x0) * self.s, self.pad + (self.y1 - q[1]) * self.s)
    def lijn(self, a, b, kleur=INK, w=2, streep=False):
        (x1, y1), (x2, y2) = self.p(a), self.p(b)
        self.o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{kleur}" stroke-width="{w}"'
                      + (' stroke-dasharray="6 4"' if streep else '') + '/>')
    def veelhoek(self, pts, vul=VUL):
        s = " ".join(f"{x:.1f},{y:.1f}" for x, y in map(self.p, pts))
        self.o.append(f'<polygon points="{s}" fill="{vul}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
    def tekst(self, px, t, kleur=INK, grootte=14, vet=False):
        self.o.append(f'<text x="{px[0]:.1f}" y="{px[1] + 5:.1f}" text-anchor="middle" font-size="{grootte}" fill="{kleur}"'
                      + (' font-weight="bold"' if vet else '') + f'>{t}</text>')
    def label_bij(self, q, t, van, afst=15, **kw):
        """label t bij punt q, weg van punt 'van' (bv. zwaartepunt)."""
        (x, y), (cx, cy) = self.p(q), self.p(van)
        dx, dy = x - cx, y - cy; L = math.hypot(dx, dy) or 1
        self.tekst((x + dx / L * afst, y + dy / L * afst), t, **kw)
    def zijde(self, a, b, t, van, kleur=ACC, f=0.5):
        (x1, y1), (x2, y2), (cx, cy) = self.p(a), self.p(b), self.p(van)
        mx, my = x1 + (x2 - x1) * f, y1 + (y2 - y1) * f; nx, ny = -(y2 - y1), x2 - x1; L = math.hypot(nx, ny) or 1
        if (mx - cx) * nx + (my - cy) * ny < 0: nx, ny = -nx, -ny
        self.tekst((mx + nx / L * 13, my + ny / L * 13), t, kleur=kleur, grootte=13)
    def boog(self, v, a, b, t=None, r=17, kleur=ACC):
        (vx, vy), (ax, ay), (bx, by) = self.p(v), self.p(a), self.p(b)
        t1, t2 = math.atan2(ay - vy, ax - vx), math.atan2(by - vy, bx - vx)
        d = (t2 - t1) % (2 * math.pi)
        if d > math.pi: t1, t2, d = t2, t1, 2 * math.pi - d
        p1 = (vx + r * math.cos(t1), vy + r * math.sin(t1)); p2 = (vx + r * math.cos(t2), vy + r * math.sin(t2))
        self.o.append(f'<path d="M{p1[0]:.1f},{p1[1]:.1f} A{r},{r} 0 0 1 {p2[0]:.1f},{p2[1]:.1f}" fill="none" stroke="{kleur}" stroke-width="1.5"/>')
        if t:
            m = t1 + d / 2; R = r + 13 if d > 0.6 else r + 20
            self.tekst((vx + R * math.cos(m), vy + R * math.sin(m)), t, kleur=kleur, grootte=12)
    def recht(self, v, a, b, r=11):
        (vx, vy), (ax, ay), (bx, by) = self.p(v), self.p(a), self.p(b)
        ua = ((ax - vx) / math.hypot(ax - vx, ay - vy), (ay - vy) / math.hypot(ax - vx, ay - vy))
        ub = ((bx - vx) / math.hypot(bx - vx, by - vy), (by - vy) / math.hypot(bx - vx, by - vy))
        q1 = (vx + r * ua[0], vy + r * ua[1]); q3 = (vx + r * ub[0], vy + r * ub[1]); q2 = (q1[0] + r * ub[0], q1[1] + r * ub[1])
        self.o.append(f'<polyline points="{q1[0]:.1f},{q1[1]:.1f} {q2[0]:.1f},{q2[1]:.1f} {q3[0]:.1f},{q3[1]:.1f}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    def pijl(self, a, b, aantal=1, f=0.5):
        """evenwijdig-teken: '>' op het lijnstuk ab."""
        (x1, y1), (x2, y2) = self.p(a), self.p(b)
        L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L; px, py = -uy, ux
        for k in range(aantal):
            mx, my = x1 + (x2 - x1) * f + ux * 7 * k, y1 + (y2 - y1) * f + uy * 7 * k
            self.o.append(f'<polyline points="{mx - 7 * ux + 5 * px:.1f},{my - 7 * uy + 5 * py:.1f} {mx:.1f},{my:.1f} '
                          f'{mx - 7 * ux - 5 * px:.1f},{my - 7 * uy - 5 * py:.1f}" fill="none" stroke="{INK}" stroke-width="2"/>')
    def svg(self, schaal_noot=True):
        extra = 16 if schaal_noot else 0
        kop = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.W} {self.H + extra}" width="{self.W}" '
               f'style="max-width:100%;height:auto" font-family="sans-serif">'
               f'<rect x="0" y="0" width="{self.W}" height="{self.H + extra}" rx="8" fill="#ffffff"/>')
        noot = (f'<text x="{self.W - 8}" y="{self.H + 8}" text-anchor="end" font-size="11" fill="#6b7280">niet op schaal</text>'
                if schaal_noot else "")
        return kop + "".join(self.o) + noot + "</svg>"

def zwaartepunt(pts): return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))

def driehoek_uit_zijden(a, b, c):
    """zijden: a = BC, b = AC, c = AB → A=(0,0), B=(c,0), C boven AB."""
    a, b, c = float(a), float(b), float(c)
    x = (b * b + c * c - a * a) / (2 * c); y = math.sqrt(max(b * b - x * x, 1e-9))
    return (0, 0), (c, 0), (x, y)

def driehoek_uit_hoeken(ha, hb, basis=6.0):
    """A=(0,0), B=(basis,0), hoeken bij A en B in graden."""
    hc = 180 - ha - hb
    b = basis * math.sin(math.radians(hb)) / math.sin(math.radians(hc))
    return (0, 0), (basis, 0), (b * math.cos(math.radians(ha)), b * math.sin(math.radians(ha)))

def fig_driehoek(namen, pts, zijden=None, hoeken=None, rechts=(), draai=0):
    """zijden: {(i,j): tekst}, hoeken: {i: tekst} (index in namen)."""
    if draai:
        c, s = math.cos(math.radians(draai)), math.sin(math.radians(draai))
        pts = [(x * c - y * s, x * s + y * c) for x, y in pts]
    d = Doek(pts, W=260, H=190); z = zwaartepunt(pts)
    d.veelhoek(pts)
    for (i, j), t in (zijden or {}).items(): d.zijde(pts[i], pts[j], t, z)
    for i, t in (hoeken or {}).items(): d.boog(pts[i], pts[(i + 1) % 3], pts[(i + 2) % 3], t)
    for i in rechts: d.recht(pts[i], pts[(i + 1) % 3], pts[(i + 2) % 3])
    for i, q in enumerate(pts): d.label_bij(q, namen[i], z, vet=True)
    return d.svg()

# =====================================================================
# §3.1 F-hoeken en Z-hoeken — figuur met twee evenwijdige lijnen + snijlijn
# hoeknummers zoals in het boek: 1 linksboven, 2 rechtsboven, 3 rechtsonder, 4 linksonder
# =====================================================================
def kwadrant(t):
    dx, dy = math.cos(t), math.sin(t)
    return 1 if dx < 0 < dy else 2 if dx > 0 and dy > 0 else 3 if dx > 0 > dy else 4

class Evenwijdig:
    def __init__(self, rng, x, punten=("A", "B"), lijnen=("l", "m"), snij="n", pijlen=True, vervorm=0):
        self.vert = rng.random() < 0.3
        alpha = math.radians(rng.uniform(-10, 10) + (90 if self.vert else 0))
        phi = math.radians(x if rng.random() < 0.5 else 180 - x)
        self.ad, self.td = alpha, alpha + phi
        u = (math.cos(self.td), math.sin(self.td))
        tt = 4.0 if ((u[1] < 0) if not self.vert else (u[0] > 0)) else -4.0   # B onder (horizontaal) of rechts (verticaal)
        self.A = (0.0, 0.0); self.B = (u[0] * tt, u[1] * tt)
        self.bd = alpha + math.radians(vervorm)              # vervorm ≠ 0: lijnen niet evenwijdig (alleen figuur)
        self.punten, self.lijnen, self.snij, self.pijlen = punten, lijnen, snij, pijlen
        self.sec = {}
        for P, Q, d in ((punten[0], self.A, self.ad), (punten[1], self.B, self.bd)):
            stralen = sorted([(t % (2 * math.pi)) for t in (d, d + math.pi, self.td, self.td + math.pi)])
            for k in range(4):
                t1, t2 = stralen[k], stralen[(k + 1) % 4] + (2 * math.pi if k == 3 else 0)
                bis = (t1 + t2) / 2; grootte = round(math.degrees(t2 - t1))
                self.sec[(P, kwadrant(bis))] = (bis, grootte)
    def maat(self, P, k):
        g = self.sec[(P, k)][1]
        return g
    def relatie(self, a, b):
        """a, b = (punt, nr) → 'gelijk-F', 'gelijk-Z', 'gelijk-buiten', 'overstaand', 'gestrekt', 'som-binnen', 'som'."""
        (P, i), (Q, j) = a, b
        ba, bb = self.sec[a][0], self.sec[b][0]
        verschil = abs(((ba - bb + math.pi) % (2 * math.pi)) - math.pi)
        if P == Q:
            return "overstaand" if verschil > 3 else "gestrekt"
        binnen = lambda R, t: ((self.B[0] - self.A[0]) * math.cos(t) + (self.B[1] - self.A[1]) * math.sin(t)) * (1 if R == self.punten[0] else -1) > 0
        bi, bj = binnen(P, ba), binnen(Q, bb)
        if verschil < 0.3: return "gelijk-F"
        if verschil > math.pi - 0.3: return "gelijk-Z" if bi and bj else "gelijk-buiten"
        return "som-binnen" if bi and bj else "som"
    def svg(self):
        L = 6.5
        pts = []
        for Q, d in ((self.A, self.ad), (self.B, self.bd)):
            pts += [(Q[0] - L * math.cos(d), Q[1] - L * math.sin(d)), (Q[0] + L * math.cos(d), Q[1] + L * math.sin(d))]
        mid = ((self.A[0] + self.B[0]) / 2, (self.A[1] + self.B[1]) / 2)
        T = 6.5
        pts += [(mid[0] - T * math.cos(self.td), mid[1] - T * math.sin(self.td)), (mid[0] + T * math.cos(self.td), mid[1] + T * math.sin(self.td))]
        D = Doek(pts, W=300, H=220, pad=26)
        for k in range(2):
            D.lijn(pts[2 * k], pts[2 * k + 1])
            if self.pijlen: D.pijl(pts[2 * k], pts[2 * k + 1], f=0.82)
            D.label_bij(pts[2 * k], self.lijnen[k], pts[2 * k + 1], afst=10, vet=True)
        D.lijn(pts[4], pts[5], kleur="#2563eb")
        D.label_bij(pts[5] if pts[5][1] < pts[4][1] else pts[4], self.snij, mid, afst=10, kleur="#2563eb", vet=True)
        for P, Q in zip(self.punten, (self.A, self.B)):
            px = D.p(Q)
            for k in range(1, 5):
                bis = self.sec[(P, k)][0]
                D.tekst((px[0] + 15 * math.cos(bis), px[1] - 15 * math.sin(bis)), str(k), grootte=12)
            # puntnaam: in het grootste vak, verder weg
            bis = max((self.sec[(P, k)] for k in range(1, 5)), key=lambda s: s[1])[0]
            D.tekst((px[0] + 30 * math.cos(bis), px[1] - 30 * math.sin(bis)), P, vet=True)
        return D.svg(schaal_noot=False)

REDEN = {"gelijk-F": "F-hoeken", "gelijk-Z": "Z-hoeken", "overstaand": "overstaande hoeken"}

def uitleg_rel(E, a, b, x):
    """uitleg hoe je van hoek a (= x) naar hoek b komt."""
    r = E.relatie(a, b); ha, hb = h(*a), h(*b)
    if r == "gelijk-F": return f"{ha} en {hb} zijn F-hoeken (zelfde plaats bij de evenwijdige lijnen), dus {hb} = {ha} = {gr(x)}."
    if r == "gelijk-Z": return f"{ha} en {hb} zijn Z-hoeken (tussen de evenwijdige lijnen, aan weerszijden van de snijlijn), dus {hb} = {gr(x)}."
    if r == "overstaand": return f"{ha} en {hb} zijn overstaande hoeken, dus {hb} = {gr(x)}."
    if r == "gestrekt": return f"{ha} en {hb} vormen samen een gestrekte hoek, dus {hb} = 180° − {gr(x)} = {gr(180 - x)}."
    # via een tussenstap: F-hoek naar het andere punt, dan gestrekt/overstaand
    P, i = a; Q, j = b
    k = i                                           # F-hoek van a bij punt Q
    tus = (Q, k); stap1 = f"{ha} = {h(*tus)} (F-hoeken)."
    r2 = E.relatie(tus, b)
    if r2 == "overstaand": return f"{stap1} {h(*tus)} en {hb} zijn overstaande hoeken, dus {hb} = {gr(x)}."
    if r2 == "gestrekt": return f"{stap1} {h(*tus)} en {hb} vormen samen een gestrekte hoek, dus {hb} = 180° − {gr(x)} = {gr(180 - x)}."
    return f"{stap1} Dus {hb} = {gr(x)}."

def maat_via(E, a, b, x):
    r = E.relatie(a, b)
    if r in ("gelijk-F", "gelijk-Z", "gelijk-buiten", "overstaand"): return x
    return 180 - x

def ev_opzet(rng, pijlen=True):
    x = keuze(rng, [v for v in range(38, 143) if v != 90 and abs(v - 90) > 4])
    pn = keuze(rng, [("A", "B"), ("P", "Q"), ("C", "D"), ("E", "F"), ("K", "L"), ("S", "T")])
    ln = keuze(rng, [("l", "m"), ("k", "l"), ("p", "q"), ("m", "n"), ("a", "b")])
    sn = keuze(rng, [s for s in "nrtsv" if s not in ln])
    E = Evenwijdig(rng, x, pn, ln, sn, pijlen)
    # zorg dat x hoort bij een echte hoek in de figuur
    i = keuze(rng, [k for k in range(1, 5) if E.maat(pn[0], k) == x]) if any(E.maat(pn[0], k) == x for k in range(1, 5)) else None
    if i is None: return ev_opzet(rng, pijlen)
    return E, x, pn, ln, sn, i

def q31_bereken(rng):
    E, x, (P, Q), (l, m), s, i = ev_opzet(rng)
    j = rng.randint(1, 4); doel = keuze(rng, [(Q, j), (Q, j), (P, j % 4 + 1)])
    if doel == (P, i): doel = (Q, j)
    y = maat_via(E, (P, i), doel, x)
    intro = keuze(rng, [f"De lijnen {l} en {m} zijn evenwijdig en worden gesneden door lijn {s}.",
                        f"Lijn {l} loopt evenwijdig aan lijn {m}. Lijn {s} snijdt beide lijnen.",
                        f"In de figuur is {l} ∥ {m}; de snijlijn {s} gaat door {P} en {Q}."])
    return IN(f"{intro} Gegeven: {h(P, i)} = {gr(x)}. Bereken {h(*doel)} in graden.", str(y),
              uitleg_rel(E, (P, i), doel, x), figuur=E.svg())

def gelijk_paar(E, P, Q, soort):
    paren = [((P, i), (Q, j)) for i in range(1, 5) for j in range(1, 5) if E.relatie((P, i), (Q, j)) == soort]
    return paren

def q31_naam(rng):
    E, x, (P, Q), (l, m), s, i = ev_opzet(rng)
    soort = keuze(rng, ["gelijk-F", "gelijk-F", "gelijk-Z", "gelijk-Z", "overstaand"])
    if soort == "overstaand": a = (P, rng.randint(1, 4)); b = (P, (a[1] + 1) % 4 + 1)
    else: a, b = keuze(rng, gelijk_paar(E, P, Q, soort))
    if rng.random() < 0.5: a, b = b, a
    goed = REDEN[soort]
    opties = ["F-hoeken", "Z-hoeken", "overstaande hoeken", "samen 180°"]
    vr = keuze(rng, [f"De lijnen {l} en {m} zijn evenwijdig. Hoe heten de hoeken {h(*a)} en {h(*b)}?",
                     f"{l} ∥ {m}. Waarom is {h(*a)} gelijk aan {h(*b)}? Het zijn …",
                     f"Lijn {s} snijdt de evenwijdige lijnen {l} en {m}. Wat voor hoeken zijn {h(*a)} en {h(*b)}?"])
    return MC(vr, goed, [o for o in opties if o != goed], uitleg_rel(E, a, b, E.maat(*a)), figuur=E.svg())

def q31_wo_reden(rng, waar):
    E, x, (P, Q), (l, m), s, i = ev_opzet(rng)
    soort = keuze(rng, ["gelijk-F", "gelijk-Z"])
    a, b = keuze(rng, gelijk_paar(E, P, Q, soort))
    zeg = REDEN[soort] if waar else REDEN["gelijk-Z" if soort == "gelijk-F" else "gelijk-F"]
    return WO(f"De lijnen {l} en {m} zijn evenwijdig. Bewering: {h(*a)} = {h(*b)}, want het zijn {zeg}.", waar,
              uitleg_rel(E, a, b, E.maat(*a)) + ("" if waar else f" Het zijn dus geen {zeg}."), figuur=E.svg())

def q31_som(rng):
    E, x, (P, Q), (l, m), s, i = ev_opzet(rng)
    paren = [((P, a), (Q, b)) for a in range(1, 5) for b in range(1, 5) if E.relatie((P, a), (Q, b)) in ("som-binnen", "gelijk-Z")]
    a, b = keuze(rng, paren)
    xa = E.maat(*a); xb = E.maat(*b); som = xa + xb
    vr = keuze(rng, [f"De lijnen {l} en {m} zijn evenwijdig. {h(*a)} = {gr(xa)}. Hoeveel graden zijn {h(*a)} en {h(*b)} samen?",
                     f"Lijn {s} snijdt de evenwijdige lijnen {l} en {m}; {h(*a)} is {gr(xa)}. Bereken {h(*a)} + {h(*b)}."])
    return IN(vr, str(som), uitleg_rel(E, a, b, xa) + f" Samen: {gr(xa)} + {gr(xb)} = {gr(som)}.", figuur=E.svg())

def q31_evenwijdig_wo(rng, waar):
    x = keuze(rng, [v for v in range(40, 141) if abs(v - 90) > 6])
    pn = keuze(rng, [("P", "Q"), ("R", "S"), ("V", "W")]); ln = keuze(rng, [("k", "l"), ("p", "q"), ("x", "y")])
    E = Evenwijdig(rng, x, pn, ln, "n", pijlen=False)
    P, Q = pn
    soort = keuze(rng, ["gelijk-F", "gelijk-Z", "som-binnen"])
    paren = [((P, a), (Q, b)) for a in range(1, 5) for b in range(1, 5) if E.relatie((P, a), (Q, b)) == soort]
    a, b = keuze(rng, paren); xa = E.maat(*a); xb = E.maat(*b)
    if not waar: xb = xb + keuze(rng, [-4, -3, -2, 2, 3, 4])
    if soort == "som-binnen":
        uit = (f"{h(*a)} en {h(*b)} liggen tussen de lijnen aan dezelfde kant van de snijlijn. Bij evenwijdige lijnen zijn ze samen 180°. "
               f"Hier: {gr(xa)} + {gr(xb)} = {gr(xa + xb)}" + (", dus evenwijdig." if waar else ", niet 180°, dus niet evenwijdig."))
    else:
        uit = (f"{h(*a)} en {h(*b)} zijn {REDEN[soort]}. Ze zijn " + ("even groot, dus de lijnen zijn evenwijdig."
               if waar else f"niet even groot ({gr(xa)} en {gr(xb)}), dus de lijnen zijn niet evenwijdig."))
    return WO(f"Lijn n snijdt de lijnen {ln[0]} en {ln[1]} in de punten {P} en {Q}. Gemeten is {h(*a)} = {gr(xa)} en {h(*b)} = {gr(xb)}. "
              f"Bewering: de lijnen {ln[0]} en {ln[1]} zijn evenwijdig.", waar, uit, figuur=E.svg())

def trapezium_pts(rng):
    a1, a2 = rng.uniform(55, 80), rng.uniform(55, 80)
    hgt = 3.0; L = 8.0
    A = (0, 0); B = (L, 0)
    D = (hgt / math.tan(math.radians(a1)), hgt); C = (L - hgt / math.tan(math.radians(a2)), hgt)
    return [A, B, C, D]

def q31_trapezium(rng):
    nm = keuze(rng, ["ABCD", "PQRS", "KLMN", "EFGH", "STUV"])
    pts = trapezium_pts(rng); x = rng.randint(48, 82); y = rng.randint(48, 82)
    d = Doek(pts, W=280, H=150); z = zwaartepunt(pts); d.veelhoek(pts)
    d.pijl(pts[0], pts[1]); d.pijl(pts[3], pts[2])
    vraag = rng.randrange(4)
    hk = lambda k: f"∠{nm[k]}"
    gegeven = {0: x, 1: y}
    if vraag < 2:
        doel = 3 if vraag == 0 else 2; bron = 0 if vraag == 0 else 1; ant = 180 - gegeven[bron]
        uit = f"{nm[0]}{nm[1]} ∥ {nm[3]}{nm[2]}. {hk(bron)} en {hk(doel)} liggen tussen de evenwijdige zijden aan dezelfde kant, dus samen 180°: {hk(doel)} = 180° − {gr(gegeven[bron])} = {gr(ant)}."
        d.boog(pts[bron], pts[(bron + 1) % 4], pts[(bron + 3) % 4], gr(gegeven[bron]))
        vr = f"Vierhoek {nm} is een trapezium met {nm[0]}{nm[1]} ∥ {nm[3]}{nm[2]}. {hk(bron)} = {gr(gegeven[bron])}. Bereken {hk(doel)}."
    else:
        doel = 2 if vraag == 2 else 3
        ant = 180 - (y if doel == 2 else x)
        d.boog(pts[0], pts[1], pts[3], gr(x)); d.boog(pts[1], pts[2], pts[0], gr(y))
        uit = (f"In een trapezium met {nm[0]}{nm[1]} ∥ {nm[3]}{nm[2]} zijn ∠{nm[0]} + ∠{nm[3]} = 180° en ∠{nm[1]} + ∠{nm[2]} = 180°. "
               f"Dus {hk(doel)} = 180° − {gr(y if doel == 2 else x)} = {gr(ant)}.")
        vr = keuze(rng, [f"Trapezium {nm} heeft {nm[0]}{nm[1]} ∥ {nm[3]}{nm[2]}, ∠{nm[0]} = {gr(x)} en ∠{nm[1]} = {gr(y)}. Hoe groot is {hk(doel)}?",
                         f"In trapezium {nm} lopen {nm[0]}{nm[1]} en {nm[3]}{nm[2]} evenwijdig. Gegeven zijn ∠{nm[0]} = {gr(x)} en ∠{nm[1]} = {gr(y)}. Bereken {hk(doel)}."])
    for i, q in enumerate(pts): d.label_bij(q, nm[i], z, vet=True)
    return IN(vr, str(ant), uit, figuur=d.svg())

def q31_trap_zijden(rng):
    """E5: welke zijden van de vierhoek zijn evenwijdig (roosterpunten)."""
    while True:
        A = (rng.randint(0, 3), rng.randint(0, 2)); dx, dy = keuze(rng, [(1, 3), (3, 1), (2, 3), (1, 2), (2, 1), (0, 1), (3, 2)])
        k1, k2 = rng.randint(1, 2), rng.randint(2, 3)
        B = (A[0] + rng.randint(4, 6), A[1] + rng.randint(-1, 1))
        D = (A[0] + dx * k1 - rng.randint(-1, 1), A[1] + dy * k1 + 2)
        C = (D[0] + (B[0] - A[0]) * k2 // 3 + rng.randint(-1, 1), D[1] + (B[1] - A[1]) * k2 // 3)
        # dwing AB ∥ DC: C = D + t·(B − A) met t rationeel
        t = F(rng.randint(1, 2), 2) if (B[0] - A[0]) % 2 == 0 and (B[1] - A[1]) % 2 == 0 else F(1)
        if t == 1: t = F(rng.randint(1, 3), 3) if (B[0] - A[0]) % 3 == 0 and (B[1] - A[1]) % 3 == 0 else F(1, 1)
        C = (D[0] + int(t * (B[0] - A[0])), D[1] + int(t * (B[1] - A[1])))
        if t == 1: continue
        par = lambda p, q, r, s: (q[0] - p[0]) * (s[1] - r[1]) == (q[1] - p[1]) * (s[0] - r[0])
        if par(A, D, B, C) or par(A, C, B, D): continue
        if min(D[0], C[0]) < 0 or max(C[1], D[1]) > 9 or max(B[0], C[0]) > 10: continue
        break
    nm = keuze(rng, ["ABCD", "PQRS", "KLMN"])
    pts = [A, B, C, D]
    rot = rng.randrange(4); pts = pts[rot:] + pts[:rot]            # andere zijden evenwijdig per vraag
    zijde = lambda i, j: nm[i] + nm[j]
    idx = {A: 0, B: 1, C: 2, D: 3}
    i_par = [(pts.index(A), pts.index(B)), (pts.index(D), pts.index(C))]
    goed = f"{zijde(*sorted(i_par[0]))} en {zijde(*sorted(i_par[1]))}"
    alle = [(0, 1), (1, 2), (2, 3), (0, 3)]
    rest = [p for p in alle if tuple(sorted(p)) not in [tuple(sorted(q)) for q in i_par]]
    fout = [f"{zijde(*rest[0])} en {zijde(*rest[1])}", f"{zijde(0, 2)} en {zijde(1, 3)}",
            f"{zijde(*sorted(i_par[0]))} en {zijde(*rest[0])}"]
    co = ", ".join(f"{nm[i]}({p[0]}, {p[1]})" for i, p in enumerate(pts))
    d = rooster(pts, [nm[i] for i in range(4)], veelhoek=True)
    return MC(f"Vierhoek {nm} heeft de hoekpunten {co}. Het is een trapezium. Welke twee zijden lopen evenwijdig?",
              goed, fout, f"Een trapezium heeft twee evenwijdige zijden. Tel de roosterstappen: {goed} gaan in dezelfde richting "
              f"(even veel naar rechts per stap omhoog), de andere zijden niet.", figuur=d)

def q31_driehoek_ev(rng):
    nm = keuze(rng, ["ABC", "KLM", "PQR"]); a = rng.randint(40, 75); b = rng.randint(40, 75)
    A, B, C = driehoek_uit_hoeken(a, b); f = rng.uniform(0.45, 0.6)
    Dp = (A[0] + (C[0] - A[0]) * f, A[1] + (C[1] - A[1]) * f); Ep = (B[0] + (C[0] - B[0]) * f, B[1] + (C[1] - B[1]) * f)
    dn, en = keuze(rng, [("D", "E"), ("S", "T"), ("U", "V")])
    d = Doek([A, B, C], W=260, H=200); z = zwaartepunt([A, B, C]); d.veelhoek([A, B, C]); d.lijn(Dp, Ep)
    d.pijl(A, B); d.pijl(Dp, Ep)
    d.boog(A, B, C, gr(a)); d.boog(B, C, A, gr(b))
    for q, t in ((A, nm[0]), (B, nm[1]), (C, nm[2])): d.label_bij(q, t, z, vet=True)
    d.label_bij(Dp, dn, Ep, vet=True); d.label_bij(Ep, en, Dp, vet=True)
    vraag = rng.randrange(4)
    c = 180 - a - b
    if vraag == 0: doel, ant, uit = f"∠{nm[2]}{dn}{en}", a, f"{dn}{en} ∥ {nm[0]}{nm[1]}, dus ∠{nm[2]}{dn}{en} en ∠{nm[0]} zijn F-hoeken: {gr(a)}."
    elif vraag == 1: doel, ant, uit = f"∠{nm[2]}{en}{dn}", b, f"{dn}{en} ∥ {nm[0]}{nm[1]}, dus ∠{nm[2]}{en}{dn} en ∠{nm[1]} zijn F-hoeken: {gr(b)}."
    elif vraag == 2: doel, ant, uit = f"∠{nm[0]}{dn}{en}", 180 - a, f"∠{nm[2]}{dn}{en} = {gr(a)} (F-hoeken). ∠{nm[0]}{dn}{en} vormt daarmee een gestrekte hoek: 180° − {gr(a)} = {gr(180 - a)}."
    else: doel, ant, uit = f"∠{nm[2]}", c, f"De hoeken van een driehoek zijn samen 180°: ∠{nm[2]} = 180° − {gr(a)} − {gr(b)} = {gr(c)}."
    return IN(f"In △{nm} ligt {dn} op {nm[0]}{nm[2]} en {en} op {nm[1]}{nm[2]}, met {dn}{en} ∥ {nm[0]}{nm[1]}. "
              f"∠{nm[0]} = {gr(a)} en ∠{nm[1]} = {gr(b)}. Bereken {doel}.", str(ant), uit, figuur=d.svg())

def q31_zandloper_hoek(rng):
    """boek opdracht 4: PQ ∥ ST, QT en PS snijden elkaar in R."""
    p = rng.randint(55, 95); q = rng.randint(30, 60)
    P, Q, R = (1.8, 3.2), (-2.5, 0), (2.6, 0)
    # bouw met echte hoeken: Q=(0,0), R op x-as, P via hoeken
    Q = (0, 0); R = (5.0, 0)
    r1 = 180 - p - q
    Ppt = driehoek_uit_hoeken(q, r1, basis=5.0)[2]
    k = rng.uniform(0.5, 0.7)
    T = (R[0] + k * (R[0] - Q[0]), 0); S = (R[0] + k * (R[0] - Ppt[0]), -k * Ppt[1])
    nm = keuze(rng, [("P", "Q", "R", "S", "T"), ("A", "B", "M", "C", "D"), ("K", "L", "M", "N", "O")])
    d = Doek([Ppt, Q, R, S, T], W=300, H=210)
    d.veelhoek([Ppt, Q, R]); d.veelhoek([R, T, S])
    d.pijl(Q, Ppt); d.pijl(T, S)
    d.boog(Ppt, Q, R, gr(p)); d.boog(Q, R, Ppt, gr(q))
    zz = zwaartepunt([Ppt, Q, S, T])
    for qq, t in zip((Ppt, Q, R, S, T), nm): d.label_bij(qq, t, zz if t != nm[2] else (R[0], R[1] + 3), vet=True)
    P_, Q_, R_, S_, T_ = nm
    vraag = rng.randrange(3)
    if vraag == 0: doel, ant, uit = f"∠{S_}", p, f"{P_}{Q_} ∥ {T_}{S_}, dus ∠{S_} = ∠{P_} (Z-hoeken) = {gr(p)}."
    elif vraag == 1: doel, ant, uit = f"∠{T_}", q, f"{P_}{Q_} ∥ {T_}{S_}, dus ∠{T_} = ∠{Q_} (Z-hoeken) = {gr(q)}."
    else: doel, ant, uit = f"∠{S_}{R_}{T_}", r1, f"∠{P_}{R_}{Q_} = 180° − {gr(p)} − {gr(q)} = {gr(r1)}. ∠{S_}{R_}{T_} is de overstaande hoek, dus ook {gr(r1)}."
    return IN(f"De lijnstukken {P_}{S_} en {Q_}{T_} snijden elkaar in {R_}, en {P_}{Q_} ∥ {T_}{S_}. ∠{P_} = {gr(p)} en ∠{Q_} = {gr(q)}. Bereken {doel}.",
              str(ant), uit, figuur=d.svg())

def q31_ruit(rng):
    x = rng.randint(100, 140) if rng.random() < 0.5 else rng.randint(40, 80)
    ctx = keuze(rng, [("een schaarlamp", "het lattenwerk van de schaarlamp"), ("een plantenrekje", "het plantenrekje"),
                      ("een uitschuifbaar traphek", "het traphek"), ("een harmonica-kapstok", "de kapstok")])
    stomp = rng.random() < 0.5
    ant = max(x, 180 - x) if stomp else min(x, 180 - x)
    return IN(f"{ctx[0][0].upper() + ctx[0][1:]} bestaat uit evenwijdige latten die ruiten vormen. Eén hoek in een ruit van {ctx[1]} is {gr(x)}. "
              f"Hoe groot is de {'stompe' if stomp else 'scherpe'} hoek in de ruit ernaast?", str(ant),
              f"De latten zijn evenwijdig, dus via F-hoeken zijn de hoeken in alle ruiten gelijk: {gr(x)} en 180° − {gr(x)} = {gr(180 - x)}. "
              f"De {'stompe' if stomp else 'scherpe'} hoek is {gr(ant)}.")

def q31_parallellogram(rng):
    nm = keuze(rng, ["ABCD", "EFGH", "PQRS", "KLMN"]); x = keuze(rng, [v for v in range(42, 139) if abs(v - 90) > 5])
    doel = rng.randrange(1, 4); ant = x if doel == 2 else 180 - x
    reden = "overstaande hoeken van een parallellogram zijn gelijk (twee keer Z-hoeken)" if doel == 2 else "de hoeken liggen tussen evenwijdige zijden aan dezelfde kant, dus samen 180°"
    return IN(keuze(rng, [f"In parallellogram {nm} is ∠{nm[0]} = {gr(x)}. Bereken ∠{nm[doel]}.",
                          f"Vierhoek {nm} is een parallellogram met ∠{nm[0]} = {gr(x)}. Hoeveel graden is ∠{nm[doel]}?"]),
              str(ant), f"In een parallellogram lopen de overstaande zijden evenwijdig; {reden}. ∠{nm[doel]} = {gr(ant)}.")

def q31_wo_begrip(rng, waar):
    T = [("Als twee evenwijdige lijnen gesneden worden door een andere lijn, ontstaan er gelijke hoeken.", "Dat zijn F-hoeken en Z-hoeken."),
         ("Als twee F-hoeken even groot zijn, dan zijn de lijnen evenwijdig.", "Het omgekeerde geldt ook: gelijke F-hoeken → evenwijdige lijnen."),
         ("Een vierhoek waarvan twee zijden evenwijdig lopen, heet een trapezium.", "Zo staat het in het boek (§3.1)."),
         ("Z-hoeken liggen tussen de evenwijdige lijnen, aan weerszijden van de snijlijn.", "Daarom lijken ze samen op de letter Z."),
         ("Als twee Z-hoeken even groot zijn, dan zijn de lijnen evenwijdig.", "Gelijke Z-hoeken → evenwijdige lijnen."),
         ("Twee hoeken tussen evenwijdige lijnen aan dezelfde kant van de snijlijn zijn samen 180°.", "De ene is via een F-hoek de buurhoek van de andere.")]
    O = [("F-hoeken liggen aan weerszijden van de snijlijn, tussen de evenwijdige lijnen.", "Dat zijn Z-hoeken; F-hoeken liggen op dezelfde plaats bij elk snijpunt."),
         ("Bij twee lijnen die niet evenwijdig zijn, zijn F-hoeken toch altijd gelijk.", "Alleen bij evenwijdige lijnen zijn F-hoeken gelijk."),
         ("Een trapezium heeft altijd vier even lange zijden.", "Een trapezium heeft twee evenwijdige zijden; de lengtes mogen verschillen."),
         ("Overstaande hoeken zijn samen altijd 180°.", "Overstaande hoeken zijn gelijk; hoeken die samen een gestrekte hoek vormen zijn samen 180°."),
         ("Z-hoeken zijn samen altijd 180°.", "Z-hoeken zijn even groot."),
         ("In een trapezium zijn alle vier de hoeken altijd even groot.", "Alleen de hoeken aan één been (tussen de evenwijdige zijden) zijn samen 180°.")]
    v, u = keuze(rng, T if waar else O)
    return WO(v, waar, u)

# =====================================================================
# §3.2 Spiegelen
# =====================================================================
def rooster(pts, namen, veelhoek=False, lijn=None, extra=(), xr=None, yr=None):
    """assenstelsel met roosterpunten; lijn = ('x', k) of ('y', k)."""
    alle = list(pts) + [p for p, _ in extra]
    x0 = min([0] + [p[0] for p in alle]) - 1; x1 = max([0] + [p[0] for p in alle]) + 1
    y0 = min([0] + [p[1] for p in alle]) - 1; y1 = max([0] + [p[1] for p in alle]) + 1
    if lijn and lijn[0] == "x": x0, x1 = min(x0, lijn[1] - 1), max(x1, lijn[1] + 1)
    if lijn and lijn[0] == "y": y0, y1 = min(y0, lijn[1] - 1), max(y1, lijn[1] + 1)
    e = 20 if max(x1 - x0, y1 - y0) <= 14 else 16
    W, H = (x1 - x0) * e + 30, (y1 - y0) * e + 30
    P = lambda q: (15 + (q[0] - x0) * e, 15 + (y1 - q[1]) * e)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" style="max-width:100%;height:auto" font-family="sans-serif">',
         f'<rect width="{W}" height="{H}" rx="8" fill="#ffffff"/>']
    for x in range(x0, x1 + 1): o.append(f'<line x1="{P((x, y0))[0]}" y1="{P((x, y0))[1]}" x2="{P((x, y1))[0]}" y2="{P((x, y1))[1]}" stroke="#e5e7eb"/>')
    for y in range(y0, y1 + 1): o.append(f'<line x1="{P((x0, y))[0]}" y1="{P((x0, y))[1]}" x2="{P((x1, y))[0]}" y2="{P((x1, y))[1]}" stroke="#e5e7eb"/>')
    o.append(f'<line x1="{P((x0, 0))[0]}" y1="{P((x0, 0))[1]}" x2="{P((x1, 0))[0]}" y2="{P((x1, 0))[1]}" stroke="{INK}" stroke-width="1.5"/>')
    o.append(f'<line x1="{P((0, y0))[0]}" y1="{P((0, y0))[1]}" x2="{P((0, y1))[0]}" y2="{P((0, y1))[1]}" stroke="{INK}" stroke-width="1.5"/>')
    for x in range(x0 + 1, x1):
        if x: o.append(f'<text x="{P((x, 0))[0]}" y="{P((x, 0))[1] + 13}" text-anchor="middle" font-size="10" fill="#6b7280">{x}</text>')
    for y in range(y0 + 1, y1):
        if y: o.append(f'<text x="{P((0, y))[0] - 5}" y="{P((0, y))[1] + 4}" text-anchor="end" font-size="10" fill="#6b7280">{y}</text>')
    o.append(f'<text x="{P((0, 0))[0] - 5}" y="{P((0, 0))[1] + 13}" text-anchor="end" font-size="10" fill="#6b7280">0</text>')
    if lijn:
        a, b = ((lijn[1], y0), (lijn[1], y1)) if lijn[0] == "x" else ((x0, lijn[1]), (x1, lijn[1]))
        o.append(f'<line x1="{P(a)[0]}" y1="{P(a)[1]}" x2="{P(b)[0]}" y2="{P(b)[1]}" stroke="{ROOD}" stroke-width="2" stroke-dasharray="6 4"/>')
        o.append(f'<text x="{P(b)[0] + (8 if lijn[0] == "x" else -8)}" y="{P(b)[1] + (10 if lijn[0] == "x" else -6)}" font-size="13" fill="{ROOD}" font-weight="bold">s</text>')
    if veelhoek and len(pts) > 2:
        o.append('<polygon points="' + " ".join(f"{P(q)[0]},{P(q)[1]}" for q in pts) + f'" fill="{VUL}" fill-opacity="0.7" stroke="{ACC}" stroke-width="2"/>')
    for q, t in list(zip(pts, namen)) + list(extra):
        o.append(f'<circle cx="{P(q)[0]}" cy="{P(q)[1]}" r="3.5" fill="{ACC}"/>')
        o.append(f'<text x="{P(q)[0] + 7}" y="{P(q)[1] - 6}" font-size="13" font-weight="bold" fill="{INK}">{t}</text>')
    o.append("</svg>")
    return "".join(o)

def pt(p): return f"({n(p[0])}, {n(p[1])})"
def rpunt(rng, r=6):
    while True:
        p = (rng.randint(-r, r), rng.randint(-r, r))
        if p[0] and p[1] and abs(p[0]) != abs(p[1]): return p

def spiegel(p, hoe, k=0, M=(0, 0)):
    x, y = p
    return {"y-as": (-x, y), "x-as": (x, -y), "oorsprong": (-x, -y), "x=k": (2 * k - x, y), "y=k": (x, 2 * k - y),
            "punt": (2 * M[0] - x, 2 * M[1] - y)}[hoe]

def q32_as_mc(rng):
    p = rpunt(rng); hoe = keuze(rng, ["y-as", "x-as", "oorsprong"]); nm = keuze(rng, "KLMPRT")
    goed = spiegel(p, hoe)
    fout = [spiegel(p, o) for o in ("y-as", "x-as", "oorsprong") if o != hoe] + [(p[1], p[0]), (-p[1], -p[0])]
    tekst = {"y-as": "de y-as", "x-as": "de x-as", "oorsprong": "de oorsprong O(0, 0)"}[hoe]
    regel = {"y-as": "Bij spiegelen in de y-as blijft de y-coördinaat gelijk en krijgt de x-coördinaat het andere teken.",
             "x-as": "Bij spiegelen in de x-as blijft de x-coördinaat gelijk en krijgt de y-coördinaat het andere teken.",
             "oorsprong": "Bij spiegelen in de oorsprong krijgen beide coördinaten het andere teken (draaiing over 180°)."}[hoe]
    return MC(keuze(rng, [f"Punt {nm}{pt(p)} wordt gespiegeld in {tekst}. Wat zijn de coördinaten van het spiegelbeeld?",
                          f"Je spiegelt punt {nm}{pt(p)} in {tekst}. Welk punt krijg je?"]),
              pt(goed), [pt(f) for f in fout], regel + f" {nm}{pt(p)} → {pt(goed)}.",
              figuur=rooster([p], [nm]))

def q32_lijn(rng):
    p = rpunt(rng, 5); as_ = keuze(rng, ["x", "y"]); k = keuze(rng, [v for v in range(-4, 5) if v not in (0, p[0] if as_ == "x" else p[1])])
    hoe = "x=k" if as_ == "x" else "y=k"; b = spiegel(p, hoe, k); nm = keuze(rng, "ABCDE")
    vraag = "x" if as_ == "x" else "y"; i = 0 if as_ == "x" else 1
    afst = abs(p[i] - k)
    return IN(f"Lijn s is de lijn {as_} = {n(k)}. Punt {nm}{pt(p)} wordt gespiegeld in lijn s. Wat is de {vraag}-coördinaat van het spiegelbeeld?",
              sleutel(F(b[i])), f"{nm} ligt {afst} {'hokje' if afst == 1 else 'hokjes'} van lijn s. Het spiegelbeeld ligt even ver aan de andere kant: "
              f"{vraag} = {n(k)} {'+' if p[i] < k else '−'} {afst} = {n(b[i])}. De andere coördinaat blijft {n(p[1 - i])}.",
              figuur=rooster([p], [nm], lijn=(as_, k)))

def q32_punt(rng):
    p = rpunt(rng, 5); M = (rng.randint(-3, 3), rng.randint(-3, 3))
    while M == p or M == (0, 0) and rng.random() < 0.7: M = (rng.randint(-3, 3), rng.randint(-3, 3))
    b = spiegel(p, "punt", M=M); nm = keuze(rng, "PQRKL"); i = rng.randrange(2); c = "xy"[i]
    return IN(f"Punt {nm}{pt(p)} wordt gespiegeld in punt M{pt(M)}. Bereken de {c}-coördinaat van het spiegelbeeld.",
              sleutel(F(b[i])), f"M ligt midden tussen {nm} en zijn spiegelbeeld. Van {nm} naar M: {c} verandert {n(M[i] - p[i])}. "
              f"Doe dat nog een keer vanaf M: {c} = {n(M[i])} + {n(M[i] - p[i])} = {n(b[i])}. Spiegelbeeld: {pt(b)}.",
              figuur=rooster([p, M], [nm, "M"]))

def q32_midden(rng):
    p = rpunt(rng, 5); M = (rng.randint(-3, 3), rng.randint(-3, 3))
    b = spiegel(p, "punt", M=M); i = rng.randrange(2); c = "xy"[i]; nm, bn = keuze(rng, [("K", "K'"), ("A", "B"), ("P", "R")])
    if b == p: return q32_midden(rng)
    return IN(f"Punt {bn}{pt(b)} is het spiegelbeeld van punt {nm}{pt(p)} bij spiegelen in een punt M. Bereken de {c}-coördinaat van M.",
              sleutel(F(M[i])), f"Bij spiegelen in een punt ligt M precies midden tussen {nm} en {bn}: {c} = ({n(p[i])} + {n(b[i])}) / 2 = {n(M[i])}.",
              figuur=rooster([p, b], [nm, bn]))

def q32_afstand(rng):
    soort = rng.randrange(3); d = F(rng.randint(15, 60), 10)
    nm = keuze(rng, "KPQV")
    if soort == 0:
        return IN(f"Punt {nm} ligt {n(d)} cm van lijn s. Je spiegelt {nm} in lijn s. Hoeveel cm ligt {nm} van zijn spiegelbeeld?", sleutel(2 * d),
                  f"Het spiegelbeeld ligt even ver aan de andere kant van s: {n(d)} + {n(d)} = {n(2 * d)} cm.")
    if soort == 1:
        return IN(f"Lijnstuk {nm}M is {n(d)} cm. Je spiegelt punt {nm} in punt M; het spiegelbeeld heet R. Hoe lang is {nm}R?", sleutel(2 * d),
                  f"M ligt midden tussen {nm} en R, dus MR = {nm}M = {n(d)} cm en {nm}R = {n(2 * d)} cm.")
    return IN(f"Punt {nm} en zijn spiegelbeeld in lijn s liggen {n(2 * d)} cm van elkaar. Hoeveel cm ligt {nm} van lijn s?", sleutel(d),
              f"De symmetrieas ligt precies in het midden: {n(2 * d)} : 2 = {n(d)} cm.")

def q32_behoud(rng):
    nm = drie(rng); bn = drie(rng, (nm,)); zij = F(rng.randint(25, 95), 10); hk = rng.randint(28, 110)
    hoe = keuze(rng, ["in lijn s", "in punt P"])
    if rng.random() < 0.5:
        return IN(f"△{nm} wordt gespiegeld {hoe}; het spiegelbeeld is △{bn} ({nm[0]} → {bn[0]}, {nm[1]} → {bn[1]}, {nm[2]} → {bn[2]}). "
                  f"{nm[0]}{nm[1]} = {n(zij)} cm. Hoe lang is {bn[0]}{bn[1]}?", sleutel(zij),
                  f"Bij spiegelen blijven de lengtes gelijk: {bn[0]}{bn[1]} = {nm[0]}{nm[1]} = {n(zij)} cm.")
    return IN(f"Je spiegelt △{nm} {hoe} en krijgt △{bn} ({nm[0]} → {bn[0]}, {nm[1]} → {bn[1]}, {nm[2]} → {bn[2]}). ∠{nm[1]} = {gr(hk)}. Hoe groot is ∠{bn[1]}?",
              str(hk), f"Bij spiegelen blijven de hoeken gelijk: ∠{bn[1]} = ∠{nm[1]} = {gr(hk)}. Het spiegelbeeld is gelijkvormig (zelfs even groot).")

FIG = {"vierkant": (1, 1), "rechthoek": (1, 1), "ruit": (1, 1), "parallellogram": (0, 1), "vlieger": (1, 0),
       "gelijkbenig trapezium": (1, 0), "gelijkbenige driehoek": (1, 0), "gelijkzijdige driehoek": (1, 0)}

def q32_figuren(rng):
    soort = rng.randrange(3)
    if soort == 0:
        goed = "parallellogram"; fout = rng.sample([f for f, (l, p) in FIG.items() if l == 1], 3)
        v = "Welke figuur is wel puntsymmetrisch, maar niet lijnsymmetrisch?"
    elif soort == 1:
        goed = keuze(rng, [f for f, (l, p) in FIG.items() if p == 0]); fout = rng.sample([f for f, (l, p) in FIG.items() if p == 1], 3)
        v = keuze(rng, ["Welke figuur is niet puntsymmetrisch?", "Welke figuur is niet draaisymmetrisch over 180°?"])
    else:
        goed = keuze(rng, [f for f, (l, p) in FIG.items() if l and p]); fout = rng.sample([f for f, (l, p) in FIG.items() if not (l and p)], 3)
        v = "Welke figuur is zowel lijnsymmetrisch als puntsymmetrisch?"
    tab = "; ".join(f"{f}: {'lijn' if l else ''}{' + ' if l and p else ''}{'punt' if p else ''}" for f, (l, p) in FIG.items() if f in [goed] + fout)
    return MC(v, goed, fout, f"Puntsymmetrisch = draaisymmetrisch over 180°. Overzicht: {tab}.")

LETTERS_P = "NSZ"; LETTERS_L = "AMTUVWY"; LETTERS_GEEN = "FGJLPR"
def q32_letters(rng):
    if rng.random() < 0.5:
        goed = keuze(rng, LETTERS_P); fout = rng.sample(LETTERS_L + LETTERS_GEEN, 3)
        v = "Welke hoofdletter is puntsymmetrisch (draaisymmetrisch over 180°)?"
        u = f"Draai je {goed} een halve slag (180°), dan zie je weer {goed}. Bij {', '.join(fout)} lukt dat niet."
    else:
        goed = keuze(rng, LETTERS_L); fout = rng.sample(LETTERS_P + LETTERS_GEEN, 3)
        v = "Welke hoofdletter is lijnsymmetrisch?"
        u = f"{goed} heeft een symmetrieas. {', '.join(fout)} hebben geen symmetrieas (N, S en Z zijn wel puntsymmetrisch)."
    return MC(v, goed, fout, u)

def q32_wo(rng, waar):
    T = [("Een puntsymmetrische figuur is draaisymmetrisch over 180°.", "Spiegelen in een punt is hetzelfde als een halve draai."),
         ("Een figuur die na spiegelen ontstaat, is gelijkvormig met de oorspronkelijke figuur.", "Lengtes en hoeken blijven gelijk."),
         ("Bij spiegelen in een lijn moet je de figuur eerst omkeren om hem in dezelfde stand te krijgen.", "Dat zegt de theorie van §3.2."),
         ("Bij spiegelen in een punt hoef je de figuur niet om te keren: draaien is genoeg.", "Spiegelen in een punt = draaien over 180°."),
         ("De lijn waarin je spiegelt, is de symmetrieas van de nieuwe figuur.", "Door spiegelen in een lijn ontstaat een lijnsymmetrische figuur."),
         ("Het lijnstuk tussen een punt en zijn spiegelbeeld staat loodrecht op de spiegellijn.", "Daarom leg je de geodriehoek met de middellijn op de spiegellijn."),
         ("Bij spiegelen in punt M ligt M midden tussen een punt en zijn spiegelbeeld.", "Daarom leg je het 0-punt van de geodriehoek op M."),
         ("Door te spiegelen in een punt ontstaat een puntsymmetrische figuur.", "Zo staat het in de theorie van §3.2.")]
    O = [("Bij spiegelen in een punt moet je de figuur eerst omkeren om hem in dezelfde stand te krijgen.", "Dat geldt bij spiegelen in een lijn; bij een punt is draaien over 180° genoeg."),
         ("Een puntsymmetrische figuur is draaisymmetrisch over 90°.", "Puntsymmetrisch betekent draaisymmetrisch over 180°."),
         ("Na spiegelen in een lijn zijn de zijden van de figuur twee keer zo lang.", "Spiegelen verandert de lengtes niet."),
         ("Na spiegelen is een figuur niet meer gelijkvormig met de oorspronkelijke figuur.", "Het spiegelbeeld is wel gelijkvormig (zelfs even groot)."),
         ("Het spiegelbeeld van een punt in lijn s ligt aan dezelfde kant van s.", "Het ligt aan de andere kant, even ver van s."),
         ("Bij spiegelen in een lijn verandert de grootte van de hoeken.", "Hoeken blijven even groot."),
         ("Bij spiegelen in punt M ligt het spiegelbeeld twee keer zo ver van M als het punt zelf.", "Het ligt even ver van M, aan de andere kant.")]
    v, u = keuze(rng, T if waar else O)
    return WO(v, waar, u)

def q32_wo_coord(rng, waar):
    p = rpunt(rng); hoe = keuze(rng, ["y-as", "x-as", "oorsprong"]); nm = keuze(rng, "ABKPQ")
    goed = spiegel(p, hoe)
    zeg = goed if waar else keuze(rng, [spiegel(p, o) for o in ("y-as", "x-as", "oorsprong") if o != hoe] + [(p[1], p[0])])
    tekst = {"y-as": "de y-as", "x-as": "de x-as", "oorsprong": "de oorsprong"}[hoe]
    return WO(f"Spiegel je punt {nm}{pt(p)} in {tekst}, dan krijg je het punt {pt(zeg)}.", waar,
              f"In {tekst}: {nm}{pt(p)} → {pt(goed)}" + ("." if waar else f", niet {pt(zeg)}."), figuur=rooster([p], [nm]))

def q32_omkeren(rng):
    if rng.random() < 0.5:
        nm = keuze(rng, ["Smilla", "Noor", "Daan", "Lotte"]); vorm = keuze(rng, ["vijfhoek ABCDE", "vierhoek KLMN", "driehoek PQR", "zeshoek ABCDEF"])
        moet = rng.random() < 0.5
        return MC(f"{nm} spiegelt {vorm}. Het spiegelbeeld {'moet' if moet else 'hoeft'} {nm} {'eerst om te keren' if moet else 'niet om te keren'} om het in dezelfde stand te krijgen. Waarin heeft {nm} gespiegeld?",
                  "in een lijn" if moet else "in een punt", ["in een punt" if moet else "in een lijn", "in de oorsprong" if moet else "in de x-as", "dat kun je niet weten"],
                  "Bij spiegelen in een lijn moet je de figuur omkeren; bij spiegelen in een punt (ook de oorsprong) is draaien over 180° genoeg.")
    hoe = keuze(rng, ["in lijn s", "in punt P", "in de y-as", "in de oorsprong"]); moet = hoe in ("in lijn s", "in de y-as")
    return MC(f"Driehoek KLM wordt gespiegeld {hoe}. Wat moet je doen om het spiegelbeeld in dezelfde stand te krijgen als driehoek KLM?",
              "omkeren" if moet else "alleen draaien", ["alleen draaien" if moet else "omkeren", "vergroten", "niets, de stand is al gelijk"],
              ("Spiegelen in een lijn: eerst omkeren." if moet else "Spiegelen in een punt is een draaiing over 180°: alleen draaien, niet omkeren."))

def q32_draaihoek(rng):
    k = keuze(rng, [3, 4, 5, 6, 8, 9, 10, 12])
    vorm = keuze(rng, [f"Een regelmatige {k}-hoek", f"Een logo met {k} gelijke bladen rond het midden", f"Een wieldop met {k} gelijke spaken"])
    return IN(f"{vorm} is draaisymmetrisch. Wat is de kleinste draaihoek in graden?", str(360 // k) if 360 % k == 0 else sleutel(F(360, k)),
              f"Een hele draai is 360°. Bij {k} gelijke delen: 360° : {k} = {gr(F(360, k))}.")

# =====================================================================
# §3.3 Driehoek tekenen
# =====================================================================
def zijden_mag(a, b, c):
    s = sorted([a, b, c]); return s[0] + s[1] > s[2]

def q33_kan_wo(rng, waar):
    while True:
        a, b = rng.randint(3, 12), rng.randint(3, 12)
        c = rng.randint(abs(a - b) + 1, a + b - 1) if waar else keuze(rng, [a + b, a + b + rng.randint(1, 4), abs(a - b) - rng.randint(0, 1)])
        if c > 0 and zijden_mag(a, b, c) == waar: break
    s = sorted([a, b, c])
    return WO(f"Je kunt een driehoek tekenen met zijden van {a} cm, {b} cm en {c} cm.", waar,
              f"De twee kortste zijden samen: {s[0]} + {s[1]} = {s[0] + s[1]} cm. Dat is {'langer' if waar else 'niet langer'} dan de langste zijde ({s[2]} cm), "
              f"dus de cirkelbogen {'snijden' if waar else 'snijden'} elkaar {'wel' if waar else 'niet'}.")

def q33_kan_mc(rng):
    triples = []
    while len(triples) < 3:
        a, b = rng.randint(3, 11), rng.randint(3, 11); c = rng.randint(abs(a - b) + 1, a + b - 1)
        if (a, b, c) not in triples: triples.append((a, b, c))
    a, b = rng.randint(3, 9), rng.randint(3, 9); slecht = (a, b, a + b + rng.randint(0, 3))
    f = lambda t: f"{t[0]} cm, {t[1]} cm en {t[2]} cm"
    s = sorted(slecht)
    return MC("Met welke drie lengten kun je géén driehoek tekenen?", f(slecht), [f(t) for t in triples],
              f"{s[0]} + {s[1]} = {s[0] + s[1]} is niet langer dan {s[2]}: de twee cirkelbogen snijden elkaar niet. Bij de andere drie zijn de twee kortste samen wel langer dan de langste.")

def q33_grens(rng):
    a, b = rng.randint(4, 15), rng.randint(3, 14)
    if a == b: b += 1
    nm = keuze(rng, ["Saar", "Mila", "Bram", "Youssef", "Fenna"])
    boven = rng.random() < 0.5
    return IN(f"{nm} wil een driehoek tekenen met één zijde van {a} cm en een andere zijde van {b} cm. "
              f"De derde zijde moet {'korter' if boven else 'langer'} zijn dan … cm. Vul in.", str(a + b if boven else abs(a - b)),
              f"De derde zijde moet korter zijn dan {a} + {b} = {a + b} cm en langer dan {max(a, b)} − {min(a, b)} = {abs(a - b)} cm, anders snijden de cirkelbogen elkaar niet.")

def q33_passer(rng):
    nm = drie(rng); a, b, c = 0, 0, 0
    while not zijden_mag(a, b, c) or len({a, b, c}) < 3:
        c, b, a = rng.randint(5, 10), rng.randint(3, 9), rng.randint(3, 9)   # c = 1e-2e, b = 1e-3e, a = 2e-3e
    X, Y, Z = nm
    if rng.random() < 0.5:
        return IN(f"Je tekent △{nm} met {X}{Y} = {c} cm, {X}{Z} = {b} cm en {Y}{Z} = {a} cm. Je hebt {X}{Y} al getekend en zet de passerpunt in {X}. "
                  f"Hoeveel cm neem je tussen de punten van de passer?", str(b),
                  f"Vanuit {X} wil je punt {Z} vinden, dus je neemt {X}{Z} = {b} cm tussen de passerpunten en tekent een cirkelboog.")
    return MC(f"Je tekent △{nm} met {X}{Y} = {c} cm, {X}{Z} = {b} cm en {Y}{Z} = {a} cm. {X}{Y} staat al op papier. "
              f"Je neemt {a} cm tussen de punten van de passer. In welk punt zet je de passerpunt?",
              f"in punt {Y}", [f"in punt {X}", f"in punt {Z}", f"midden op {X}{Y}"],
              f"{a} cm is de lengte van {Y}{Z}. Die cirkelboog teken je vanuit {Y}; op die boog ligt {Z}.")

STAPPEN = ["een zijde tekenen en letters bij de hoekpunten zetten",
           "met de passer een cirkelboog tekenen voor de tweede zijde",
           "met de passer een cirkelboog tekenen voor de derde zijde",
           "bij het snijpunt van de bogen de hoekpunten verbinden"]
def q33_stappen(rng):
    k = rng.randrange(4); rang = ["eerste", "tweede", "derde", "laatste"][k]
    return MC(keuze(rng, [f"Wat is de {rang} stap bij het tekenen van een driehoek waarvan de drie zijden gegeven zijn?",
                          f"Je tekent een driehoek met passer en geodriehoek; alle zijden zijn gegeven. Wat doe je als {rang} stap?"]),
              STAPPEN[k], [s for i, s in enumerate(STAPPEN) if i != k],
              "Stappen: 1 " + "; 2 ".join([STAPPEN[0]]) + "; 2 " + STAPPEN[1] + "; 3 " + STAPPEN[2] + "; 4 " + STAPPEN[3] + ".")

SOORT = ["scherphoekige driehoek", "stomphoekige driehoek", "rechthoekige driehoek", "geen driehoek mogelijk"]
def q33_soort(rng):
    keuzes = rng.randrange(4)
    if keuzes == 3: a = rng.randint(60, 120); b = rng.randint(180 - a, 200 - a)
    else:
        while True:
            a, b = rng.randint(20, 110), rng.randint(20, 110); c = 180 - a - b
            if c > 5 and (max(a, b, c) > 90) == (keuzes == 1) and (90 in (a, b, c)) == (keuzes == 2) and (keuzes != 0 or max(a, b, c) < 90): break
    nm = drie(rng); c = 180 - a - b
    goed = SOORT[keuzes]
    uit = (f"∠{nm[2]} = 180° − {gr(a)} − {gr(b)} = {gr(c)}. " if c > 0 else f"{gr(a)} + {gr(b)} is al {gr(a + b)}: meer dan of gelijk aan 180°, dus geen driehoek. ")
    if c > 0: uit += {0: "Alle hoeken zijn kleiner dan 90°: scherphoekig.", 1: "Er is een hoek groter dan 90°: stomphoekig.", 2: "Er is een hoek van 90°: rechthoekig."}[keuzes]
    return MC(f"Van △{nm} is ∠{nm[0]} = {gr(a)} en ∠{nm[1]} = {gr(b)}. Wat voor driehoek is △{nm}?", goed, [s for s in SOORT if s != goed], uit)

def q33_derde(rng):
    nm = drie(rng); a, b = rng.randint(20, 100), rng.randint(20, 100)
    while a + b >= 170: a, b = rng.randint(20, 100), rng.randint(20, 100)
    return IN(f"In △{nm} is ∠{nm[0]} = {gr(a)} en ∠{nm[1]} = {gr(b)}. Hoeveel graden is ∠{nm[2]}?", str(180 - a - b),
              f"De hoeken van een driehoek zijn samen 180°: 180° − {gr(a)} − {gr(b)} = {gr(180 - a - b)}.")

def q33_aantal(rng):
    soort = keuze(rng, [("stomphoekige", 2), ("scherphoekige", 3), ("rechthoekige", 2)])
    return IN(f"Hoeveel scherpe hoeken heeft een {soort[0]} driehoek?", str(soort[1]),
              {"stomphoekige": "Eén hoek is stomp; de andere twee zijn samen minder dan 90°, dus scherp: 2.",
               "scherphoekige": "Bij een scherphoekige driehoek zijn alle drie de hoeken scherp: 3.",
               "rechthoekige": "Eén hoek is 90°; de andere twee zijn samen 90°, dus allebei scherp: 2."}[soort[0]])

def q33_wo(rng, waar):
    T = [("Een stomphoekige driehoek heeft precies één stompe hoek.", "Twee stompe hoeken zijn samen al meer dan 180°."),
         ("Een scherphoekige driehoek heeft drie scherpe hoeken.", "Alle hoeken zijn kleiner dan 90°."),
         ("De hoeken van een gelijkzijdige driehoek zijn alle drie 60°.", "Drie gelijke hoeken: 180° : 3 = 60°."),
         ("Een gelijkzijdige driehoek is altijd scherphoekig.", "Alle hoeken zijn 60°, dus scherp."),
         ("Als de twee kortste zijden samen korter zijn dan de langste zijde, kun je geen driehoek tekenen.", "De cirkelbogen snijden elkaar dan niet."),
         ("Ook een stomphoekige driehoek heeft twee scherpe hoeken.", "De andere twee hoeken zijn samen minder dan 90°.")]
    O = [("Een driehoek kan twee stompe hoeken hebben.", "Twee stompe hoeken zijn samen al meer dan 180°."),
         ("Een stomphoekige driehoek heeft geen scherpe hoeken.", "Hij heeft twee scherpe hoeken."),
         ("Met zijden van 3 cm, 4 cm en 8 cm kun je een driehoek tekenen.", "3 + 4 = 7 is niet langer dan 8."),
         ("Een driehoek kan twee rechte hoeken hebben.", "Dan zou de derde hoek 0° zijn."),
         ("Een gelijkbenige driehoek is altijd scherphoekig.", "De tophoek kan stomp zijn, bijvoorbeeld 120°."),
         ("Bij het tekenen van een driehoek met drie gegeven zijden heb je geen passer nodig.", "Met de passer teken je de cirkelbogen voor het derde hoekpunt.")]
    v, u = keuze(rng, T if waar else O)
    return WO(v, waar, u)

def q33_gelijkbenig(rng):
    nm = drie(rng)
    if rng.random() < 0.5:
        top = keuze(rng, [v for v in range(20, 161, 2) if v != 60])
        return IN(f"△{nm} is gelijkbenig met {nm[2]}{nm[0]} = {nm[2]}{nm[1]}. De tophoek ∠{nm[2]} is {gr(top)}. Hoe groot is ∠{nm[0]}?",
                  str((180 - top) // 2), f"De basishoeken zijn gelijk: (180° − {gr(top)}) : 2 = {gr((180 - top) // 2)}.")
    bas = keuze(rng, [v for v in range(15, 89) if v != 60])
    return IN(f"In de gelijkbenige △{nm} is {nm[2]}{nm[0]} = {nm[2]}{nm[1]} en ∠{nm[0]} = {gr(bas)}. Bereken de tophoek ∠{nm[2]}.",
              str(180 - 2 * bas), f"∠{nm[1]} = ∠{nm[0]} = {gr(bas)}, dus ∠{nm[2]} = 180° − 2 · {gr(bas)} = {gr(180 - 2 * bas)}.")

def q33_zijdensoort(rng):
    k = rng.randrange(4)
    if k == 0: a = rng.randint(3, 9); t = (a, a, a)
    elif k == 1: a, b = rng.randint(3, 9), rng.randint(3, 9); t = (b, a, a) if b != a and b < 2 * a else (a + 1, a, a)
    elif k == 2:
        while True:
            t = tuple(rng.sample(range(3, 11), 3))
            if zijden_mag(*t): break
    else: a, b = rng.randint(2, 5), rng.randint(2, 5); t = (a, b, a + b + rng.randint(1, 3))
    opts = ["gelijkzijdige driehoek", "gelijkbenige driehoek", "driehoek met drie verschillende zijden", "je kunt geen driehoek tekenen"]
    uit = {0: "Drie gelijke zijden: gelijkzijdig.", 1: "Twee gelijke zijden: gelijkbenig.", 2: "Drie verschillende lengtes en de twee kortste samen zijn langer dan de langste.",
           3: f"{sorted(t)[0]} + {sorted(t)[1]} is niet langer dan {sorted(t)[2]}: geen driehoek."}[k]
    nm = drie(rng)
    return MC(f"Je tekent △{nm} met zijden van {t[0]} cm, {t[1]} cm en {t[2]} cm. Wat voor driehoek krijg je?", opts[k], [o for i, o in enumerate(opts) if i != k], uit)

def q33_schaal(rng):
    ctx = keuze(rng, [("kaart", "olieboorplatform", 10, "km"), ("plattegrond", "lantaarnpaal", 5, "m"), ("kaart", "windmolen", 2, "km"),
                      ("tekening", "boom", 4, "m"), ("kaart", "zendmast", 20, "km")])
    werk = rng.randint(3, 9) * ctx[2] + keuze(rng, [0, F(ctx[2], 2)])
    cm = F(werk, ctx[2])
    return IN(f"Op een {ctx[0]} is 1 cm in werkelijkheid {ctx[2]} {ctx[3]}. Een {ctx[1]} komt op {n(werk)} {ctx[3]} van punt A. "
              f"Hoeveel cm neem je tussen de punten van de passer om de cirkelboog om A te tekenen?", sleutel(cm),
              f"{n(werk)} : {ctx[2]} = {n(cm)}, dus {n(cm)} cm tussen de passerpunten.")

def q33_waarom(rng):
    return MC(keuze(rng, ["Waarom kan een driehoek geen twee stompe hoeken hebben?", "Leg uit: een driehoek met twee stompe hoeken bestaat niet. Waarom?"]),
              "twee stompe hoeken zijn samen al meer dan 180°",
              ["twee stompe hoeken zijn samen precies 90°", "een driehoek heeft altijd drie scherpe hoeken", "de zijden zijn dan altijd even lang"],
              "Een stompe hoek is groter dan 90°. Twee daarvan zijn samen meer dan 180°, terwijl alle hoeken van een driehoek samen 180° zijn.")

# =====================================================================
# §3.4 Gelijkvormige driehoeken
# =====================================================================
FACT = [F(3, 2), F(2), F(5, 2), F(3), F(1, 2), F(3, 4), F(4, 3), F(5, 4), F(4), F(2, 5), F(6, 5), F(7, 4)]
def mooi_driehoek(rng, kmin=2, kmax=12):
    while True:
        t = sorted(rng.sample(range(kmin, kmax + 1), 3))
        if t[0] + t[1] > t[2]: return t

def schaal_ok(t, k): return all((F(x) * k).denominator in (1, 2, 4, 5, 10) for x in t)

def q34_hoeken_wo(rng, waar):
    a, b = rng.randint(30, 85), rng.randint(30, 85)
    while a == b or a + b > 160: a, b = rng.randint(30, 85), rng.randint(30, 85)
    c = 180 - a - b
    n1, n2 = drie(rng), None; n2 = drie(rng, (n1,))
    andere = rng.sample([a, b, c], 2) if waar else [keuze(rng, [a, b, c]), None]
    if not waar:
        rest = [x for x in (a, b, c) if x != andere[0]]
        andere[1] = rest[0] + keuze(rng, [-6, -4, 4, 6])
    d3 = 180 - andere[0] - andere[1]
    return WO(f"Van △{n1} is ∠{n1[0]} = {gr(a)} en ∠{n1[1]} = {gr(b)}. Van △{n2} is ∠{n2[0]} = {gr(andere[0])} en ∠{n2[1]} = {gr(andere[1])}. "
              f"Bewering: de driehoeken zijn gelijkvormig.", waar,
              f"∠{n1[2]} = 180° − {gr(a)} − {gr(b)} = {gr(c)} en ∠{n2[2]} = 180° − {gr(andere[0])} − {gr(andere[1])} = {gr(d3)}. "
              f"Hoeken △{n1}: {a}°, {b}°, {c}°; hoeken △{n2}: {andere[0]}°, {andere[1]}°, {d3}°. " +
              ("Dezelfde drie hoeken, dus gelijkvormig." if waar else "Niet dezelfde hoeken, dus niet gelijkvormig."),
              figuur=None)

def q34_zijden_wo(rng, waar):
    t = mooi_driehoek(rng, 2, 9); k = keuze(rng, [x for x in FACT if schaal_ok(t, x)])
    u = [F(x) * k for x in t]
    if not waar: i = rng.randrange(3); u[i] += keuze(rng, [-1, 1]) * F(1, 2)
    n1 = drie(rng); n2 = drie(rng, (n1,))
    vol = rng.sample(range(3), 3)
    tekst2 = ", ".join(f"{n(u[i])}" for i in vol)
    fs = [u[i] / t[i] for i in range(3)]
    return WO(f"△{n1} heeft zijden van {t[0]}, {t[1]} en {t[2]} cm. △{n2} heeft zijden van {tekst2} cm. Bewering: △{n1} en △{n2} zijn gelijkvormig.", waar,
              "Zet de zijden op volgorde van klein naar groot boven elkaar: " + "; ".join(f"{n(u[i])} : {t[i]} = {n(fs[i])}" for i in range(3)) + ". " +
              ("Steeds dezelfde factor, dus gelijkvormig." if waar else "Niet steeds dezelfde factor, dus niet gelijkvormig."))

def q34_factor(rng):
    t = mooi_driehoek(rng, 2, 10); k = keuze(rng, [x for x in FACT if schaal_ok(t, x)])
    u = [F(x) * k for x in t]; n1 = drie(rng); n2 = drie(rng, (n1,))
    vol = rng.sample(range(3), 3)
    return IN(f"△{n1} met zijden {t[0]}, {t[1]} en {t[2]} is gelijkvormig met △{n2} met zijden {', '.join(n(u[i]) for i in vol)}. "
              f"Bereken de factor van de vergroting van △{n1} naar △{n2}.", sleutel(k),
              f"Kortste bij kortste: {n(u[0])} : {t[0]} = {n(k)}. Controle met de langste: {n(u[2])} : {t[2]} = {n(k)}.")

PERM = [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]
def q34_overeenkomstig(rng):
    n1 = drie(rng); n2 = drie(rng, (n1,)); pm = keuze(rng, PERM[1:])
    a, b = rng.randint(30, 80), rng.randint(30, 80)
    while a == b or a + b > 150 or 180 - a - b in (a, b): a, b = rng.randint(30, 80), rng.randint(30, 80)
    hk = [a, b, 180 - a - b]
    zin = ", ".join(f"∠{n2[pm[i]]} = {gr(hk[i])}" for i in rng.sample(range(3), 3))
    i, j = rng.sample(range(3), 2)
    goed = n2[pm[i]] + n2[pm[j]]
    return IN(f"Van △{n1} is ∠{n1[0]} = {gr(hk[0])}, ∠{n1[1]} = {gr(hk[1])} en ∠{n1[2]} = {gr(hk[2])}. Van △{n2} is {zin}. "
              f"Welke zijde van △{n2} is de overeenkomstige zijde van {n1[i]}{n1[j]}? (twee letters)", f"{goed}|{goed[::-1]}",
              f"Overeenkomstige hoeken: " + ", ".join(f"∠{n1[k]} = ∠{n2[pm[k]]}" for k in range(3)) +
              f". {n1[i]} hoort bij {n2[pm[i]]} en {n1[j]} bij {n2[pm[j]]}, dus {n1[i]}{n1[j]} ↔ {goed}.")

def q34_welke(rng):
    t = mooi_driehoek(rng, 3, 9); k = keuze(rng, [x for x in FACT if schaal_ok(t, x) and x != 1])
    goed = [F(x) * k for x in t]; fout = []
    while len(fout) < 3:
        f = goed[:]; i = rng.randrange(3); f[i] += keuze(rng, [-1, 1, F(1, 2), F(-1, 2), 2])
        if zijden_mag(*f) and min(f) > 0 and f not in fout and f != goed: fout.append(f)
    nm = drie(rng)
    s = lambda l: " – ".join(n(x) for x in sorted(l))
    return MC(f"△{nm} heeft zijden van {t[0]}, {t[1]} en {t[2]} cm. Welke driehoek is gelijkvormig met △{nm}? (zijden in cm)", s(goed), [s(f) for f in fout],
              f"Alleen bij {s(goed)} zijn alle zijden met dezelfde factor vermenigvuldigd: factor {n(k)}.")

def q34_welke_hoek(rng):
    a, b = rng.randint(30, 80), rng.randint(25, 80)
    while a == b or a + b > 150 or 180 - a - b in (a, b): a, b = rng.randint(30, 80), rng.randint(25, 80)
    c = 180 - a - b; nm = drie(rng)
    s = lambda x, y: f"hoeken van {x}° en {y}°"
    goed = s(*sorted(rng.sample([a, b, c], 2)))
    fout = set()
    while len(fout) < 3:
        x, y = sorted(rng.sample([a, b, c], 2)); y += keuze(rng, [-5, -3, 3, 5]); fout.add(s(*sorted((x, y))))
    fout.discard(goed)
    while len(fout) < 3: fout.add(s(a, b + len(fout) + 7))
    return MC(f"Van △{nm} is ∠{nm[0]} = {gr(a)} en ∠{nm[1]} = {gr(b)}. Welke driehoek is zeker gelijkvormig met △{nm}? Een driehoek met …",
              goed, sorted(fout), f"∠{nm[2]} = 180° − {gr(a)} − {gr(b)} = {gr(c)}. De hoeken van △{nm} zijn {a}°, {b}° en {c}°. "
              f"Twee gelijke hoeken is genoeg: de derde is dan vanzelf ook gelijk.")

def q34_mogelijk(rng):
    t = mooi_driehoek(rng, 2, 6); nm, km = drie(rng), None; km = drie(rng, (nm,))
    L = keuze(rng, [x for x in range(4, 16) if all(F(x, y).denominator in (1, 2, 4, 5) for y in t)] or [t[0] * t[1] * t[2]])
    i = rng.randrange(3); kort = rng.random() < 0.5
    k = F(L, t[0]) if kort else F(L, t[2])
    doel = t[2] * k if kort else t[0] * k
    return IN(f"△{nm} heeft zijden van {t[0]}, {t[1]} en {t[2]} cm. △{km} is gelijkvormig met △{nm}; de {'kortste' if kort else 'langste'} zijde van △{km} is {L} cm. "
              f"Hoe lang is de {'langste' if kort else 'kortste'} zijde van △{km}?", sleutel(doel),
              f"{'Kortste' if kort else 'Langste'} bij {'kortste' if kort else 'langste'}: factor = {L} : {t[0] if kort else t[2]} = {n(k)}. "
              f"{'Langste' if kort else 'Kortste'}: {t[2] if kort else t[0]} × {n(k)} = {n(doel)} cm.")

def q34_wo_begrip(rng, waar):
    T = [("Twee driehoeken zijn gelijkvormig als de overeenkomstige hoeken gelijk zijn.", "Eén van de twee voorwaarden uit §3.4."),
         ("Twee driehoeken zijn gelijkvormig als de overeenkomstige zijden met dezelfde factor vermenigvuldigd zijn.", "De andere voorwaarde uit §3.4."),
         ("Twee gelijkzijdige driehoeken zijn altijd gelijkvormig.", "Alle hoeken zijn 60°, dus de hoeken zijn gelijk."),
         ("Als twee hoeken van de ene driehoek gelijk zijn aan twee hoeken van de andere, dan zijn de driehoeken gelijkvormig.", "De derde hoek is dan ook gelijk (samen 180°)."),
         ("In de verhoudingstabel zet je de overeenkomstige zijden boven elkaar.", "Anders klopt de factor niet."),
         ("Gelijkvormige driehoeken hebben dezelfde vorm, maar kunnen verschillend groot zijn.", "Ze zijn een vergroting of verkleining van elkaar.")]
    O = [("Twee gelijkbenige driehoeken zijn altijd gelijkvormig.", "De tophoeken kunnen verschillen, bijvoorbeeld 40° en 100°."),
         ("Twee rechthoekige driehoeken zijn altijd gelijkvormig.", "De andere hoeken kunnen verschillen, bijvoorbeeld 30°/60° en 45°/45°."),
         ("Bij gelijkvormige driehoeken zijn de overeenkomstige zijden altijd even lang.", "Ze zijn met dezelfde factor vermenigvuldigd; even lang alleen bij factor 1."),
         ("Twee driehoeken zijn gelijkvormig als één zijde even lang is.", "Je moet hoeken of de factor van álle zijden controleren."),
         ("Bij gelijkvormige driehoeken tel je bij elke zijde hetzelfde getal op.", "Je vermenigvuldigt met dezelfde factor, je telt niets op."),
         ("Als je de zijden van een driehoek met 2 vermenigvuldigt, worden de hoeken ook twee keer zo groot.", "De hoeken blijven gelijk.")]
    v, u = keuze(rng, T if waar else O)
    return WO(v, waar, u)

def q34_gelijkbenig(rng, waar):
    top = keuze(rng, [v for v in range(20, 141, 2) if v != 60]); bas = (180 - top) // 2
    b2 = bas if waar else bas + keuze(rng, [-4, -2, 2, 4])
    n1, n2 = drie(rng), None; n2 = drie(rng, (n1,))
    return WO(f"△{n1} is gelijkbenig met tophoek {gr(top)}. △{n2} is ook gelijkbenig, met een basishoek van {gr(b2)}. Bewering: de driehoeken zijn gelijkvormig.", waar,
              f"De basishoeken van △{n1} zijn (180° − {gr(top)}) : 2 = {gr(bas)}. " +
              ("Dat is gelijk aan de basishoek van △" + n2 + ", dus alle hoeken zijn gelijk: gelijkvormig." if waar else f"De basishoek van △{n2} is {gr(b2)}: niet gelijk, dus niet gelijkvormig."))

def q34_fig_factor(rng):
    t = mooi_driehoek(rng, 3, 8); k = keuze(rng, [x for x in FACT if schaal_ok(t, x) and x != 1])
    u = [F(x) * k for x in t]; n1 = drie(rng); n2 = drie(rng, (n1,))
    # zijden: a = BC = t[1], b = AC = t[0], c = AB = t[2]
    P1 = driehoek_uit_zijden(t[1], t[0], t[2])
    s1 = fig_driehoek(n1, P1, {(0, 1): n(t[2]), (1, 2): n(t[1]), (0, 2): n(t[0])})
    vraag = rng.randrange(2)
    zijnamen = {0: n2[0] + n2[2], 1: n2[1] + n2[2], 2: n2[0] + n2[1]}
    if vraag == 0:
        return IN(f"△{n1} (zie figuur: {n1[0]}{n1[1]} = {t[2]}, {n1[1]}{n1[2]} = {t[1]}, {n1[0]}{n1[2]} = {t[0]}) is vergroot met factor {n(k)} tot △{n2} "
                  f"({n1[0]} → {n2[0]}, {n1[1]} → {n2[1]}, {n1[2]} → {n2[2]}). Hoe lang is {zijnamen[1]}?", sleutel(u[1]),
                  f"{zijnamen[1]} hoort bij {n1[1]}{n1[2]} = {t[1]}. {t[1]} × {n(k)} = {n(u[1])}.", figuur=s1)
    return IN(f"△{n1} (zie figuur) is gelijkvormig met △{n2} ({n1[0]} → {n2[0]}, {n1[1]} → {n2[1]}, {n1[2]} → {n2[2]}). In △{n2} is {zijnamen[2]} = {n(u[2])}. "
              f"Bereken de factor van △{n1} naar △{n2}.", sleutel(k),
              f"{zijnamen[2]} hoort bij {n1[0]}{n1[1]} = {t[2]}: factor = {n(u[2])} : {t[2]} = {n(k)}.", figuur=s1)

def q34_voorwaarde_mc(rng):
    return MC(keuze(rng, ["Wat is genoeg om aan te tonen dat twee driehoeken gelijkvormig zijn?",
                          "Hoe toon je aan dat twee driehoeken gelijkvormig zijn? Het is voldoende als …"]),
              "de overeenkomstige hoeken gelijk zijn",
              ["één paar zijden even lang is", "beide driehoeken gelijkbenig zijn", "de omtrekken even groot zijn"],
              "Voldoende is één van twee voorwaarden: de overeenkomstige hoeken zijn gelijk, óf de overeenkomstige zijden zijn met dezelfde factor vermenigvuldigd.")

# =====================================================================
# §3.5 Rekenen met gelijkvormigheid
# =====================================================================
def mooi(x): return F(x).denominator in (1, 2, 4, 5, 10, 20)

def q35_zijde(rng):
    t = mooi_driehoek(rng, 3, 12); k = keuze(rng, [x for x in FACT if schaal_ok(t, x) and x != 1])
    u = [F(x) * k for x in t]; n1 = drie(rng); n2 = drie(rng, (n1,))
    i, j = rng.sample(range(3), 2)
    zn = lambda nm, idx: [nm[1] + nm[2], nm[0] + nm[2], nm[0] + nm[1]][idx]     # idx 0 = BC, 1 = AC, 2 = AB
    tab = svg_tabel([[f"zijden △{n1}", zn(n1, i), zn(n1, j)], [f"zijden △{n2}", zn(n2, i), zn(n2, j)],
                     ["lengte △" + n1, str(t[i]), str(t[j])], ["lengte △" + n2, n(u[i]), "…"]])
    return IN(f"△{n1} is gelijkvormig met △{n2} ({n1[0]} ↔ {n2[0]}, {n1[1]} ↔ {n2[1]}, {n1[2]} ↔ {n2[2]}). {zn(n1, i)} = {t[i]}, {zn(n1, j)} = {t[j]} "
              f"en {zn(n2, i)} = {n(u[i])}. Bereken {zn(n2, j)}.", sleutel(u[j]),
              f"Factor = {n(u[i])} : {t[i]} = {n(k)}. {zn(n2, j)} = {t[j]} × {n(k)} = {n(u[j])}.", figuur=tab)

def snavel_data(rng):
    while True:
        AB = rng.randint(6, 16); k = keuze(rng, [F(1, 2), F(1, 3), F(2, 3), F(1, 4), F(3, 4), F(2, 5), F(3, 5)])
        AD = AB * k; BC = rng.randint(4, 14); DE = BC * k
        if mooi(AD) and mooi(DE) and AD != BC: return AB, AD, BC, DE, k

def q35_snavel(rng):
    AB, AD, BC, DE, k = snavel_data(rng)
    nm = keuze(rng, [("A", "B", "C", "D", "E"), ("K", "L", "M", "N", "O"), ("P", "Q", "R", "S", "T")])
    A_, B_, C_, D_, E_ = nm
    Ap, Bp, Cp = (0, 0), (float(AB), 0), (float(AB) * rng.uniform(0.55, 0.85), float(AB) * rng.uniform(0.45, 0.7))
    Dp = (Ap[0] + (Bp[0] - Ap[0]) * float(k), 0); Ep = (Ap[0] + (Cp[0] - Ap[0]) * float(k), Cp[1] * float(k))
    vraag = rng.randrange(3)
    d = Doek([Ap, Bp, Cp], W=290, H=200); z = zwaartepunt([Ap, Bp, Cp]); d.veelhoek([Ap, Bp, Cp]); d.lijn(Dp, Ep)
    d.pijl(Dp, Ep, f=0.75); d.pijl(Bp, Cp, f=0.3)
    d.zijde(Ap, Dp, n(AD), (Dp[0], 5))
    if vraag != 2: d.zijde(Dp, Bp, n(AB - AD), (Dp[0], 5))
    for q, t in ((Ap, A_), (Bp, B_), (Cp, C_)): d.label_bij(q, t, z, vet=True)
    d.label_bij(Dp, D_, Ep, vet=True); d.label_bij(Ep, E_, (Ep[0] + 5, Ep[1] - 5), vet=True)
    if vraag == 0:
        d.zijde(Bp, Cp, n(BC), Ap); d.zijde(Dp, Ep, "?", Bp, kleur=ROOD)
        return IN(f"In △{A_}{B_}{C_} is {D_}{E_} ∥ {B_}{C_} ({D_} op {A_}{B_}, {E_} op {A_}{C_}). {A_}{D_} = {n(AD)}, {D_}{B_} = {n(AB - AD)} en {B_}{C_} = {n(BC)}. Bereken {D_}{E_}.",
                  sleutel(DE), f"△{A_}{D_}{E_} is gelijkvormig met △{A_}{B_}{C_} (F-hoeken, ∠{A_} gemeenschappelijk). {A_}{B_} = {n(AD)} + {n(AB - AD)} = {AB}. "
                  f"Factor van △{A_}{B_}{C_} naar △{A_}{D_}{E_}: {n(AD)} : {AB} = {n(k)}. {D_}{E_} = {BC} × {n(k)} = {n(DE)}.", figuur=d.svg())
    if vraag == 1:
        d.zijde(Dp, Ep, n(DE), Bp); d.zijde(Bp, Cp, "?", Ap, kleur=ROOD)
        return IN(f"In △{A_}{B_}{C_} loopt {D_}{E_} evenwijdig aan {B_}{C_}. {A_}{D_} = {n(AD)}, {D_}{B_} = {n(AB - AD)} en {D_}{E_} = {n(DE)}. Bereken {B_}{C_}.",
                  sleutel(BC), f"△{A_}{D_}{E_} ∼ △{A_}{B_}{C_}. {A_}{B_} = {AB}. Factor van klein naar groot: {AB} : {n(AD)} = {n(1 / k)}. {B_}{C_} = {n(DE)} × {n(1 / k)} = {n(BC)}.", figuur=d.svg())
    d.zijde(Dp, Ep, n(DE), Bp); d.zijde(Bp, Cp, n(BC), Ap)
    return IN(f"In △{A_}{B_}{C_} is {D_}{E_} ∥ {B_}{C_}, {A_}{D_} = {n(AD)}, {D_}{E_} = {n(DE)} en {B_}{C_} = {n(BC)}. Bereken {D_}{B_}.",
              sleutel(AB - AD), f"Factor van △{A_}{D_}{E_} naar △{A_}{B_}{C_}: {n(BC)} : {n(DE)} = {n(1 / k)}. {A_}{B_} = {n(AD)} × {n(1 / k)} = {AB}. "
              f"{D_}{B_} = {AB} − {n(AD)} = {n(AB - AD)}.", figuur=d.svg())

def q35_zandloper(rng):
    while True:
        AC = rng.randint(4, 12); k = keuze(rng, [F(1, 2), F(3, 2), F(2), F(3, 4), F(5, 4), F(2, 3), F(5, 2)])
        CD = AC * k; AB = rng.randint(3, 10); DE = AB * k
        if mooi(CD) and mooi(DE): break
    nm = keuze(rng, [("A", "B", "C", "D", "E"), ("P", "Q", "M", "R", "S"), ("K", "L", "S", "N", "O")])
    A_, B_, C_, D_, E_ = nm
    Cp = (0, 0); Ap = (-float(AC), 0.0); Bp = (-float(AC) * 0.6, float(AB) * 0.9)
    Dp = (float(CD), 0.0); Ep = (-Bp[0] * float(k), -Bp[1] * float(k))
    d = Doek([Ap, Bp, Cp, Dp, Ep], W=300, H=210); d.veelhoek([Ap, Bp, Cp]); d.veelhoek([Cp, Dp, Ep])
    d.pijl(Ap, Bp); d.pijl(Dp, Ep)
    d.zijde(Ap, Cp, n(AC), Bp); d.zijde(Cp, Dp, n(CD), Ep); d.zijde(Ap, Bp, n(AB), Cp)
    d.zijde(Dp, Ep, "?", Cp, kleur=ROOD)
    zz = zwaartepunt([Ap, Bp, Dp, Ep])
    for q, t in ((Ap, A_), (Bp, B_), (Dp, D_), (Ep, E_)): d.label_bij(q, t, zz, vet=True)
    d.label_bij(Cp, C_, (0, -1 if Bp[1] > 0 else 1), afst=14, vet=True)
    return IN(f"De lijnstukken {A_}{D_} en {B_}{E_} snijden elkaar in {C_}, met {A_}{B_} ∥ {D_}{E_}. {A_}{C_} = {AC}, {C_}{D_} = {n(CD)} en {A_}{B_} = {AB}. Bereken {D_}{E_}.",
              sleutel(DE), f"∠{A_} = ∠{D_} en ∠{B_} = ∠{E_} (Z-hoeken), ∠{C_}₁ = ∠{C_}₂ (overstaande hoeken), dus △{A_}{B_}{C_} ∼ △{D_}{E_}{C_}. "
              f"Factor = {C_}{D_} : {A_}{C_} = {n(CD)} : {AC} = {n(k)}. {D_}{E_} = {AB} × {n(k)} = {n(DE)}.", figuur=d.svg())

def q35_spiegel(rng):
    while True:
        oog = F(rng.randint(14, 19), 10); a = F(rng.randint(10, 30), 10); b = F(rng.randint(30, 150), 10)
        H = oog * b / a
        if mooi(H) and H > 3 and H.denominator in (1, 2, 4, 5, 10): break
    wie = keuze(rng, ["Wim", "Sanne", "Ahmed", "Lieke", "Joost"]); wat, de = keuze(rng, [("een boom", "de boom"), ("een flatgebouw", "het flatgebouw"), ("een lantaarnpaal", "de lantaarnpaal"), ("een kerktoren", "de kerktoren"), ("een vlaggenmast", "de vlaggenmast")])
    return IN(f"{wie} legt een spiegel op de grond en ziet daarin de top van {wat}. De ooghoogte van {wie} is {n(oog)} m, de afstand van {wie} tot de spiegel is {n(a)} m "
              f"en van de spiegel tot {de} {n(b)} m. Bereken hoe hoog {de} is in meter.", sleutel(H),
              f"Hoek van inval = hoek van terugkaatsing en beide staan loodrecht op de grond, dus de twee driehoeken zijn gelijkvormig. "
              f"Factor = {n(b)} : {n(a)} = {n(b / a)}. Hoogte = {n(oog)} × {n(b / a)} = {n(H)} m.")

def q35_schaduw(rng):
    while True:
        lang = F(rng.randint(15, 19), 10); s = F(rng.randint(10, 30), 10); d = F(rng.randint(40, 160), 10)
        H = lang * (d + s) / s
        if H.denominator in (1, 2, 4, 5, 10): break
    wie = keuze(rng, ["Kim", "Thijs", "Fatima", "Ruben"]); wat, de = keuze(rng, [("een boom", "de boom"), ("een paal", "de paal"), ("een toren", "de toren"), ("een zendmast", "de zendmast")])
    return IN(f"{wie} ({n(lang)} m lang) staat zo dat de schaduw van het hoofd samenvalt met de schaduw van de top van {wat}. "
              f"{wie} staat {n(d)} m van {de}; de eigen schaduw is {n(s)} m lang. Bereken hoe hoog {de} is in meter.", sleutel(H),
              f"De grote driehoek (schaduw {n(d)} + {n(s)} = {n(d + s)} m) is gelijkvormig met de kleine (schaduw {n(s)} m). "
              f"Factor = {n(d + s)} : {n(s)} = {n((d + s) / s)}. Hoogte = {n(lang)} × {n((d + s) / s)} = {n(H)} m.")

def q35_opp(rng):
    soort = rng.randrange(3)
    k = keuze(rng, [2, 3, 4, 5, F(3, 2), F(1, 2), 10])
    if soort == 0:
        return IN(f"Je vermenigvuldigt de zijden van een figuur met factor {n(k)}. Hoeveel keer zo groot wordt de oppervlakte?", sleutel(F(k) ** 2),
                  f"Alle zijden {n(k)} keer zo groot → oppervlakte {n(k)}² = {n(F(k) ** 2)} keer zo groot.")
    A = keuze(rng, [3, 4, 5, 6, 8, F(15, 2), 12, F(152, 10), 20])
    n1, n2 = drie(rng), None; n2 = drie(rng, (n1,))
    if soort == 1:
        return IN(f"De zijden van △{n2} zijn {n(k)} keer zo groot als die van △{n1}. De oppervlakte van △{n1} is {n(A)} cm². Bereken de oppervlakte van △{n2} in cm².",
                  sleutel(F(A) * F(k) ** 2), f"Oppervlakte × k² = {n(A)} × {n(k)}² = {n(A)} × {n(F(k) ** 2)} = {n(F(A) * F(k) ** 2)} cm².")
    k = keuze(rng, [2, 3, 4, 5, 6]); A2 = F(A) * k * k
    return IN(f"△{n1} en △{n2} zijn gelijkvormig. De oppervlakte van △{n1} is {n(A)} cm² en die van △{n2} is {n(A2)} cm². Hoe groot is de factor van de vergroting?",
              str(k), f"De oppervlakte is {n(A2)} : {n(A)} = {k * k} keer zo groot = k². Dus k = √{k * k} = {k}.")

def q35_opp_wo(rng, waar):
    k = keuze(rng, [2, 3, 4, 5])
    zeg = k * k if waar else keuze(rng, [k, 2 * k])
    fig = keuze(rng, ["een driehoek", "een rechthoek", "een tekening", "een vierhoek"])
    return WO(f"Als je {fig} vergroot met factor {k}, wordt de oppervlakte {zeg} keer zo groot.", waar,
              f"De oppervlakte wordt k² = {k}² = {k * k} keer zo groot" + ("." if waar else f", niet {zeg} keer."))

def q35_opp_zijde(rng):
    """U6: oppervlakte bekend → factor → zijde."""
    k = keuze(rng, [2, 3, 4, 5]); A = keuze(rng, [6, 8, 10, 12, 15]); zij = F(rng.randint(30, 80), 10)
    n1, n2 = drie(rng), None; n2 = drie(rng, (n1,))
    return IN(f"△{n1} heeft oppervlakte {A} en zijde {n1[0]}{n1[1]} = {n(zij)}. De gelijkvormige △{n2} ({n1[0]} ↔ {n2[0]}, {n1[1]} ↔ {n2[1]}) heeft oppervlakte {A * k * k}. "
              f"Bereken {n2[0]}{n2[1]}.", sleutel(zij * k),
              f"{A * k * k} : {A} = {k * k} = k², dus k = {k}. {n2[0]}{n2[1]} = {n(zij)} × {k} = {n(zij * k)}.")

TRIPLES = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (9, 12, 15), (8, 15, 17), (12, 16, 20)]
def q35_pyth(rng):
    a, b, c = keuze(rng, TRIPLES); k = keuze(rng, [F(1, 2), F(1, 3), F(2, 3), F(1, 4), F(3, 4)])
    if not (mooi(c * k) and mooi(a * k)): return q35_pyth(rng)
    nm = keuze(rng, [("A", "B", "C", "D", "E"), ("K", "L", "M", "N", "O")]); A_, B_, C_, D_, E_ = nm
    # rechte hoek in C; AC = b, BC = a, AB = c; D op AC, E op AB met DE ∥ CB
    Cp, Ap, Bp = (0, 0), (float(b), 0), (0, float(a))
    Dp = (float(b) * (1 - float(k)), 0); Ep = (Ap[0] + (Bp[0] - Ap[0]) * float(k), Bp[1] * float(k))
    d = Doek([Ap, Bp, Cp], W=280, H=200); z = zwaartepunt([Ap, Bp, Cp]); d.veelhoek([Ap, Bp, Cp]); d.lijn(Dp, Ep)
    d.recht(Cp, Ap, Bp); d.pijl(Cp, Bp); d.pijl(Dp, Ep)
    d.zijde(Cp, Ap, n(b), Bp, f=float(1 - k) / 2); d.zijde(Cp, Bp, n(a), Ap); d.zijde(Ap, Dp, n(b * k), (Dp[0], 3))
    for q, t in ((Ap, A_), (Bp, B_), (Cp, C_)): d.label_bij(q, t, z, vet=True)
    d.label_bij(Dp, D_, (Dp[0], 3), vet=True); d.label_bij(Ep, E_, z, vet=True)
    return IN(f"△{A_}{B_}{C_} is rechthoekig in {C_}, met {A_}{C_} = {b} en {B_}{C_} = {a}. {D_} ligt op {A_}{C_} met {A_}{D_} = {n(b * k)}, {E_} ligt op {A_}{B_} en {D_}{E_} ∥ {C_}{B_}. "
              f"Bereken {A_}{E_}.", sleutel(c * k),
              f"Pythagoras: {A_}{B_}² = {b}² + {a}² = {c * c}, dus {A_}{B_} = {c}. △{A_}{D_}{E_} ∼ △{A_}{C_}{B_} (F-hoeken). "
              f"Factor = {n(b * k)} : {b} = {n(k)}. {A_}{E_} = {c} × {n(k)} = {n(c * k)}.", figuur=d.svg())

def q35_mc_fout(rng):
    """typische fouten: optellen i.p.v. vermenigvuldigen, omgekeerde factor."""
    while True:
        a = rng.randint(3, 10); k = keuze(rng, [F(3, 2), F(2), F(5, 2), F(4, 3), F(5, 4)]); A2 = a * k; b = rng.randint(3, 12); B2 = b * k
        if mooi(A2) and mooi(B2) and b != a and mooi(b / k): break
    n1, n2 = drie(rng), None; n2 = drie(rng, (n1,))
    goed = n(B2); fout = [n(b + (A2 - a)), n(b / k), n(B2 + 1)]
    if len({goed, *fout}) < 4: return q35_mc_fout(rng)
    return MC(f"△{n1} ∼ △{n2}. De zijde van {a} cm in △{n1} hoort bij de zijde van {n(A2)} cm in △{n2}. Hoe lang is in △{n2} de zijde die hoort bij de zijde van {b} cm?",
              goed + " cm", [f + " cm" for f in fout],
              f"Factor = {n(A2)} : {a} = {n(k)} (vermenigvuldigen, niet optellen!). {b} × {n(k)} = {goed} cm.")

# =====================================================================
# Begrippen
# =====================================================================
BEGRIP_MC = [
    ("Hoe heten twee hoeken die op dezelfde plaats liggen bij twee evenwijdige lijnen die door een andere lijn gesneden worden?", "F-hoeken", ["Z-hoeken", "overstaande hoeken", "gestrekte hoeken"], "F-hoeken liggen op dezelfde plaats bij elk snijpunt; ze zijn even groot."),
    ("Hoe heten twee hoeken tussen twee evenwijdige lijnen, aan weerszijden van de snijlijn?", "Z-hoeken", ["F-hoeken", "overstaande hoeken", "rechte hoeken"], "Z-hoeken liggen tussen de evenwijdige lijnen, aan verschillende kanten van de snijlijn; ze zijn even groot."),
    ("Wat is een trapezium?", "een vierhoek met twee evenwijdige zijden", ["een vierhoek met vier gelijke zijden", "een vierhoek met vier rechte hoeken", "een driehoek met twee gelijke zijden"], "Een trapezium is een vierhoek waarvan twee zijden evenwijdig lopen."),
    ("Hoeveel graden is een gestrekte hoek?", "180°", ["90°", "360°", "45°"], "Een gestrekte hoek is een halve draai: 180°."),
    ("Hoe noem je hoeken die tegenover elkaar liggen bij twee snijdende lijnen?", "overstaande hoeken", ["F-hoeken", "Z-hoeken", "gestrekte hoeken"], "Overstaande hoeken zijn even groot."),
    ("Wat ontstaat er als je een figuur spiegelt in een lijn?", "een lijnsymmetrische figuur", ["een puntsymmetrische figuur", "een vergrote figuur", "een trapezium"], "De spiegellijn wordt de symmetrieas van de figuur."),
    ("Wat ontstaat er als je een figuur spiegelt in een punt?", "een puntsymmetrische figuur", ["een lijnsymmetrische figuur", "een verkleinde figuur", "een gestrekte hoek"], "Puntsymmetrische figuren zijn draaisymmetrisch over 180°."),
    ("Over hoeveel graden is een puntsymmetrische figuur draaisymmetrisch?", "180°", ["90°", "360°", "60°"], "Puntsymmetrisch = draaisymmetrisch over 180°."),
    ("Wat moet je doen met een in een lijn gespiegelde figuur om hem in dezelfde stand te krijgen?", "hem eerst omkeren", ["hem alleen draaien", "hem vergroten", "niets, hij staat al goed"], "Bij spiegelen in een lijn moet je de figuur omkeren."),
    ("Wat is een scherphoekige driehoek?", "een driehoek waarvan alle hoeken scherp zijn", ["een driehoek met één stompe hoek", "een driehoek met één rechte hoek", "een driehoek met drie gelijke zijden"], "Alle drie de hoeken zijn kleiner dan 90°."),
    ("Wat is een stomphoekige driehoek?", "een driehoek met een stompe hoek", ["een driehoek met drie scherpe hoeken", "een driehoek met een rechte hoek", "een driehoek met twee gelijke zijden"], "Eén hoek is groter dan 90°."),
    ("Welk tekengereedschap gebruik je om een driehoek te tekenen waarvan alle zijden gegeven zijn?", "passer en geodriehoek", ["alleen een gradenboog", "alleen een liniaal", "rekenmachine en gum"], "Met de passer teken je cirkelbogen; met de geodriehoek de eerste zijde en de verbindingslijnen."),
    ("Wanneer zijn twee figuren gelijkvormig?", "als de ene een vergroting of verkleining van de andere is", ["als ze dezelfde oppervlakte hebben", "als ze dezelfde omtrek hebben", "als ze allebei vier hoeken hebben"], "Gelijkvormig: zelfde vorm, alle lengtes met dezelfde factor vermenigvuldigd."),
    ("Wat zijn overeenkomstige hoeken bij gelijkvormige driehoeken?", "hoeken die bij elkaar horen en even groot zijn", ["hoeken die samen 180° zijn", "hoeken die tegenover de langste zijde liggen", "hoeken die altijd 90° zijn"], "Bij gelijkvormige driehoeken horen de hoeken paarsgewijs bij elkaar en zijn ze gelijk."),
    ("Hoe noem je het getal waarmee je alle zijden vermenigvuldigt bij een vergroting?", "de factor", ["de oppervlakte", "de draaihoek", "de symmetrieas"], "De factor van de vergroting; bij een verkleining is de factor kleiner dan 1."),
    ("Wat gebeurt er met de oppervlakte als je alle zijden met factor k vermenigvuldigt?", "die wordt k² keer zo groot", ["die wordt k keer zo groot", "die wordt 2k keer zo groot", "die blijft gelijk"], "Zijden k keer zo groot → oppervlakte k² keer zo groot."),
    ("Waarin zet je de overeenkomstige zijden van gelijkvormige driehoeken boven elkaar?", "in een verhoudingstabel", ["in een frequentietabel", "in een assenstelsel", "in een cirkeldiagram"], "In de verhoudingstabel staan overeenkomstige zijden boven elkaar; zo vind je de factor."),
    ("Welke driehoeken zijn altijd gelijkvormig met elkaar?", "twee gelijkzijdige driehoeken", ["twee gelijkbenige driehoeken", "twee rechthoekige driehoeken", "twee stomphoekige driehoeken"], "Gelijkzijdige driehoeken hebben altijd hoeken van 60°."),
]
BEGRIP_IN = [
    ("Een vierhoek waarvan twee zijden evenwijdig lopen, heet een … Vul het woord in.", "trapezium|een trapezium", "Definitie uit §3.1."),
    ("Bij evenwijdige lijnen zijn F-hoeken en Z-hoeken altijd even … Vul het woord in.", "groot|gelijk", "F-hoeken en Z-hoeken zijn even groot."),
    ("Bij gelijkvormige driehoeken zijn de overeenkomstige zijden met dezelfde … vermenigvuldigd. Vul het woord in.", "factor|de factor", "Dezelfde factor voor alle zijden."),
    ("Een driehoek met een hoek groter dan 90° heet een …hoekige driehoek. Vul het ontbrekende deel in.", "stomp|stomphoekige|stomphoekig", "Een hoek groter dan 90° is stomp."),
    ("Een driehoek waarvan alle hoeken kleiner zijn dan 90°, heet een …hoekige driehoek. Vul het ontbrekende deel in.", "scherp|scherphoekige|scherphoekig", "Alle hoeken scherp: scherphoekig."),
    ("De lijn waarin je spiegelt, is de … van de nieuwe figuur. Vul het woord in.", "symmetrieas|de symmetrieas|spiegelas", "Spiegelen in een lijn geeft een lijnsymmetrische figuur met die lijn als symmetrieas."),
    ("Twee hoeken die samen een rechte lijn vormen, vormen samen een … hoek. Vul het woord in.", "gestrekte|gestrekt|gestrekte hoek", "Een gestrekte hoek is 180°."),
    ("Een figuur die je over 180° kunt draaien en die er dan hetzelfde uitziet, is …symmetrisch. Vul het ontbrekende deel in.", "punt|puntsymmetrisch|draai|draaisymmetrisch", "Puntsymmetrisch = draaisymmetrisch over 180°."),
]
BEGRIP_WO = [
    ("F-hoeken bij evenwijdige lijnen zijn even groot.", True, "Daarom kun je met F-hoeken hoeken berekenen."),
    ("Twee Z-hoeken bij evenwijdige lijnen vullen elkaar altijd aan tot 180°.", False, "Z-hoeken zijn even groot."),
    ("Wie een figuur in een punt spiegelt, krijgt een figuur die draaisymmetrisch is over 180°.", True, "Spiegelen in een punt = draaien over 180°."),
    ("Een spiegelbeeld is niet gelijkvormig met de oorspronkelijke figuur.", False, "Een spiegelbeeld is wel gelijkvormig, zelfs even groot."),
    ("Een stomphoekige driehoek heeft twee scherpe hoeken.", True, "Eén stompe en twee scherpe hoeken."),
    ("Twee gelijkbenige driehoeken zijn altijd gelijkvormig.", False, "De tophoeken kunnen verschillen."),
    ("Als alle zijden 3 keer zo groot worden, wordt de oppervlakte 9 keer zo groot.", True, "k² = 3² = 9."),
    ("Bij een vergroting met factor 2 worden ook de hoeken twee keer zo groot.", False, "Hoeken blijven gelijk bij vergroten."),
    ("Met zijden van 4 cm, 5 cm en 10 cm kun je een driehoek tekenen.", False, "4 + 5 = 9 is niet langer dan 10."),
    ("Als twee F-hoeken gelijk zijn, dan zijn de lijnen evenwijdig.", True, "Het omgekeerde van de F-hoeken-regel geldt ook."),
]
def q_bmc(rng, i): v, g, f, u = BEGRIP_MC[i]; return MC(v, g, f, u)
def q_bin(rng, i): v, a, u = BEGRIP_IN[i]; return IN(v, a, u)
def q_bwo(rng, i): v, w, u = BEGRIP_WO[i]; return WO(v, w, u)

THEORIE_BEGRIP = (
    "<h3>Begrippen H3 · Vlakke figuren</h3>\n<p>Alle begrippen uit hoofdstuk 3 op een rij. Ken je ze, dan begrijp je de toetsvragen meteen.</p>\n"
    "<h4>§3.1 F-hoeken en Z-hoeken</h4><ul>"
    "<li><b>F-hoeken</b> — als twee evenwijdige lijnen gesneden worden door een andere lijn, liggen F-hoeken op dezelfde plaats bij elk snijpunt. Ze zijn even groot.</li>"
    "<li><b>Z-hoeken</b> — liggen tussen de evenwijdige lijnen, aan weerszijden van de snijlijn. Ze zijn even groot.</li>"
    "<li><b>Omgekeerd</b> — zijn F-hoeken of Z-hoeken even groot, dan zijn de lijnen evenwijdig.</li>"
    "<li><b>overstaande hoeken</b> zijn gelijk; twee hoeken die samen een <b>gestrekte hoek</b> vormen zijn samen 180°.</li>"
    "<li><b>trapezium</b> — een vierhoek waarvan twee zijden evenwijdig lopen. De twee hoeken aan één been zijn samen 180°.</li></ul>"
    "<h4>§3.2 Spiegelen</h4><ul>"
    "<li><b>spiegelen in een lijn</b> geeft een <b>lijnsymmetrische</b> figuur; de spiegellijn is de <b>symmetrieas</b>. Punt en spiegelbeeld liggen even ver van de lijn, op een lijn loodrecht op de spiegellijn.</li>"
    "<li><b>spiegelen in een punt</b> geeft een <b>puntsymmetrische</b> figuur: draaisymmetrisch over 180°. Het spiegelpunt ligt midden tussen punt en spiegelbeeld.</li>"
    "<li>Bij spiegelen in een lijn moet je de figuur <b>omkeren</b> om hem in dezelfde stand te krijgen; bij een punt is draaien genoeg.</li>"
    "<li>Een spiegelbeeld is <b>gelijkvormig</b> met het origineel (lengtes en hoeken blijven gelijk).</li>"
    "<li>In een assenstelsel: in de y-as (x, y) → (−x, y); in de x-as (x, y) → (x, −y); in de oorsprong (x, y) → (−x, −y).</li></ul>"
    "<h4>§3.3 Driehoek tekenen</h4><ul>"
    "<li>Drie zijden gegeven: 1 teken een zijde, 2 cirkelboog met de passer voor de tweede zijde, 3 cirkelboog voor de derde zijde, 4 snijpunt = derde hoekpunt, verbinden.</li>"
    "<li>Dat lukt alleen als de twee kortste zijden samen <b>langer</b> zijn dan de langste zijde.</li>"
    "<li><b>scherphoekige driehoek</b> — alle hoeken scherp (kleiner dan 90°). <b>stomphoekige driehoek</b> — één hoek stomp (groter dan 90°). Twee stompe hoeken kan niet.</li></ul>"
    "<h4>§3.4 en §3.5 Gelijkvormige driehoeken</h4><ul>"
    "<li><b>gelijkvormig</b> — de ene driehoek is een vergroting of verkleining van de andere.</li>"
    "<li>Aantonen: de <b>overeenkomstige hoeken</b> zijn gelijk, óf de <b>overeenkomstige zijden</b> zijn met dezelfde <b>factor</b> vermenigvuldigd (zet ze boven elkaar in een <b>verhoudingstabel</b>).</li>"
    "<li>Zijde berekenen: 1 overeenkomstige hoeken zoeken, 2 verhoudingstabel + factor, 3 zijde = zijde × factor.</li>"
    "<li>Bij factor k worden alle zijden k keer zo groot en de <b>oppervlakte k² keer</b> zo groot.</li></ul>")

# =====================================================================
# Toetsplannen
# =====================================================================
# (naam, soort, niveau) — soort: in/mc/wo ; niveau 1 = basis … 3 = eindniveau
POOL = {
    "3.1": [("q31_bereken", "in", 1), ("q31_bereken", "in", 2), ("q31_som", "in", 2), ("q31_trapezium", "in", 1), ("q31_parallellogram", "in", 1),
            ("q31_driehoek_ev", "in", 2), ("q31_zandloper_hoek", "in", 3), ("q31_ruit", "in", 2),
            ("q31_naam", "mc", 1), ("q31_trap_zijden", "mc", 2), ("q31_naam", "mc", 2),
            ("q31_wo_reden", "wo", 1), ("q31_evenwijdig_wo", "wo", 2), ("q31_wo_begrip", "wo", 1)],
    "3.2": [("q32_lijn", "in", 2), ("q32_punt", "in", 2), ("q32_midden", "in", 3), ("q32_afstand", "in", 1), ("q32_behoud", "in", 1), ("q32_draaihoek", "in", 2),
            ("q32_as_mc", "mc", 1), ("q32_figuren", "mc", 2), ("q32_letters", "mc", 1), ("q32_omkeren", "mc", 2),
            ("q32_wo", "wo", 1), ("q32_wo_coord", "wo", 2)],
    "3.3": [("q33_grens", "in", 2), ("q33_passer", "in", 1), ("q33_derde", "in", 1), ("q33_aantal", "in", 1), ("q33_gelijkbenig", "in", 2), ("q33_schaal", "in", 2),
            ("q33_kan_mc", "mc", 2), ("q33_stappen", "mc", 1), ("q33_soort", "mc", 2), ("q33_zijdensoort", "mc", 1), ("q33_waarom", "mc", 3),
            ("q33_kan_wo", "wo", 1), ("q33_wo", "wo", 1)],
    "3.4": [("q34_factor", "in", 1), ("q34_overeenkomstig", "in", 2), ("q34_mogelijk", "in", 3), ("q34_fig_factor", "in", 2), ("q33_derde", "in", 1),
            ("q34_welke", "mc", 2), ("q34_welke_hoek", "mc", 2), ("q34_voorwaarde_mc", "mc", 1),
            ("q34_hoeken_wo", "wo", 1), ("q34_zijden_wo", "wo", 2), ("q34_wo_begrip", "wo", 1), ("q34_gelijkbenig", "wo", 3)],
    "3.5": [("q35_zijde", "in", 1), ("q35_snavel", "in", 2), ("q35_zandloper", "in", 2), ("q35_spiegel", "in", 2), ("q35_schaduw", "in", 3),
            ("q35_opp", "in", 1), ("q35_opp_zijde", "in", 3), ("q35_pyth", "in", 3),
            ("q35_mc_fout", "mc", 1), ("q34_welke", "mc", 2), ("q35_mc_fout", "mc", 2),
            ("q35_opp_wo", "wo", 1), ("q34_zijden_wo", "wo", 2)],
}
# mc-vragen met maar één echt ‘mc’-sjabloon in de pool: aanvullen met een tekstvraag uit dezelfde §
MC_EXTRA = {"3.1": ["q31_naam", "q31_trap_zijden"], "3.2": ["q32_as_mc", "q32_figuren", "q32_letters", "q32_omkeren"]}
TITELS = {"3.1": "F-hoeken en Z-hoeken", "3.2": "Spiegelen", "3.3": "Driehoek tekenen", "3.4": "Gelijkvormige driehoeken", "3.5": "Rekenen met gelijkvormigheid"}
NIVEAU = ["basis", "basis", "oefenen", "oefenen", "gemengd", "gemengd", "toetsniveau", "toetsniveau", "eindniveau", "eindniveau"]

def plan_voor(par, t, rng):
    """20 vragen: 10 invul, 6 mc, 4 waar/onwaar (2 waar, 2 onwaar); niveau schuift op met t (0…9)."""
    w = lambda lvl: [3.0, 2.0, 1.0][lvl - 1] * (1 - t / 9) + [0.6, 1.6, 3.0][lvl - 1] * (t / 9)
    def kies(soort, aantal):
        pool = [(nm, lv) for nm, s, lv in POOL[par] if s == soort]
        uit, tel = [], {}
        while len(uit) < aantal:
            nm, lv = rng.choices(pool, weights=[w(lv) for _, lv in pool])[0]
            if tel.get(nm, 0) >= (4 if soort == "in" else 3 if soort == "mc" else 2) and len({p[0] for p in pool}) > 1: continue
            tel[nm] = tel.get(nm, 0) + 1; uit.append(nm)
        return uit
    wo = kies("wo", 4); tf = rng.sample(["T", "T", "F", "F"], 4)
    plan = kies("in", 10) + kies("mc", 6) + [f"{a}:{b}" for a, b in zip(wo, tf)]
    rng.shuffle(plan)
    return plan

def bouw(slot, rng):
    naam, _, tf = slot.partition(":")
    if naam.startswith("bmc"): return q_bmc(rng, int(naam[3:]))
    if naam.startswith("bin"): return q_bin(rng, int(naam[3:]))
    if naam.startswith("bwo"): return q_bwo(rng, int(naam[3:]))
    fn = globals()[naam]
    return fn(rng, tf == "T") if tf else fn(rng)

def maak(plan, rng, GEZIEN, norm, par=None):
    vragen = []
    for slot in plan:
        kandidaten = [slot]
        if par:   # bij uitputting (vaste stellingenbank): ander sjabloon van dezelfde soort
            naam, _, tf = slot.partition(":"); soort = next(s for nm, s, _ in POOL[par] if nm == naam)
            kandidaten += [nm + (":" + tf if tf else "") for nm, s, _ in POOL[par] if s == soort and nm != naam]
        for kand in kandidaten:
            for _ in range(300):
                v = bouw(kand, rng)
                if norm(v["vraag"]) not in GEZIEN: break
            else: continue
            break
        else: raise SystemExit("geen unieke vraag: " + slot)
        GEZIEN.add(norm(v["vraag"]))
        if v["type"] == "invul": assert v["antwoord"], v
        vragen.append(v)
    mcs = [v for v in vragen if v["type"] == "mc"]
    def volgorde():   # mc_volgorde + gate kural 16 (hele reeks periodiek met periode 2–4)
        while True:
            q = mc_volgorde(rng, len(mcs))
            if not any(all(q[i] == q[i - p] for i in range(p, len(q))) for p in (2, 3, 4)): return q
    pos = iter(volgorde() if len(mcs) >= 5 else rng.sample(range(4), len(mcs)))
    for v in mcs:
        o = v.pop("_opts"); rest = o[1:]; rng.shuffle(rest); j = next(pos); rest.insert(j, o[0]); v["opties"] = rest; v["antwoord"] = j
    return vragen

def naar_oefen(v):
    if v["type"] == "invul": return dict(v, type="invoer")
    return v

KOP = ("/* =========================================================\n   Duru's Wiskunde (HAVO 3) — {t}\n"
       "   Bron: Noordhoff H3 Vlakke figuren (blz. 87–119; opdrachten met andere getallen, teken-opdrachten nakijkbaar gemaakt)\n"
       "   Gegenereerd met tools/gen_wiskunde_h3_vlakke_figuren.py\n   ========================================================= */\n")

def bestaande_vragen(data):
    js = ("const fs=require('fs'),vm=require('vm');const c={window:{},console};c.window=c;vm.createContext(c);"
          "vm.runInContext(\"var DURU={examens:[],onderwerpen:[]};DURU.registerExamen=e=>DURU.examens.push(e);DURU.register=o=>DURU.onderwerpen.push(o);\",c);"
          f"const d={json.dumps(data)};for(const f of fs.readdirSync(d).sort()){{if(f.includes('vlakke'))continue;"
          "try{vm.runInContext(fs.readFileSync(d+'/'+f,'utf8'),c)}catch(e){}}"
          "const v=[];for(const e of c.DURU.examens.concat(c.DURU.onderwerpen))for(const q of e.vragen||[])v.push(q.vraag);console.log(JSON.stringify(v))")
    return json.loads(subprocess.check_output(["node", "-e", js]))

if __name__ == "__main__":
    OUT = sys.argv[1]
    norm = lambda t: " ".join(t.lower().split())
    bekend = [v for v in bestaande_vragen(OUT)]
    GEZIEN = {norm(t) for t in bekend}
    print(f"{len(GEZIEN)} bestaande vragen")
    nr = 161
    for p_i, par in enumerate(TITELS):
        for t in range(10):
            rng = random.Random(31000 + p_i * 1000 + t * 37)
            vragen = maak(plan_voor(par, t, rng), rng, GEZIEN, norm, par)
            titel = f"Proeftoets {nr} — §{par} {TITELS[par]} ({t + 1}/10, {NIVEAU[t]})"
            ex = {"id": f"ex-wiskunde-vlakke-{par.replace('.', '')}-{t + 1}", "hoofdstuk": 3, "paragraaf": par, "titel": titel,
                  "vak": "Wiskunde · Hoofdstuk 3 · Vlakke figuren", "icoon": "📐", "duurMin": 30, "vragen": vragen}
            with open(f"{OUT}/examen_{nr}.js", "w") as fh:
                fh.write(KOP.format(t=titel) + "DURU.registerExamen(" + json.dumps(ex, ensure_ascii=False, indent=2) + ");\n")
            nr += 1
    # begrippentoets (examen_211)
    rng = random.Random(31999); GB = set()
    plan = [f"bmc{k}" for k in range(len(BEGRIP_MC)) if k % 3 != 2][:12] + [f"bin{k}" for k in (0, 5)] + [f"bwo{k}" for k in (0, 1, 3, 5, 8, 9)]   # bin2/3/4/6: antwoord staat in mc-vraag/opties (LEK) of in het onderwerp
    vragen = maak(plan, rng, GB, norm)
    titel = f"Proeftoets {nr} — Begrippentoets H3 Vlakke figuren"
    ex = {"id": "ex-wiskunde-vlakke-begrippen-1", "hoofdstuk": 3, "paragraaf": "begrippen", "titel": titel,
          "vak": "Wiskunde · Hoofdstuk 3 · Vlakke figuren", "icoon": "📖", "duurMin": 20, "vragen": vragen}
    with open(f"{OUT}/examen_{nr}.js", "w") as fh:
        fh.write(KOP.format(t=titel) + "DURU.registerExamen(" + json.dumps(ex, ensure_ascii=False, indent=2) + ");\n")
    # begrippen-onderwerp (andere vragen dan de toets waar het kan)
    rng = random.Random(31998)
    oplan = [f"bmc{k}" for k in range(len(BEGRIP_MC)) if k % 3 == 2] + [f"bin{k}" for k in (1, 4, 7)] + [f"bwo{k}" for k in (2, 4, 6, 7)]
    ovr = [naar_oefen(v) for v in maak(oplan, rng, set(), norm)]
    o = {"id": "h3-vlakke-figuren-begrippen", "hoofdstuk": 3, "paragraaf": "begrippen", "titel": "Begrippen & Kernconcepten — Vlakke figuren",
         "korteUitleg": "F-hoeken, Z-hoeken, trapezium, spiegelen in een lijn en een punt, scherp- en stomphoekig, gelijkvormig, factor en oppervlakte × k².",
         "icoon": "📖", "kleur": "blauw", "theorie": THEORIE_BEGRIP, "vragen": ovr}
    with open(f"{OUT}/vlakke_figuren_begrippen.js", "w") as fh:
        fh.write(KOP.format(t="Begrippen H3 Vlakke figuren") + "DURU.register(" + json.dumps(o, ensure_ascii=False, indent=2) + ");\n")
    print(f"geschreven: examen_161 … {nr}, vlakke_figuren_begrippen.js")
