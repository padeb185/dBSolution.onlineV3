"""Nissan (Datsun) et Honda d'avant 1990 absentes de nissan.py, nissan_complement.py, honda.py et honda_complement.py.
Nissan (vendues sous la marque Datsun en Europe jusqu'en 1982-1984) : Cherry E10 à N12, Sunny B10 / B210 / B11 / B12,
Bluebird 610 / 810 / 910, Laurel C31 / C32, Stanza T11, Prairie M10, Patrol 160.
Honda : N360 / N600, Civic (SB1, SR, AG, ED), CRX AS, Accord (SJ, SY, CA), Prelude (SN, AB, BA), City AA, Integra AV.
Moteurs A12 / A14 / L / CA18DE repris de nissan_complement.py, D14 / D15 / D16 de honda.py, EV de rover.py ; moteurs anciens
ajoutés. Puissances DIN européennes en ch ; couples, réservoirs et freins indicatifs, à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from . import nissan_complement as nc
from . import honda as ho
from . import rover as ro

E_, D = "ESS", "DSL"
C, B = "CHAINE", "COURROIE"


def a(l, rpm, nmrpm, q, d=C, c=E_, n=4, t="ATM"):
    return f(t, c, l, d, n, rpm, nmrpm, "15W40", q, 10000)


def v(nom, fam, nm, debut=None, fin=None):
    sp = {k: x for k, x in (("debut", debut), ("fin", fin)) if x}
    return (nom, fam, nm, sp) if sp else (nom, fam, nm)


FAMILLES = {
    # Nissan
    "A10": a(1.0, 6000, 3600, 3.0), "A12": nc.FAMILLES["A12"], "A14": nc.FAMILLES["A14"],
    "E10": a(1.0, 6000, 3600, 3.0, B), "E13": a(1.3, 6000, 3600, 3.2, B), "E15": a(1.5, 5600, 3600, 3.2, B),
    "E15ET": a(1.5, 5600, 3200, 3.5, B, t="TURBO"), "E16": a(1.6, 6000, 3200, 3.2, B), "CD17": a(1.7, 4800, 2800, 4.0, B, D),
    "CA16S": a(1.6, 5600, 3600, 3.6, B), "CA18S": a(1.8, 5600, 3600, 3.6, B), "CA16DE": a(1.6, 6600, 5200, 3.6, B),
    "CA18DE": nc.FAMILLES["CA18DE"], "L16": nc.FAMILLES["L16"], "L24": nc.FAMILLES["L24"], "L28": nc.FAMILLES["L28"],
    "L18": a(1.8, 6000, 3600, 4.0), "Z18": a(1.8, 5600, 3600, 4.0), "Z20": a(2.0, 5600, 3600, 4.0),
    "LD20": a(2.0, 4600, 2400, 4.5, c=D), "LD28": a(2.8, 4600, 2400, 5.5, c=D, n=6),
    "SD33": a(3.3, 3600, 1800, 7.0, c=D, n=6), "SD33T": a(3.3, 3600, 2000, 7.0, c=D, n=6, t="TURBO"),
    # Honda
    "HONDA-N-0.35": a(0.35, 8500, 5500, 2.0, n=2), "HONDA-N-0.6": a(0.6, 6000, 4000, 2.5, n=2),
    "HONDA-EB-1.2": a(1.2, 5500, 3000, 3.0, B), "HONDA-ED-1.5": a(1.5, 5500, 3000, 3.5, B), "HONDA-EJ-1.3": a(1.3, 5500, 3500, 3.5, B),
    "HONDA-EM-1.5": a(1.5, 5500, 3500, 3.5, B), "HONDA-EV-1.3": ro.FAMILLES["HONDA-EV-1.3"], "HONDA-EW-1.5": a(1.5, 6000, 3500, 3.5, B),
    "HONDA-ZC-1.6": a(1.6, 6500, 5500, 3.5, B), "HONDA-EF-1.6": a(1.6, 5300, 3500, 3.5, B), "HONDA-ES-1.8": a(1.8, 5800, 3500, 3.8, B),
    "HONDA-ET-1.8": a(1.8, 5800, 4000, 3.8, B), "HONDA-A20-2.0": a(2.0, 5500, 3500, 4.0, B), "HONDA-B20A-2.0": a(2.0, 6000, 5000, 4.0, B),
    "HONDA-ER-1.2": a(1.2, 5000, 3000, 3.0, B),
    **{k: ho.FAMILLES[k] for k in ("D14", "D15", "D16")},
}
IND = "versions européennes ; couple, réservoir et freins indicatifs, à vérifier"
DAT = "vendue sous la marque Datsun en Europe ; "

# ================================================================ Nissan
mn = SaisieMoteurs(FAMILLES, "Nissan", lambda fam: "Nissan")
LN = []
mn(LN, "Cherry", "E10", "1", "1970-09", "1974-09", [v("1.0 45", "A10", 75), v("X1 1.2 69", "A12", 92, "1971-09")], portes=2, places=4, reservoir=36,
   remarques="Première traction avant Nissan ; " + DAT + IND)
mn(LN, "Cherry", "F10", "1", "1974-09", "1978-12", [v("1.0 45", "A10", 75), v("1.2 52", "A12", 89)], portes=2, places=4, reservoir=40, remarques=DAT + IND)
mn(LN, "Cherry", "N10", "1", "1978-10", "1982-09", [v("1.0 45", "A10", 75), v("1.2 52", "A12", 89), v("1.4 63", "A14", 104)],
   portes=3, places=5, reservoir=40, remarques=DAT + IND)
mn(LN, "Cherry", "N12", "1", "1982-04", "1986-12",
   [v("1.0 50", "E10", 75), v("1.3 60", "E13", 99), v("1.5 75", "E15", 115), v("Turbo 1.5 114", "E15ET", 159, "1983-01"), v("1.7 D 54", "CD17", 102, "1983-01")],
   portes=3, places=5, reservoir=50, remarques="Assemblée aussi en Italie (Alfa Romeo Arna) ; " + IND)
mn(LN, "Sunny", "B10", "1", "1966-04", "1970-01", [v("1.0 56", "A10", 76)], portes=2, places=5, reservoir=36, remarques=DAT + IND)
mn(LN, "Sunny", "B210", "1", "1973-05", "1978-01", [v("1.2 52", "A12", 89), v("1.4 63", "A14", 104)], portes=2, places=5, reservoir=40, remarques=DAT + IND)
mn(LN, "Sunny", "B11", "1", "1981-10", "1986-09", [v("1.3 60", "E13", 99), v("1.5 75", "E15", 115), v("1.7 D 54", "CD17", 102, "1983-01")],
   portes=4, places=5, reservoir=50, remarques="Première Sunny à traction avant ; " + IND)
mn(LN, "Sunny", "B12", "1", "1986-09", "1991-01",
   [v("1.3 60", "E13", 99), v("1.6 84", "E16", 127), v("GTi 1.6 16V 124", "CA16DE", 137, "1987-01"), v("1.7 D 54", "CD17", 102)],
   portes=4, places=5, reservoir=50, remarques="Coupé ZX, break et 4 × 4 ; " + IND)
mn(LN, "Bluebird", "610", "1", "1971-08", "1976-07", [v("1.6 88", "L16", 132), v("1.8 105", "L18", 152, "1972-01")], portes=4, places=5, reservoir=50,
   remarques=DAT + IND)
mn(LN, "Bluebird", "810", "1", "1976-07", "1979-11", [v("1.6 81", "L16", 125), v("1.8 90", "L18", 140)], portes=4, places=5, reservoir=60, remarques=DAT + IND)
mn(LN, "Bluebird", "910", "1", "1979-11", "1986-12", [v("1.8 88", "Z18", 141), v("2.0 98", "Z20", 160), v("2.0 D 60", "LD20", 123, "1982-01")],
   portes=4, places=5, reservoir=60, remarques=DAT + IND)
mn(LN, "Laurel", "C31", "1", "1980-11", "1984-10", [v("2.4 L6 115", "L24", 186), v("2.8 D L6 70", "LD28", 160)], portes=4, places=5, reservoir=65,
   remarques=DAT + IND)
mn(LN, "Laurel", "C32", "1", "1984-10", "1989-12", [v("2.4 L6 120", "L24", 190), v("2.8 D L6 82", "LD28", 165)], portes=4, places=5, reservoir=65, remarques=IND)
mn(LN, "Stanza", "T11", "1", "1981-06", "1986-12", [v("1.6 81", "CA16S", 125), v("1.8 88", "CA18S", 140)], portes=5, places=5, reservoir=60, remarques=IND)
mn(LN, "Prairie", "M10", "1", "1982-09", "1988-09", [v("1.5 75", "E15", 115), v("1.8 90", "CA18S", 145, "1985-01")], portes=5, places=7, reservoir=50,
   remarques="Monospace à portes coulissantes sans montant central ; " + IND)
mn(LN, "Patrol", "160", "1", "1980-06", "1989-12", [v("2.8 L6 120", "L28", 210), v("3.3 D L6 95", "SD33", 210), v("3.3 TD L6 110", "SD33T", 245, "1983-01")],
   portes=3, places=5, reservoir=95, remarques="Patrol MQ / MK ; Ebro Patrol en Espagne ; " + IND)

# ================================================================ Honda
mh = SaisieMoteurs(FAMILLES, "Honda", lambda fam: "Honda")
LH = []
mh(LH, "N360 / N600", "N", "1", "1967-03", "1972-12", [v("N360 0.35 31", "HONDA-N-0.35", 30), v("N600 0.6 42", "HONDA-N-0.6", 43, "1968-01")],
   portes=2, places=4, reservoir=26, remarques="Bicylindre refroidi par air ; " + IND)
mh(LH, "Civic", "SB1", "1", "1972-07", "1979-06", [v("1.2 54", "HONDA-EB-1.2", 87), v("CVCC 1.5 70", "HONDA-ED-1.5", 107, "1975-01")],
   portes=3, places=4, reservoir=38, remarques="Moteur CVCC à charge stratifiée ; " + IND)
mh(LH, "Civic", "SR", "1", "1979-07", "1983-09", [v("1.3 60", "HONDA-EJ-1.3", 93), v("1.5 70", "HONDA-EM-1.5", 112)], portes=3, places=5, reservoir=41, remarques=IND)
mh(LH, "Civic", "AG", "1", "1983-09", "1987-09", [v("1.3 71", "HONDA-EV-1.3", 103), v("1.5 85", "HONDA-EW-1.5", 120)], portes=3, places=5, reservoir=45,
   remarques="Berline, Shuttle (break) ; " + IND)
mh(LH, "CRX", "AS", "1", "1983-07", "1987-09", [v("1.5 100", "HONDA-EW-1.5", 125), v("1.6 16V 125", "HONDA-ZC-1.6", 141, "1985-01")],
   portes=2, places=4, reservoir=41, remarques=IND)
mh(LH, "Civic", "ED", "1", "1987-09", "1991-09", [v("1.4 75", "D14", 110), v("1.5 90", "D15", 121), v("1.6 16V 124", "D16", 142)],
   portes=3, places=5, reservoir=45, remarques=IND)
mh(LH, "Accord", "SJ", "1", "1976-05", "1981-09", [v("1.6 80", "HONDA-EF-1.6", 123)], portes=3, places=5, reservoir=50, remarques=IND)
mh(LH, "Accord", "SY", "1", "1981-09", "1985-06", [v("1.6 80", "HONDA-EF-1.6", 123), v("1.8 102", "HONDA-ES-1.8", 148)], portes=4, places=5, reservoir=60, remarques=IND)
mh(LH, "Accord", "CA", "1", "1985-06", "1989-09", [v("2.0 106", "HONDA-A20-2.0", 160), v("2.0i 16V 137", "HONDA-B20A-2.0", 172, "1987-01")],
   portes=4, places=5, reservoir=60, remarques="Aerodeck (break de chasse) ; " + IND)
mh(LH, "Prelude", "SN", "1", "1978-11", "1982-10", [v("1.6 80", "HONDA-EF-1.6", 123)], portes=2, places=4, reservoir=50, remarques=IND)
mh(LH, "Prelude", "AB", "1", "1982-11", "1987-04", [v("1.8 105", "HONDA-ET-1.8", 145), v("2.0i 16V 137", "HONDA-B20A-2.0", 172, "1985-01")],
   portes=2, places=4, reservoir=60, remarques=IND)
mh(LH, "Prelude", "BA", "1", "1987-04", "1991-09", [v("2.0 113", "HONDA-A20-2.0", 160), v("2.0i 16V 150", "HONDA-B20A-2.0", 182)],
   portes=2, places=4, reservoir=60, remarques="Quatre roues directrices (4WS) en option ; " + IND)
mh(LH, "City", "AA", "1", "1981-11", "1986-10", [v("1.2 56", "HONDA-ER-1.2", 88)], portes=3, places=4, reservoir=41, remarques="Vendue sous le nom de Jazz en Europe ; " + IND)
mh(LH, "Integra", "AV", "1", "1985-02", "1989-04", [v("1.5 85", "HONDA-EW-1.5", 120), v("1.6 16V 125", "HONDA-ZC-1.6", 141)],
   portes=5, places=5, reservoir=50, remarques=IND)

DETAIL = {"Nissan": LN, "Honda": LH}
MOTEURS = {}
for _m, _l, _n in ((mn, LN, "Nissan"), (mh, LH, "Honda")):
    _M = Motorisations(_n, FAMILLES, _m.table, _m.eres, prefixes=())
    _M.lier(_l)
    for _k, _x in _M.moteurs().items():
        _deja = {m["code_moteur"] for m in MOTEURS.get(_k, [])}
        MOTEURS.setdefault(_k, []).extend(m for m in _x if m["code_moteur"] not in _deja)
