"""Citroën, Panhard et Simca (modèles anciens absents des fichiers de ces marques) : générations, phases, motorisations
(marché français) et moteurs liés.
Citroën : B10, U23 et C35 ; Panhard : Phénix (Types 1895-1902), 7 à 15 CV à soupapes (1902-1910), 10 CV Knight (X47),
Panoramique et 6 DS ; Simca : 6 et 9 Sport.
Moteurs repris de citroen.py, citroen_ancetres.py, panhard.py et simca.py (mêmes familles) ; quelques moteurs Panhard ajoutés.
Puissances en ch. Données indicatives, à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from . import citroen as cit
from . import citroen_ancetres as cita
from . import panhard as pan
from . import simca as sim

IND = "données indicatives (modèle ancien), à vérifier"


def v(nom, fam, nm, debut=None, fin=None):
    sp = {k: x for k, x in (("debut", debut), ("fin", fin)) if x}
    return (nom, fam, nm, sp) if sp else (nom, fam, nm)


def anc(l, n, rpm, nmrpm, q):
    return f("ATM", "ESS", l, "NC", n, rpm, nmrpm, "SAE30", q, 2000)


# ---------------------------------------------------------------- Citroën
F_CIT = {"CIT-B-1.45": cita.FAMILLES["CIT-B-1.45"],
         **{k: cit.FAMILLES[k] for k in ("CIT-11", "CIT-M-2.0", "CIT-M-2.2D", "CIT-M-2.5D")}}
mc = SaisieMoteurs(F_CIT, "Citroën")
LC = []
mc(LC, "B10", "B10", "1", "1924-10", "1925-12", [v("1.45 22", "CIT-B-1.45", 70)], portes=4, places=4, reservoir=40,
   remarques="Première carrosserie « tout acier » en Europe ; " + IND)
mc(LC, "U23", "U23", "1", "1935-01", "1969-12", [v("1.9 45", "CIT-11", 118, fin="1952-12"), v("1.9 56", "CIT-11", 125, "1953-01")],
   portes=2, places=3, reservoir=65, remarques="Camion 2 t à 3,5 t, moteur de la Traction 11 ; " + IND)
mc(LC, "C35", "C35", "1", "1974-05", "1992-12",
   [v("2.0 75", "CIT-M-2.0", 150), v("2.2 D 66", "CIT-M-2.2D", 125), v("2.5 D 75", "CIT-M-2.5D", 152, "1980-01")], portes=4, places=3, reservoir=75,
   remarques="Fourgon et châssis-cabine (base Fiat 242), moteurs de la CX ; " + IND)
MOT_C = Motorisations("Citroën", F_CIT, mc.table, mc.eres, prefixes=())
MOT_C.lier(LC)

# ---------------------------------------------------------------- Panhard
F_PAN = {
    "PANHARD-PHENIX-1.2": anc(1.2, 2, 1000, 700, 2.0),
    "PANHARD-L4-3.3": anc(3.3, 4, 1400, 900, 5.0),
    "PANHARD-KNIGHT-L4-1.5": anc(1.5, 4, 2600, 1500, 3.5),
    **{k: pan.FAMILLES[k] for k in ("PANHARD-KNIGHT-L6-2.3", "PANHARD-KNIGHT-L6-2.5")},
}
mp = SaisieMoteurs(F_PAN, "Panhard")
LP = []
mp(LP, "Phénix", "Phénix", "1", "1895-01", "1902-12", [v("1.2 Phénix 6", "PANHARD-PHENIX-1.2", 35)], portes=0, places=4, reservoir=25,
   remarques="Panhard & Levassor « système Panhard » (moteur avant, boîte à engrenages), bicylindre Phénix ; " + IND)
mp(LP, "Types 7 à 15 CV", "Soupapes", "1", "1902-01", "1910-12", [v("3.3 L4 15", "PANHARD-L4-3.3", 100)], portes=4, places=4, reservoir=50,
   remarques="Quatre cylindres à soupapes, avant les moteurs sans soupapes Knight ; " + IND)
mp(LP, "10 CV", "X47", "1", "1922-01", "1930-12", [v("1.5 Knight 25", "PANHARD-KNIGHT-L4-1.5", 75)], portes=4, places=4, reservoir=45,
   remarques="Moteur sans soupapes Knight ; " + IND)
mp(LP, "Panoramique", "Panoramique", "1", "1934-01", "1937-12", [v("2.3 L6 Knight 60", "PANHARD-KNIGHT-L6-2.3", 150)], portes=4, places=5, reservoir=60,
   remarques="Pare-brise à montants vitrés « panoramiques » ; " + IND)
mp(LP, "6 DS", "6 DS", "1", "1930-01", "1937-12", [v("2.5 L6 Knight 70", "PANHARD-KNIGHT-L6-2.5", 165)], portes=4, places=5, reservoir=70,
   remarques="Grande routière six cylindres sans soupapes ; " + IND)
MOT_P = Motorisations("Panhard", F_PAN, mp.table, mp.eres, prefixes=())
MOT_P.lier(LP)

# ---------------------------------------------------------------- Simca
F_SIM = {k: sim.FAMILLES[k] for k in ("FIAT-0.6", "FIAT-1.1-SIMCA")}
ms = SaisieMoteurs(F_SIM, "Simca", sim.motoriste)
LS = []
ms(LS, "6", "6", "1", "1947-10", "1950-12", [v("0.6 16", "FIAT-0.6", 32)], portes=2, places=2, reservoir=21,
   remarques="Successeur de la Simca 5 (Fiat 500 C) ; " + IND)
ms(LS, "9 Sport", "9 Sport", "1", "1950-10", "1952-12", [v("1.2 50", "FIAT-1.1-SIMCA", 80)], portes=2, places=4, reservoir=42,
   remarques="Coupé et cabriolet carrossés par Facel ; " + IND)
MOT_S = Motorisations("Simca", F_SIM, ms.table, ms.eres, prefixes=())
MOT_S.lier(LS)

DETAIL = {"Citroën": LC, "Panhard": LP, "Simca": LS}
MOTEURS = {}
for _mot in (MOT_C, MOT_P, MOT_S):
    for _k, _v in _mot.moteurs().items():
        MOTEURS.setdefault(_k, []).extend(_v)
