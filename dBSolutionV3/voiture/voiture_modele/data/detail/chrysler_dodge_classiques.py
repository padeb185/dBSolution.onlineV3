"""Chrysler et Dodge d'avant 1990 absentes de chrysler.py, dodge.py et dodge_complement.py (marché nord-américain).
Chrysler : Six (B-70), Airflow, Windsor, New Yorker (Hemi FirePower et E-body / C-body), lettres 300 (C-300 à 300L), Newport,
Cordoba, LeBaron M-body et K, Fifth Avenue, Laser.
Dodge : Model 30, Coronet 1949, Lancer 1961, Monaco, D-series, Ram / Ramcharger, Caravan, 600, Lancer 1985, Diplomat, Mirada.
Moteurs Mopar repris de plymouth.py, imperial.py, chrysler.py, dodge_complement.py et britanniques_classiques.py (361),
Cummins de gaz.py ; moteurs anciens ajoutés. Puissances brutes (SAE gross) jusqu'en 1971, nettes ensuite, converties en ch.
Couples, réservoirs et freins indicatifs, à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from . import plymouth as pl
from . import imperial as im
from . import chrysler as ch
from . import dodge_complement as dc
from . import britanniques_classiques as bc
from . import gaz as gz

E_ = "ESS"


def a(l, n, rpm, nmrpm, q, d="NC", arch="L"):
    return f("ATM", E_, l, d, n, rpm, nmrpm, "SAE30", q, 3000, a=arch)


def v(nom, fam, nm, debut=None, fin=None):
    sp = {k: x for k, x in (("debut", debut), ("fin", fin)) if x}
    return (nom, fam, nm, sp) if sp else (nom, fam, nm)


FAMILLES = {
    "CHR-B70-3.3": a(3.3, 6, 3000, 1600, 5.0), "CHR-L8-4.9": a(4.9, 8, 3400, 1600, 6.6), "CHR-I6-4.1": a(4.1, 6, 3600, 1600, 4.7),
    "DODGE-L4-3.5": a(3.5, 4, 2000, 1000, 5.0), "DODGE-HEMI-3.9": a(3.9, 8, 4400, 2400, 4.7, "CHAINE", "V"),
    **{k: pl.FAMILLES[k] for k in ("FLATHEAD6-3.8", "SLANT6-2.8", "SLANT6-3.7", "K-2.2", "MITSU-2.6", "LA-5.2", "LA-5.9", "B-6.3", "B-6.6", "RB-7.2")},
    **{k: im.FAMILLES[k] for k in ("FIREPOWER-5.4", "FIREPOWER-5.8", "FIREPOWER-6.4", "RB-6.8")},
    **{k: ch.FAMILLES[k] for k in ("K-2.5", "K-2.5T", "MITSU-3.0")},
    "K-2.2T": dc.FAMILLES["K-2.2T"], "B-5.9": bc.FAMILLES["B-5.9"], "CUMMINS-6BT-5.9": gz.FAMILLES["CUMMINS-6BT-5.9"],
}


def motoriste(fam):
    if fam.startswith("MITSU"):
        return "Mitsubishi"
    return "Cummins" if fam.startswith("CUMMINS") else "Chrysler"


IND = "marché nord-américain ; couple, réservoir et freins indicatifs, à vérifier"

mc = SaisieMoteurs(FAMILLES, "Chrysler", motoriste)
LC = []
mc(LC, "Six", "B-70", "1", "1924-01", "1925-12", [v("3.3 L6 69", "CHR-B70-3.3", 190)], portes=4, places=5, reservoir=60,
   remarques="Première Chrysler, culasse à haute compression et freins hydrauliques ; " + IND)
mc(LC, "Airflow", "CU", "1", "1934-01", "1937-12", [v("4.9 L8 124", "CHR-L8-4.9", 325)], portes=4, places=6, reservoir=80,
   remarques="Carrosserie aérodynamique monocoque partielle ; " + IND)
mc(LC, "Windsor", "1946", "1", "1946-01", "1954-12", [v("4.1 L6 116", "CHR-I6-4.1", 271)], portes=4, places=6, reservoir=77,
   remarques="Six cylindres à soupapes latérales, transmission Fluid Drive ; " + IND)
mc(LC, "New Yorker", "1951", "1", "1951-01", "1954-12", [v("5.4 V8 182", "FIREPOWER-5.4", 423)], portes=4, places=6, reservoir=77,
   remarques="Premier V8 Hemi FirePower ; " + IND)
mc(LC, "300", "Lettres C-L", "1", "1955-02", "1965-12",
   [v("C-300 5.4 V8 304", "FIREPOWER-5.4", 556, fin="1955-12"), v("300B 5.8 V8 345", "FIREPOWER-5.8", 563, "1956-01", "1956-12"),
    v("300C / 300D 6.4 V8 380", "FIREPOWER-6.4", 590, "1957-01", "1958-12"), v("300E-300L 6.8 V8 385", "RB-6.8", 637, "1959-01")],
   portes=2, places=5, reservoir=87, remarques="« Banker's Hot Rod », reines de la NASCAR ; " + IND)
mc(LC, "Newport", "C-body", "1", "1961-01", "1978-12",
   [v("5.9 V8 269", "B-5.9", 488, fin="1965-12"), v("6.3 V8 274", "B-6.3", 529, "1966-01", "1971-12"), v("6.6 V8 177", "B-6.6", 441, "1972-01")],
   portes=4, places=6, reservoir=87, remarques=IND)
mc(LC, "Cordoba", "B-body", "1", "1975-01", "1983-12",
   [v("5.2 V8 152", "LA-5.2", 339), v("5.9 V8 172", "LA-5.9", 380, fin="1979-12"), v("6.6 V8 177", "B-6.6", 441, fin="1978-12")],
   portes=2, places=5, reservoir=78, remarques="« Rich Corinthian leather » ; " + IND)
mc(LC, "LeBaron", "M-body", "1", "1977-01", "1981-12", [v("3.7 L6 101", "SLANT6-3.7", 251), v("5.2 V8 137", "LA-5.2", 332)], portes=4, places=5, reservoir=74,
   remarques=IND)
mc(LC, "LeBaron", "K-body", "1", "1982-01", "1988-12",
   [v("2.2 85", "K-2.2", 150), v("2.6 93", "MITSU-2.6", 181, fin="1985-12"), v("2.2 Turbo 148", "K-2.2T", 217, "1984-01"), v("2.5 101", "K-2.5", 183, "1986-01")],
   portes=4, places=5, reservoir=53, remarques="Berline, coupé, cabriolet et Town & Country (break bois) ; " + IND)
mc(LC, "Fifth Avenue", "M-body", "1", "1982-01", "1989-12", [v("5.2 V8 142", "LA-5.2", 359)], portes=4, places=6, reservoir=68, remarques=IND)
mc(LC, "New Yorker", "E-body", "1", "1983-01", "1987-12", [v("2.2 Turbo 148", "K-2.2T", 217), v("2.6 101", "MITSU-2.6", 190, fin="1985-12")],
   portes=4, places=6, reservoir=53, remarques=IND)
mc(LC, "New Yorker", "C-body", "1", "1988-01", "1993-12", [v("3.0 V6 143", "MITSU-3.0", 231), v("3.3 V6 149", "MITSU-3.0", 244, "1990-01")],
   portes=4, places=6, reservoir=61, remarques="3.3 V6 rattaché faute de famille dédiée ; " + IND)
mc(LC, "Laser", "G-body", "1", "1984-01", "1986-12", [v("2.2 95", "K-2.2", 160), v("2.2 Turbo 148", "K-2.2T", 217)], portes=3, places=4, reservoir=53,
   remarques="Jumelle de la Dodge Daytona ; " + IND)

md = SaisieMoteurs(FAMILLES, "Dodge", motoriste)
LD = []
md(LD, "Model 30", "Model 30", "1", "1914-11", "1922-12", [v("3.5 L4 35", "DODGE-L4-3.5", 190)], portes=4, places=5, reservoir=50,
   remarques="Première Dodge Brothers, caisse entièrement en acier (dès 1916) ; " + IND)
md(LD, "Coronet", "1949", "1", "1949-01", "1959-12", [v("3.8 L6 104", "FLATHEAD6-3.8", 258, fin="1954-12"), v("Red Ram 3.9 V8 142", "DODGE-HEMI-3.9", 295, "1953-01")],
   portes=4, places=6, reservoir=64, remarques=IND)
md(LD, "Lancer", "1961", "1", "1961-01", "1962-12", [v("2.8 L6 102", "SLANT6-2.8", 210), v("3.7 L6 147", "SLANT6-3.7", 292)], portes=4, places=6, reservoir=49,
   remarques="Jumelle de la Plymouth Valiant ; " + IND)
md(LD, "Monaco", "C-body", "1", "1965-01", "1977-12", [v("6.3 V8 335", "B-6.3", 576, fin="1971-12"), v("7.2 V8 380", "RB-7.2", 651, "1966-01", "1971-12"),
   v("6.6 V8 202", "B-6.6", 441, "1972-01")], portes=4, places=6, reservoir=87, remarques=IND)
md(LD, "D-series", "1961", "1", "1961-01", "1971-12", [v("3.7 L6 142", "SLANT6-3.7", 292), v("5.2 V8 213", "LA-5.2", 400, "1967-01")],
   portes=2, places=3, reservoir=76, remarques="Pick-up D100 / D200, Power Wagon W ; " + IND)
md(LD, "Ram", "D-series 1972", "1", "1972-01", "1993-12",
   [v("3.7 L6 96", "SLANT6-3.7", 230, fin="1987-12"), v("5.2 V8 147", "LA-5.2", 339), v("5.9 V8 172", "LA-5.9", 380),
    v("5.9 TD L6 162", "CUMMINS-6BT-5.9", 542, "1989-01")], portes=2, places=3, reservoir=83, remarques="Appellation Ram dès 1981 ; " + IND)
md(LD, "Ramcharger", "AW100", "1", "1974-01", "1993-12", [v("5.2 V8 147", "LA-5.2", 339), v("5.9 V8 172", "LA-5.9", 380)], portes=2, places=5, reservoir=132,
   remarques=IND)
md(LD, "Caravan", "S", "1", "1983-11", "1990-12",
   [v("2.2 96", "K-2.2", 162), v("2.6 106", "MITSU-2.6", 185, fin="1987-12"), v("2.5 101", "K-2.5", 183, "1987-01"), v("3.0 V6 143", "MITSU-3.0", 231, "1987-01"),
    v("2.5 Turbo 152", "K-2.5T", 231, "1989-01")], portes=4, places=7, reservoir=57, remarques="Premier monospace Chrysler, jumeau du Plymouth Voyager ; " + IND)
md(LD, "600", "E-body", "1", "1983-01", "1988-12", [v("2.2 95", "K-2.2", 160), v("2.6 101", "MITSU-2.6", 190, fin="1985-12"), v("2.2 Turbo 148", "K-2.2T", 217, "1984-01")],
   portes=4, places=5, reservoir=53, remarques=IND)
md(LD, "Lancer", "H-body", "1", "1985-01", "1989-12", [v("2.2 97", "K-2.2", 163), v("2.5 101", "K-2.5", 183, "1986-01"), v("2.2 Turbo 148", "K-2.2T", 217)],
   portes=5, places=5, reservoir=53, remarques=IND)
md(LD, "Diplomat", "M-body", "1", "1977-01", "1989-12", [v("3.7 L6 91", "SLANT6-3.7", 230, fin="1983-12"), v("5.2 V8 142", "LA-5.2", 359)],
   portes=4, places=6, reservoir=68, remarques="Voiture de police répandue ; " + IND)
md(LD, "Mirada", "J-body", "1", "1980-01", "1983-12", [v("3.7 L6 91", "SLANT6-3.7", 230), v("5.2 V8 132", "LA-5.2", 332)], portes=2, places=5, reservoir=68,
   remarques=IND)
for _l, _mq in ((LC, "Chrysler"), (LD, "Dodge")):  # boîtes réelles là où la règle générale se trompe
    for _d in _l:
        if _d["modele"] in ("D-series", "Ram", "Ramcharger"):
            _d["boites"] = ([(_mq, "BVM 5 rapports"), (_mq, "BVA 4 rapports")] if "TD" in _d["variante"]
                            else [(_mq, "BVM 4 rapports"), (_mq, "BVA 3 rapports")])
        elif _d["generation"] in ("K-body", "E-body", "H-body", "G-body", "S"):
            _d["boites"] = [(_mq, "BVM 5 rapports"), (_mq, "BVA 3 rapports")]

DETAIL = {"Chrysler": LC, "Dodge": LD}
MOTEURS = {}
for _m, _l, _n in ((mc, LC, "Chrysler"), (md, LD, "Dodge")):
    _M = Motorisations(_n, FAMILLES, _m.table, _m.eres, prefixes=())
    _M.lier(_l)
    for _k, _x in _M.moteurs().items():
        _deja = {m["code_moteur"] for m in MOTEURS.get(_k, [])}
        MOTEURS.setdefault(_k, []).extend(m for m in _x if m["code_moteur"] not in _deja)
