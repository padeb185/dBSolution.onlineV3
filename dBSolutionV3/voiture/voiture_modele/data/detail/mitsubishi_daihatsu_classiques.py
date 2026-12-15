"""Mitsubishi et Daihatsu d'avant 1990 absentes de mitsubishi.py et daihatsu.py.
Mitsubishi (vendues sous la marque Colt au Royaume-Uni et en Scandinavie) : Lancer A70 et A170 (Lancer EX), Colt A150,
Sapporo A120, Tredia / Cordia, Space Wagon D00, L300 (P00 et P10-P20).
Daihatsu : Charade G10 et G11, Cuore L55 et L80 (Domino au Royaume-Uni).
Moteurs 4G32 / 4G63 / 4G63T repris de mitsubishi.py, CB / CL / ED de daihatsu.py ; moteurs anciens ajoutés.
Puissances DIN européennes en ch ; couples, réservoirs et freins indicatifs, à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from . import mitsubishi as mi
from . import daihatsu as da

E_, D = "ESS", "DSL"
C, B = "CHAINE", "COURROIE"


def a(l, rpm, nmrpm, q, d=B, c=E_, n=4, t="ATM"):
    return f(t, c, l, d, n, rpm, nmrpm, "15W40", q, 10000)


def v(nom, fam, nm, debut=None, fin=None):
    sp = {k: x for k, x in (("debut", debut), ("fin", fin)) if x}
    return (nom, fam, nm, sp) if sp else (nom, fam, nm)


FAMILLES = {
    "4G42-1.2": a(1.2, 6000, 4000, 3.5, C), "4G33-1.4": a(1.4, 6000, 4000, 3.5, C), "4G11-1.2": a(1.2, 5500, 3500, 3.5),
    "4G12-1.4": a(1.4, 5500, 3500, 3.5), "4G52-2.0": a(2.0, 5500, 3500, 4.5, C), "4G54-2.6": a(2.6, 5000, 3000, 4.5, C),
    "4G62-1.8": a(1.8, 5500, 3500, 4.0), "4G62T-1.8": a(1.8, 5500, 3000, 4.0, t="TURBO"), "4D65T-1.8": a(1.8, 4500, 2500, 4.5, c=D, t="TURBO"),
    "4D55-2.3": a(2.3, 4200, 2500, 5.5, c=D), "4D56-2.5D": a(2.5, 4200, 2000, 5.5, c=D),
    **{k: mi.FAMILLES[k] for k in ("4G32-1.6", "4G63-2.0", "4G63T-2.0")},
    "DAI-AB-0.55": a(0.55, 6000, 3500, 2.2, C, n=2),
    **{k: da.FAMILLES[k] for k in ("CB-1.0", "CL-1.0TD", "ED-0.85")},
    "CB-1.0T": a(1.0, 5500, 3500, 3.0, n=3, t="TURBO"),
}
IND = "versions européennes ; couple, réservoir et freins indicatifs, à vérifier"
COLT = "vendue sous la marque Colt au Royaume-Uni ; "

mm = SaisieMoteurs(FAMILLES, "Mitsubishi", lambda fam: "Mitsubishi")
LM = []
mm(LM, "Lancer", "A70", "1", "1973-02", "1979-03", [v("1.2 55", "4G42-1.2", 88), v("1.4 68", "4G33-1.4", 108), v("GSR 1.6 100", "4G32-1.6", 137, "1974-01")],
   portes=4, places=5, reservoir=45, remarques="Victoires au Safari Rally (1974, 1976) ; " + COLT + IND)
mm(LM, "Lancer", "A170", "1", "1979-03", "1987-12",
   [v("1.4 70", "4G12-1.4", 109), v("1.6 85", "4G32-1.6", 127), v("2.0 Turbo 170", "4G63T-2.0", 245, "1981-01", "1983-12")],
   portes=4, places=5, reservoir=50, remarques="Lancer EX ; " + COLT + IND)
mm(LM, "Colt", "A150", "1", "1978-03", "1983-12", [v("1.2 55", "4G11-1.2", 88), v("1.4 70", "4G12-1.4", 109)], portes=3, places=5, reservoir=40,
   remarques="Mirage, première traction avant Mitsubishi, boîte Super Shift à double gamme ; " + IND)
mm(LM, "Sapporo", "A120", "1", "1976-09", "1984-12", [v("2.0 90", "4G52-2.0", 155), v("2.6 103", "4G54-2.6", 196, "1978-01")],
   portes=2, places=4, reservoir=60, remarques="Galant Lambda (coupé), Chrysler Sigma Scorpion ; " + IND)
mm(LM, "Tredia / Cordia", "A210", "1", "1982-02", "1990-12",
   [v("Tredia 1.6 75", "4G32-1.6", 118), v("Cordia 1.8 90", "4G62-1.8", 140), v("Cordia Turbo 1.8 116", "4G62T-1.8", 186, "1984-01")],
   portes=4, places=5, reservoir=50, remarques="Tredia (berline) et Cordia (coupé) ; " + IND)
mm(LM, "Space Wagon", "D00", "1", "1983-02", "1991-05",
   [v("1.8 90", "4G62-1.8", 140), v("2.0 102", "4G63-2.0", 160, "1987-01"), v("1.8 TD 75", "4D65T-1.8", 152, "1985-01")],
   portes=5, places=7, reservoir=55, remarques="Chariot au Japon ; " + IND)
mm(LM, "L300", "P00", "1", "1980-01", "1986-12", [v("1.6 72", "4G32-1.6", 123), v("2.0 88", "4G63-2.0", 156), v("2.3 D 65", "4D55-2.3", 135)],
   portes=4, places=8, reservoir=55, remarques="Delica, fourgon et minibus ; " + IND)
mm(LM, "L300", "P10-P20", "1", "1986-09", "1994-12", [v("2.0 88", "4G63-2.0", 156), v("2.5 D 72", "4D56-2.5D", 150)], portes=4, places=8, reservoir=60,
   remarques="Delica, versions 4 × 4 ; " + IND)

for _d in LM:  # boîtes réelles là où la règle générale se trompe
    if _d["generation"] == "A70":
        _d["boites"] = [("Mitsubishi", "BVM 4 rapports"), ("Mitsubishi", "BVA 3 rapports")]

md = SaisieMoteurs(FAMILLES, "Daihatsu", lambda fam: "Daihatsu")
LD = []
md(LD, "Charade", "G10", "1", "1977-10", "1983-01", [v("1.0 50", "CB-1.0", 72)], portes=5, places=4, reservoir=35,
   remarques="Trois cylindres, voiture de l'année au Japon 1979 ; " + IND)
md(LD, "Charade", "G11", "1", "1983-01", "1987-01", [v("1.0 52", "CB-1.0", 76), v("Turbo 1.0 68", "CB-1.0T", 106, "1984-01"), v("1.0 TD 50", "CL-1.0TD", 91, "1984-01")],
   portes=5, places=5, reservoir=35, remarques="Plus petit Diesel de série à l'époque ; " + IND)
md(LD, "Cuore", "L55", "1", "1980-06", "1985-08", [v("0.55 31", "DAI-AB-0.55", 41)], portes=3, places=4, reservoir=27,
   remarques="Kei car bicylindre ; Domino au Royaume-Uni ; " + IND)
md(LD, "Cuore", "L80", "1", "1985-08", "1990-03", [v("0.85 41", "ED-0.85", 64)], portes=3, places=4, reservoir=30, remarques="Version 850 cm³ pour l'export ; " + IND)

for _d in LD:
    if _d["generation"] == "L55":
        _d["boites"] = [("Daihatsu", "BVM 4 rapports")]

DETAIL = {"Mitsubishi": LM, "Daihatsu": LD}
MOTEURS = {}
for _m, _l, _n in ((mm, LM, "Mitsubishi"), (md, LD, "Daihatsu")):
    _M = Motorisations(_n, FAMILLES, _m.table, _m.eres, prefixes=())
    _M.lier(_l)
    for _k, _x in _M.moteurs().items():
        _deja = {m["code_moteur"] for m in MOTEURS.get(_k, [])}
        MOTEURS.setdefault(_k, []).extend(m for m in _x if m["code_moteur"] not in _deja)
