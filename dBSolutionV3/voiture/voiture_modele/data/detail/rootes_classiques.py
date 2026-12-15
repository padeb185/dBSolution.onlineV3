"""Groupe Rootes (1945-1981) : Hillman (Minx, Super Minx, Imp, Hunter, Avenger), Sunbeam (Sunbeam-Talbot 90, Rapier, Alpine,
Tiger, Stiletto), Singer (Gazelle, Vogue, Chamois) et Humber d'après 1945 (Hawk, Super Snipe Series, Sceptre, Imperial).
Moteurs Imp et 1725 repris de ginetta.py, Avenger 1.3 / 1.6 de talbot.py (motoriste Chrysler UK), V8 Ford 289 de de_tomaso.py ;
autres moteurs Rootes ajoutés. Puissances en ch (bhp × 1,014). Couples, réservoirs et freins indicatifs, à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from . import ginetta as gi
from . import talbot as tb
from . import de_tomaso as dt

E_, C = "ESS", "CHAINE"


def r(l, n, rpm, nmrpm, q, d=C, h="20W50"):
    return f("ATM", E_, l, d, n, rpm, nmrpm, h, q, 5000)


def v(nom, fam, nm, debut=None, fin=None):
    sp = {k: x for k, x in (("debut", debut), ("fin", fin)) if x}
    return (nom, fam, nm, sp) if sp else (nom, fam, nm)


FAMILLES = {
    "ROOTES-SV-1.2": r(1.2, 4, 4100, 2200, 3.5, "NC", "SAE30"), "ROOTES-SV-1.3": r(1.3, 4, 4100, 2200, 3.5, "NC", "SAE30"),
    "ROOTES-OHV-1.4": r(1.4, 4, 4600, 2600, 4.0), "ROOTES-OHV-1.5": r(1.5, 4, 4800, 2800, 4.0), "ROOTES-OHV-1.6": r(1.6, 4, 5000, 3000, 4.0),
    "ROOTES-1.7": gi.FAMILLES["ROOTES-1.7"], "IMP-0.9": gi.FAMILLES["IMP-0.9"],
    "ROOTES-AV-1.25": r(1.25, 4, 5000, 3000, 3.5), "ROOTES-AV-1.5": r(1.5, 4, 5000, 3000, 3.5),
    "ROOTES-1.3": tb.FAMILLES["ROOTES-1.3"], "ROOTES-1.6": tb.FAMILLES["ROOTES-1.6"],
    "ROOTES-L4-2.3": r(2.3, 4, 4400, 2400, 5.0), "HUMBER-SV-1.9": r(1.9, 4, 3800, 2000, 4.5, "NC", "SAE30"),
    "HUMBER-L6-2.7": r(2.7, 6, 4800, 2000, 6.0), "HUMBER-L6-3.0": r(3.0, 6, 5000, 2600, 6.0),
    "FORD-260-4.3": f("ATM", E_, 4.3, C, 8, 4400, 2400, "10W40", 4.7, 5000, a="V"), "FORD-289-4.7": dt.FAMILLES["FORD-289-4.7"],
}


def motoriste(fam):
    if fam in ("ROOTES-1.3", "ROOTES-1.6"):
        return tb.motoriste(fam)
    return "Ford" if fam.startswith("FORD") else "Rootes"


IND = "couple, réservoir et freins indicatifs, à vérifier"
ARROW_15_17 = [v("1.5 57", "ROOTES-OHV-1.5", 108), v("1.7 73", "ROOTES-1.7", 126)]

# ================================================================ Hillman
mh = SaisieMoteurs(FAMILLES, "Hillman", motoriste)
LH = []
mh(LH, "Minx", "Mk I-VIII", "1", "1945-10", "1956-12",
   [v("1.2 35", "ROOTES-SV-1.2", 75, fin="1949-09"), v("1.3 38", "ROOTES-SV-1.3", 78, "1949-10", "1954-12"), v("1.4 43", "ROOTES-OHV-1.4", 90, "1954-10")],
   portes=4, places=4, reservoir=36, remarques="Minx d'après-guerre, soupapes latérales puis culbutées (Mk VIII) ; " + IND)
mh(LH, "Minx", "Series I-VI", "1", "1956-05", "1967-12",
   [v("1.4 52", "ROOTES-OHV-1.4", 98, fin="1958-08"), v("1.5 54", "ROOTES-OHV-1.5", 106, "1958-09", "1963-08"), v("1.6 59", "ROOTES-OHV-1.6", 117, "1963-09")],
   portes=4, places=5, reservoir=45, remarques="Gamme « Audax » ; " + IND)
mh(LH, "Super Minx", "Super Minx", "1", "1961-10", "1967-12", [v("1.6 63", "ROOTES-OHV-1.6", 122, fin="1965-09"), v("1.7 66", "ROOTES-1.7", 125, "1965-10")],
   portes=4, places=5, reservoir=48, remarques=IND)
mh(LH, "Imp", "Imp", "1", "1963-05", "1976-03", [v("0.9 40", "IMP-0.9", 70), v("Sport 0.9 52", "IMP-0.9", 71, "1966-10")], portes=2, places=4, reservoir=27,
   remarques="Moteur arrière en aluminium (Coventry Climax), usine de Linwood ; Husky (break) et Californian (coupé) ; " + IND)
mh(LH, "Hunter", "Arrow", "1", "1966-10", "1979-03",
   ARROW_15_17 + [v("GT 1.7 80", "ROOTES-1.7", 129, "1969-01", "1976-12"), v("GLS 1.7 95", "ROOTES-1.7", 144, "1972-01", "1976-12")],
   portes=4, places=5, reservoir=45, remarques="Gamme « Arrow » ; Minx (1967-1970) et break ; base de la Paykan iranienne ; " + IND)
mh(LH, "Avenger", "Avenger", "1", "1970-02", "1981-12",
   [v("1.25 54", "ROOTES-AV-1.25", 90, fin="1973-08"), v("1.5 64", "ROOTES-AV-1.5", 106, fin="1973-08"), v("Tiger 1.5 94", "ROOTES-AV-1.5", 119, "1972-03", "1973-08"),
    v("1.3 60", "ROOTES-1.3", 99, "1973-09"), v("1.6 70", "ROOTES-1.6", 116, "1973-09")], portes=4, places=5, reservoir=41,
   remarques="Vendue sous la marque Chrysler à partir de 1976, puis Talbot ; Plymouth Cricket aux États-Unis ; " + IND)

# ================================================================ Sunbeam
ms = SaisieMoteurs(FAMILLES, "Sunbeam", motoriste)
LS = []
ms(LS, "Sunbeam-Talbot 90", "90", "1", "1948-07", "1957-09",
   [v("2.3 65", "ROOTES-L4-2.3", 153, fin="1950-08"), v("Mk II 2.3 71", "ROOTES-L4-2.3", 160, "1950-09", "1952-12"), v("Mk IIa / III 2.3 81", "ROOTES-L4-2.3", 167, "1953-01")],
   portes=4, places=5, reservoir=45, remarques="Berline et cabriolet ; Sunbeam Mk III dès 1954 ; " + IND)
ms(LS, "Rapier", "Series I-V", "1", "1955-10", "1967-06",
   [v("1.4 64", "ROOTES-OHV-1.4", 100, fin="1958-02"), v("1.5 74", "ROOTES-OHV-1.5", 112, "1958-02", "1961-04"), v("1.6 79", "ROOTES-OHV-1.6", 124, "1961-04", "1965-09"),
    v("1.7 86", "ROOTES-1.7", 138, "1965-10")], portes=2, places=4, reservoir=45, remarques="Coupé et cabriolet sur base Minx ; " + IND)
ms(LS, "Rapier", "Fastback", "1", "1967-10", "1976-12",
   [v("1.7 80", "ROOTES-1.7", 132, fin="1969-12"), v("1.7 89", "ROOTES-1.7", 138, "1970-01"), v("H120 1.7 107", "ROOTES-1.7", 151, "1969-01")],
   portes=2, places=4, reservoir=45, remarques="Coupé fastback « Arrow » ; Alpine fastback en version simplifiée ; " + IND)
ms(LS, "Alpine", "Series I-V", "1", "1959-07", "1968-01",
   [v("1.5 79", "ROOTES-OHV-1.5", 120, fin="1960-10"), v("Series II 1.6 81", "ROOTES-OHV-1.6", 128, "1960-10", "1963-02"),
    v("Series III / IV 1.6 83", "ROOTES-OHV-1.6", 130, "1963-03", "1965-08"), v("Series V 1.7 93", "ROOTES-1.7", 141, "1965-09")],
   portes=2, places=2, reservoir=41, remarques="Roadster ; " + IND)
ms(LS, "Tiger", "Tiger", "1", "1964-06", "1967-06", [v("4.3 V8 166", "FORD-260-4.3", 351, fin="1966-12"), v("Mk II 4.7 V8 203", "FORD-289-4.7", 382, "1967-01")],
   portes=2, places=2, reservoir=51, remarques="Alpine à V8 Ford, mise au point par Carroll Shelby, assemblée par Jensen ; " + IND)
ms(LS, "Stiletto", "Imp", "1", "1967-10", "1972-12", [v("0.9 52", "IMP-0.9", 71)], portes=2, places=4, reservoir=27, remarques="Coupé sur base Imp ; " + IND)
for _d in LS:
    if _d["modele"] == "Tiger":
        _d["boites"] = [("Sunbeam", "BVM 4 rapports")]

# ================================================================ Singer
mi = SaisieMoteurs(FAMILLES, "Singer", motoriste)
LI = []
mi(LI, "Gazelle", "Series I-VI", "1", "1956-10", "1967-12",
   [v("1.5 50", "ROOTES-OHV-1.5", 106, fin="1961-08"), v("1.6 54", "ROOTES-OHV-1.6", 117, "1961-09", "1965-08"), v("1.7 66", "ROOTES-1.7", 125, "1965-09")],
   portes=4, places=5, reservoir=45, remarques="Minx de finition supérieure ; " + IND)
mi(LI, "Vogue", "Series I-IV", "1", "1961-07", "1966-12", [v("1.6 63", "ROOTES-OHV-1.6", 122, fin="1965-08"), v("1.7 86", "ROOTES-1.7", 130, "1965-09")],
   portes=4, places=5, reservoir=48, remarques="Super Minx de finition supérieure ; " + IND)
mi(LI, "Chamois", "Imp", "1", "1964-10", "1970-12", [v("0.9 40", "IMP-0.9", 70), v("Sport 0.9 52", "IMP-0.9", 71, "1966-10")],
   portes=2, places=4, reservoir=27, remarques="Imp de finition supérieure ; " + IND)
mi(LI, "Gazelle / Vogue", "Arrow", "1", "1966-10", "1970-04", ARROW_15_17, portes=4, places=5, reservoir=45, remarques="Dernières Singer ; " + IND)

# ================================================================ Humber
mu = SaisieMoteurs(FAMILLES, "Humber", motoriste)
LU = []
mu(LU, "Hawk", "Mk I-VI", "1", "1945-08", "1957-05", [v("1.9 57", "HUMBER-SV-1.9", 130, fin="1954-06"), v("Mk VI 2.3 71", "ROOTES-L4-2.3", 165, "1954-07")],
   portes=4, places=5, reservoir=50, remarques=IND)
mu(LU, "Hawk", "Series I-IV", "1", "1957-05", "1967-12", [v("2.3 79", "ROOTES-L4-2.3", 163)], portes=4, places=6, reservoir=59, remarques="Berline et break ; " + IND)
mu(LU, "Super Snipe", "Series I-V", "1", "1958-10", "1967-12",
   [v("2.7 L6 107", "HUMBER-L6-2.7", 186, fin="1959-09"), v("3.0 L6 123", "HUMBER-L6-3.0", 219, "1959-10", "1964-09"), v("3.0 L6 130", "HUMBER-L6-3.0", 225, "1964-10")],
   portes=4, places=6, reservoir=59, remarques="Limousine Imperial en finition haute ; " + IND)
mu(LU, "Imperial", "Series V", "1", "1964-10", "1967-12", [v("3.0 L6 130", "HUMBER-L6-3.0", 225)], portes=4, places=6, reservoir=59,
   remarques="Boîte automatique Borg-Warner de série ; " + IND)
mu(LU, "Sceptre", "Mk I-II", "1", "1963-01", "1967-12", [v("1.6 82", "ROOTES-OHV-1.6", 125, fin="1965-08"), v("1.7 87", "ROOTES-1.7", 134, "1965-09")],
   portes=4, places=5, reservoir=48, remarques="Super Minx de luxe ; " + IND)
mu(LU, "Sceptre", "Mk III", "1", "1967-09", "1976-12", [v("1.7 80", "ROOTES-1.7", 132)], portes=4, places=5, reservoir=45, remarques="Gamme « Arrow » ; " + IND)
for _d in LU:
    if _d["modele"] == "Imperial":
        _d["boites"] = [("Humber", "BVA 3 rapports")]

DETAIL = {"Hillman": LH, "Sunbeam": LS, "Singer": LI, "Humber": LU}
MOTEURS = {}
for _m, _l, _n in ((mh, LH, "Hillman"), (ms, LS, "Sunbeam"), (mi, LI, "Singer"), (mu, LU, "Humber")):
    _M = Motorisations(_n, FAMILLES, _m.table, _m.eres, prefixes=())
    _M.lier(_l)
    for _k, _x in _M.moteurs().items():
        _deja = {m["code_moteur"] for m in MOTEURS.get(_k, [])}
        MOTEURS.setdefault(_k, []).extend(m for m in _x if m["code_moteur"] not in _deja)
