"""Pays de l'Est et Espagne (1951-1990) : ZAZ (965, 966 / 968, Tavria), Zastava (600 / 750, 1300 / 1500, 101), Yugo (45 / 55 / 65,
Florida), Polski Fiat (125p, 126p), FSO (Warszawa, Syrena, Polonez), Aro (24), Pegaso (Z-102).
Moteurs Fiat repris de fiat.py et fiat_classiques.py, moteur GAZ M20 de gaz.py ; moteurs propres ajoutés.
Puissances en ch DIN ; couples, réservoirs et freins indicatifs, à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from . import fiat as fi
from . import fiat_classiques as fc
from . import gaz as gz

E_, D = "ESS", "DSL"
C, B = "CHAINE", "COURROIE"


def a(l, n, rpm, nmrpm, q, d=C, c=E_, h="20W50", arch="L", t="ATM"):
    return f(t, c, l, d, n, rpm, nmrpm, h, q, 5000, a=arch)


def v(nom, fam, nm, debut=None, fin=None):
    sp = {k: x for k, x in (("debut", debut), ("fin", fin)) if x}
    return (nom, fam, nm, sp) if sp else (nom, fam, nm)


FAMILLES = {
    "ZAZ-V4-0.75": a(0.75, 4, 4000, 2500, 3.0, "NC", arch="V"), "ZAZ-V4-0.9": a(0.9, 4, 4200, 2600, 3.0, "NC", arch="V"),
    "ZAZ-V4-1.2": a(1.2, 4, 4400, 3000, 3.5, "NC", arch="V"), "MEMZ-245-1.1": a(1.1, 4, 5500, 3500, 3.4, B),
    **{k: fc.FAMILLES[k] for k in ("FIAT-100-L4-0.6", "FIAT-100D-L4-0.77", "FIAT-116-L4-1.3", "FIAT-116-L4-1.5", "FTC-2.0")},
    **{k: fi.FAMILLES[k] for k in ("F2-0.6", "F100-0.9", "F128-1.1", "F128-1.3")},
    "GAZ-M20-2.1": gz.FAMILLES["GAZ-M20-2.1"], "FSO-S21-2.1": a(2.1, 4, 4000, 2400, 5.0),
    "FSO-1.5": a(1.5, 4, 5200, 3300, 4.0), "FSO-1.6": a(1.6, 4, 5200, 3300, 4.0),
    "SYRENA-2T-0.75": a(0.75, 2, 3600, 2400, 0.0, "NC", h="SAE30"), "SYRENA-2T-0.84": a(0.84, 3, 4300, 2750, 0.0, "NC", h="SAE30"),
    "ARO-L25-2.5": a(2.5, 4, 4200, 2500, 5.5), "ARO-D-3.1": a(3.1, 4, 3200, 2000, 6.5, c=D),
    "PEGASO-V8-2.5": a(2.5, 8, 6300, 4500, 8.0, arch="V"), "PEGASO-V8-2.8": a(2.8, 8, 6300, 4500, 8.0, arch="V"),
    "PEGASO-V8-3.2": a(3.2, 8, 6300, 4500, 8.0, arch="V"),
}


def motoriste(fam):
    if fam.startswith(("FIAT", "F2", "F100", "F128", "FTC")):
        return "Fiat"
    if fam.startswith("GAZ"):
        return "GAZ"
    for p, m in (("ZAZ", "ZAZ"), ("MEMZ", "ZAZ"), ("FSO", "FSO"), ("SYRENA", "FSO"), ("ARO", "Aro"), ("PEGASO", "Pegaso")):
        if fam.startswith(p):
            return m
    return "Fiat"


IND = "couple, réservoir et freins indicatifs, à vérifier"
LIGNES = {}


def marque(nom):
    LIGNES[nom] = (SaisieMoteurs(FAMILLES, nom, motoriste), [])
    return LIGNES[nom]


mz, LZ = marque("ZAZ")
mz(LZ, "Zaporojets 965", "965", "1", "1960-11", "1969-12", [v("0.75 23", "ZAZ-V4-0.75", 44, fin="1962-12"), v("965A 0.9 30", "ZAZ-V4-0.9", 52, "1962-01")],
   portes=2, places=4, reservoir=30, remarques="« Gorbatyi » (le bossu), V4 refroidi par air à l'arrière ; " + IND)
mz(LZ, "Zaporojets 966 / 968", "966", "1", "1966-11", "1994-12", [v("966 0.9 30", "ZAZ-V4-0.9", 52, fin="1971-12"), v("968 1.2 41", "ZAZ-V4-1.2", 76, "1971-01")],
   portes=2, places=4, reservoir=40, remarques="« Ushastyi » (aux grandes oreilles), prises d'air latérales ; " + IND)
mz(LZ, "Tavria", "1102", "1", "1987-11", "1997-12", [v("1.1 53", "MEMZ-245-1.1", 82)], portes=3, places=5, reservoir=39, remarques="Traction avant ; " + IND)

ms, LS = marque("Zastava")
ms(LS, "600 / 750", "100", "1", "1955-01", "1985-12", [v("600 0.6 22", "FIAT-100-L4-0.6", 40, fin="1962-12"), v("750 0.8 25", "FIAT-100D-L4-0.77", 47, "1962-01")],
   portes=2, places=4, reservoir=27, remarques="Fiat 600 sous licence, « Fića » ; " + IND)
ms(LS, "1300 / 1500", "116", "1", "1961-01", "1979-12", [v("1300 1.3 60", "FIAT-116-L4-1.3", 92), v("1500 1.5 72", "FIAT-116-L4-1.5", 113, "1964-01")],
   portes=4, places=5, reservoir=45, remarques="Fiat 1300 / 1500 sous licence ; " + IND)
ms(LS, "101 / Skala", "101", "1", "1971-10", "2008-11", [v("1.1 55", "F128-1.1", 78), v("1.3 65", "F128-1.3", 98, "1979-01")],
   portes=5, places=5, reservoir=38, remarques="Fiat 128 à hayon, « Stojadin » ; " + IND)

my, LY = marque("Yugo")
my(LY, "45 / 55 / 65", "Koral", "1", "1980-11", "2008-11", [v("45 0.9 45", "F100-0.9", 63), v("55 1.1 55", "F128-1.1", 80, "1981-01"), v("65 1.3 65", "F128-1.3", 98, "1985-01")],
   portes=3, places=5, reservoir=32, remarques="Zastava Koral, Yugo GV aux États-Unis (1985-1992) ; " + IND)
my(LY, "Florida", "Florida", "1", "1988-01", "2008-11", [v("1.1 60", "F128-1.1", 85), v("1.3 65", "F128-1.3", 98)], portes=5, places=5, reservoir=50,
   remarques="Zastava Florida (Sana en Grande-Bretagne) ; " + IND)

mp, LP = marque("Polski Fiat")
mp(LP, "125p", "125p", "1", "1967-11", "1991-06", [v("1.3 60", "FIAT-116-L4-1.3", 93), v("1.5 70", "FIAT-116-L4-1.5", 113)], portes=4, places=5, reservoir=45,
   remarques="Caisse de Fiat 125 et mécanique de Fiat 1300 / 1500 ; FSO 125p à partir de 1983 ; " + IND)
mp(LP, "126p", "126p", "1", "1973-06", "2000-09", [v("0.6 23", "F2-0.6", 39, fin="1977-12"), v("650 0.65 24", "F2-0.6", 42, "1977-01")],
   portes=2, places=4, reservoir=21, remarques="« Maluch », produite par FSM ; " + IND)

mf, LF = marque("FSO")
mf(LF, "Warszawa", "M20", "1", "1951-11", "1973-03", [v("2.1 50", "GAZ-M20-2.1", 127, fin="1964-12"), v("223 / 224 2.1 70", "FSO-S21-2.1", 147, "1964-01")],
   portes=4, places=5, reservoir=55, remarques="GAZ Pobeda sous licence ; moteur S-21 culbuté dès 1964 ; " + IND)
mf(LF, "Syrena", "Syrena", "1", "1957-03", "1983-06", [v("0.75 27", "SYRENA-2T-0.75", 54, fin="1966-12"), v("104 0.84 40", "SYRENA-2T-0.84", 69, "1966-01")],
   portes=2, places=4, reservoir=31, remarques="Deux temps, FSO puis FSM ; " + IND)
mf(LF, "Polonez", "Polonez", "1", "1978-05", "1991-12", [v("1.5 75", "FSO-1.5", 113), v("1.6 87", "FSO-1.6", 125, "1979-01"), v("2000 2.0 112", "FTC-2.0", 165, "1979-01", "1983-12")],
   portes=5, places=5, reservoir=45, remarques="Caisse Giugiaro sur base 125p ; " + IND)

mr, LR = marque("Aro")
mr(LR, "24", "24", "1", "1972-01", "2006-12", [v("2.5 83", "ARO-L25-2.5", 172), v("3.1 D 68", "ARO-D-3.1", 180, "1977-01")],
   portes=3, places=5, reservoir=95, remarques="Tout-terrain roumain (Câmpulung) ; Portaro en Portugal ; " + IND)

mg, LG = marque("Pegaso")
mg(LG, "Z-102", "Z-102", "1", "1951-10", "1958-12",
   [v("2.5 V8 140", "PEGASO-V8-2.5", 190), v("2.8 V8 170", "PEGASO-V8-2.8", 225, "1953-01"), v("3.2 V8 195", "PEGASO-V8-3.2", 260, "1954-01")],
   portes=2, places=2, reservoir=110, remarques="V8 à double arbre en aluminium (Wifredo Ricart, ENASA), 84 ex. ; " + IND)
for _d in LG:
    _d["boites"] = [("Pegaso", "BVM 5 rapports")]

DETAIL = {nom: l for nom, (_m, l) in LIGNES.items()}
MOTEURS = {}
for _n, (_m, _l) in LIGNES.items():
    _M = Motorisations(_n, FAMILLES, _m.table, _m.eres, prefixes=())
    _M.lier(_l)
    for _k, _x in _M.moteurs().items():
        _deja = {m["code_moteur"] for m in MOTEURS.get(_k, [])}
        MOTEURS.setdefault(_k, []).extend(m for m in _x if m["code_moteur"] not in _deja)
