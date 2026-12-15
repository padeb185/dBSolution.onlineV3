"""Allemandes anciennes manquantes (1924-1986) : Ford Allemagne (Taunus G93A, Taunus 12M / 15M, 17M / 20M / 26M de P2 à P7,
Capri Mk1 à Mk3), Opel (4/12 PS « Laubfrosch », P4, Super 6, Admiral 1937, Admiral A / B, Diplomat A / B, Olympia A) et
Volkswagen Type 147 « Fridolin ».
Moteurs repris de ford_complement.py (Pinto, Cologne, Kent), saab_complement.py (V4 Ford « Cologne »), ginetta.py (Essex V6),
opel.py (CIH), chevrolet_classiques.py (V8 Chevrolet des Opel), volkswagen_classiques.py (boxer) ; moteurs anciens ajoutés.
Puissances DIN en ch. Couples, réservoirs et freins indicatifs, à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from . import ford_complement as fco
from . import saab_complement as sco
from . import ginetta as gi
from . import opel as op
from . import chevrolet_classiques as cc
from . import volkswagen_classiques as vwc

E_ = "ESS"


def a(l, n, rpm, nmrpm, q, km=5000, d="NC", h="SAE30", **kw):
    return f("ATM", E_, l, d, n, rpm, nmrpm, h, q, km, **kw)


def v(nom, fam, nm, debut=None, fin=None):
    sp = {k: x for k, x in (("debut", debut), ("fin", fin)) if x}
    return (nom, fam, nm, sp) if sp else (nom, fam, nm)


IND = "modèle ancien : couple, réservoir et freins indicatifs, à vérifier"

# ================================================================ Ford (Cologne)
FFO = {
    "FORD-TAUNUS-1.2": a(1.2, 4, 4250, 2300, 3.0, 2500),
    "FORD-TAUNUS-1.5": a(1.5, 4, 4250, 2500, 3.5),
    "FORD-TAUNUS-1.7": a(1.7, 4, 4250, 2300, 3.5),
    "FORD-V4-1.2": a(1.2, 4, 4500, 2400, 3.5, a="V"),
    "FORD-V4-1.3": a(1.3, 4, 5000, 2500, 3.5, h="20W50", a="V"),
    "FORD-V4-1.5": sco.FAMILLES["FORD-V4-1.5"], "FORD-V4-1.7": sco.FAMILLES["FORD-V4-1.7"],
    "COLOGNE-2.0": a(2.0, 6, 5000, 3000, 4.5, h="20W50", a="V"),
    "COLOGNE-2.3": fco.FAMILLES["COLOGNE-2.3"], "COLOGNE-2.6": a(2.6, 6, 5800, 3500, 4.5, h="20W50", a="V"),
    "COLOGNE-2.8": fco.FAMILLES["COLOGNE-2.8"], "ESSEX-3.0V6": gi.FAMILLES["ESSEX-3.0V6"],
    "KENT-1.3": fco.FAMILLES["KENT-1.3"], "PINTO-1.6": fco.FAMILLES["PINTO-1.6"], "PINTO-2.0": fco.FAMILLES["PINTO-2.0"],
}
mfo = SaisieMoteurs(FFO, "Ford")
LFO = []
mfo(LFO, "Taunus", "G93A", "1", "1948-11", "1952-12", [v("1.2 34", "FORD-TAUNUS-1.2", 74)], portes=2, places=4, reservoir=32,
    remarques="« Buckeltaunus », reprise du Taunus d'avant-guerre, quatre cylindres soupapes latérales 1 172 cm³ ; " + IND)
mfo(LFO, "Taunus 12M", "G13", "1", "1952-01", "1962-12", [v("12M 1.2 38", "FORD-TAUNUS-1.2", 78), v("15M 1.5 55", "FORD-TAUNUS-1.5", 105, "1955-01", "1959-12")],
    portes=2, places=5, reservoir=36, remarques="« Weltkugel » ; 15M à moteur culbuté ; " + IND)
mfo(LFO, "Taunus 17M", "P2", "1", "1957-08", "1960-08", [v("1.7 60", "FORD-TAUNUS-1.7", 125)], portes=4, places=5, reservoir=45, remarques="« Barocktaunus » ; " + IND)
mfo(LFO, "Taunus 17M", "P3", "1", "1960-09", "1964-08",
    [v("1.5 55", "FORD-TAUNUS-1.5", 105), v("1.7 60", "FORD-TAUNUS-1.7", 125), v("TS 1.8 70", "FORD-TAUNUS-1.7", 132, "1962-01")],
    portes=4, places=5, reservoir=45, remarques="« Badewanne » ; TS à freins à disque avant ; " + IND)
mfo(LFO, "Taunus 12M", "P4", "1", "1962-09", "1966-08",
    [v("1.2 V4 40", "FORD-V4-1.2", 83), v("1.5 V4 50", "FORD-V4-1.5", 108, "1963-09"), v("TS 1.5 V4 65", "FORD-V4-1.5", 115, "1963-09")],
    portes=4, places=5, reservoir=38, remarques="Première Ford allemande à traction avant, V4 « Cologne » ; " + IND)
mfo(LFO, "Taunus 17M / 20M", "P5", "1", "1964-09", "1967-08",
    [v("1.5 V4 60", "FORD-V4-1.5", 108), v("1.7 V4 70", "FORD-V4-1.7", 128), v("20M 2.0 V6 85", "COLOGNE-2.0", 147), v("20M TS 2.0 V6 90", "COLOGNE-2.0", 150)],
    portes=4, places=5, reservoir=55, remarques=IND)
mfo(LFO, "Taunus 12M / 15M", "P6", "1", "1966-09", "1970-07",
    [v("12M 1.3 V4 50", "FORD-V4-1.3", 93), v("15M 1.5 V4 55", "FORD-V4-1.5", 108), v("15M RS 1.7 V4 70", "FORD-V4-1.7", 128, "1967-09")],
    portes=4, places=5, reservoir=45, remarques="Remplacé par le Taunus TC ; " + IND)
mfo(LFO, "17M / 20M / 26M", "P7", "1", "1967-09", "1971-12",
    [v("17M 1.7 V4 75", "FORD-V4-1.7", 131), v("20M 2.0 V6 90", "COLOGNE-2.0", 150), v("20M 2.3 V6 108", "COLOGNE-2.3", 177, "1968-01"),
     v("26M 2.6 V6 125", "COLOGNE-2.6", 196, "1969-09")], portes=4, places=5, reservoir=55, remarques="Remplacé par la Granada ; " + IND)
mfo(LFO, "Capri", "Mk1", "1", "1969-01", "1974-01",
    [v("1.3 V4 50", "FORD-V4-1.3", 93, fin="1972-08"), v("1.5 V4 65", "FORD-V4-1.5", 113, fin="1972-08"), v("1.7 V4 75", "FORD-V4-1.7", 131, fin="1972-08"),
     v("1.6 72", "PINTO-1.6", 118, "1972-09"), v("2.0 V6 90", "COLOGNE-2.0", 150), v("2.3 V6 108", "COLOGNE-2.3", 177),
     v("RS 2600 2.6 V6 150", "COLOGNE-2.6", 226, "1970-09")], portes=2, places=4, reservoir=58,
    remarques="Coupé produit à Cologne et Halewood ; versions britanniques à moteurs Kent / Essex non détaillées ; " + IND)
mfo(LFO, "Capri", "Mk2", "1", "1974-02", "1978-03",
    [v("1.3 55", "KENT-1.3", 92), v("1.6 72", "PINTO-1.6", 118), v("2.0 V6 90", "COLOGNE-2.0", 150), v("2.3 V6 108", "COLOGNE-2.3", 177),
     v("3.0 V6 138", "ESSEX-3.0V6", 235)], portes=3, places=4, reservoir=58, remarques="Hayon arrière ; " + IND)
mfo(LFO, "Capri", "Mk3", "1", "1978-03", "1986-12",
    [v("1.3 60", "KENT-1.3", 92, fin="1982-12"), v("1.6 73", "PINTO-1.6", 118), v("2.0 101", "PINTO-2.0", 162), v("2.3 V6 114", "COLOGNE-2.3", 180),
     v("3.0 V6 138", "ESSEX-3.0V6", 235, fin="1981-12"), v("2.8 Injection 160", "COLOGNE-2.8", 221, "1981-05")], portes=3, places=4, reservoir=58,
    remarques="Dernières années (280 « Brooklands ») au Royaume-Uni ; " + IND)

for _d in LFO:
    if _d["variante"].startswith("RS 2600"):
        _d["boites"] = [("Ford", "BVM 4 rapports")]

# ================================================================ Opel
FOP = {
    "OPEL-SV-1.0": a(1.0, 4, 2600, 1600, 3.0, 2500),
    "OPEL-SV-1.1": a(1.1, 4, 3400, 2000, 3.0, 2500),
    "OPEL-6-2.5": op.FAMILLES["OPEL-6-2.5"],
    "OPEL-6-3.6": a(3.6, 6, 3200, 1800, 5.5, 3000),
    "CIH6-2.6": f("ATM", E_, 2.6, "CHAINE", 6, 4800, 2400, "20W50", 5.0, 10000),
    "CIH6-2.8": op.FAMILLES["CIH6-2.8"], "CIH-1.7": op.FAMILLES["CIH-1.7"], "CIH-1.9": op.FAMILLES["CIH-1.9"], "OHV-1.2": op.FAMILLES["OHV-1.2"],
    "SBC-4.6": cc.FAMILLES["SBC-4.6"], "SBC-5.4": cc.FAMILLES["SBC-5.4"],
}


def mot_opel(fam):
    return cc.motoriste(fam) if fam.startswith("SBC") else "Opel"


mop = SaisieMoteurs(FOP, "Opel", mot_opel)
LOP = []
mop(LOP, "4/12 PS Laubfrosch", "4/12 PS", "1", "1924-01", "1931-12", [v("1.0 12", "OPEL-SV-1.0", 40, fin="1925-12"), v("4/14 1.0 14", "OPEL-SV-1.0", 44, "1926-01")],
    portes=2, places=2, reservoir=25, remarques="Première voiture allemande produite à la chaîne, d'abord peinte en vert ; " + IND)
mop(LOP, "P4", "P4", "1", "1935-01", "1937-12", [v("1.1 23", "OPEL-SV-1.1", 59)], portes=2, places=4, reservoir=26, remarques=IND)
mop(LOP, "Super 6", "Super 6", "1", "1937-01", "1938-12", [v("2.5 55", "OPEL-6-2.5", 150)], portes=4, places=5, reservoir=50, remarques="Remplacée par la Kapitän ; " + IND)
mop(LOP, "Admiral", "1937", "1", "1937-11", "1939-12", [v("3.6 75", "OPEL-6-3.6", 216)], portes=4, places=6, reservoir=75, remarques=IND)
mop(LOP, "Olympia", "Olympia A", "1", "1967-09", "1970-07",
    [v("1.2 S 60", "OHV-1.2", 88), v("1.7 S 75", "CIH-1.7", 125), v("1.9 S 90", "CIH-1.9", 146)], portes=2, places=5, reservoir=45,
    remarques="Kadett B de finition supérieure ; " + IND)
mop(LOP, "Admiral", "Admiral A", "1", "1964-03", "1968-12",
    [v("2.6 100", "CIH6-2.6", 186), v("4.6 V8 190", "SBC-4.6", 373, fin="1965-12"), v("5.4 V8 230", "SBC-5.4", 441, "1966-01")],
    portes=4, places=6, reservoir=70, remarques="Trilogie « KAD » (Kapitän, Admiral, Diplomat) ; V8 Chevrolet ; " + IND)
mop(LOP, "Diplomat", "Diplomat A", "1", "1964-03", "1967-12",
    [v("4.6 V8 190", "SBC-4.6", 373, fin="1965-12"), v("5.4 V8 230", "SBC-5.4", 441, "1966-01")], portes=4, places=6, reservoir=70,
    remarques="Boîte automatique Powerglide ; Diplomat Coupé (Karmann) en 5,4 l ; " + IND)
mop(LOP, "Admiral", "Admiral B", "1", "1969-03", "1977-07",
    [v("2.8 132", "CIH6-2.8", 216), v("2.8 S 145", "CIH6-2.8", 225), v("2.8 E 165", "CIH6-2.8", 230, "1970-01")], portes=4, places=5, reservoir=70,
    remarques="Essieu arrière De Dion ; " + IND)
mop(LOP, "Diplomat", "Diplomat B", "1", "1969-03", "1977-07", [v("2.8 E 165", "CIH6-2.8", 230), v("5.4 V8 230", "SBC-5.4", 427)],
    portes=4, places=5, reservoir=70, remarques="Essieu arrière De Dion ; V8 Chevrolet 327 à boîte automatique ; " + IND)
for _d in LOP:  # boîtes réelles là où la règle générale se trompe
    if _d["generation"] in ("Admiral A", "Diplomat A") and "V8" in _d["variante"]:
        _d["boites"] = [("Opel", "BVA 2 rapports")]  # Powerglide
    elif _d["generation"] == "Diplomat B" and "V8" in _d["variante"]:
        _d["boites"] = [("Opel", "BVA 3 rapports")]  # Turbo-Hydramatic
    elif _d["variante"].startswith("2.8 E"):
        _d["boites"] = [("Opel", "BVM 4 rapports"), ("Opel", "BVA 3 rapports")]

# ================================================================ Volkswagen
FVW = {"BOXER-1.2": vwc.FAMILLES["BOXER-1.2"]}
mvw = SaisieMoteurs(FVW, "Volkswagen", lambda fam: "Volkswagen")
LVW = []
mvw(LVW, "Type 147 Fridolin", "147", "1", "1964-01", "1974-12", [v("1.2 34", "BOXER-1.2", 83)], portes=3, places=2, reservoir=40,
    remarques="Fourgonnette de la Deutsche Bundespost (Westfalia), base Type 1 et Karmann Ghia ; " + IND)

DETAIL = {"Ford": LFO, "Opel": LOP, "Volkswagen": LVW}
MOTEURS = {}
for _m, _f, _l, _n in ((mfo, FFO, LFO, "Ford"), (mop, FOP, LOP, "Opel"), (mvw, FVW, LVW, "Volkswagen")):
    _M = Motorisations(_n, _f, _m.table, _m.eres, prefixes=())
    _M.lier(_l)
    for _k, _x in _M.moteurs().items():
        _deja = {m["code_moteur"] for m in MOTEURS.get(_k, [])}
        MOTEURS.setdefault(_k, []).extend(m for m in _x if m["code_moteur"] not in _deja)
