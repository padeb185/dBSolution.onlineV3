"""Fiat anciens absents de fiat.py et fiat_ancetres.py (1912-1990) : Zero, 520, 514, 522, 518 Ardita, 1500, 500 « Topolino »,
1100 (103), 1400, 1900, 8V, 600, 600 Multipla, 1800 / 2100 / 2300, 1300 / 1500, 850, 124, 124 Sport Spider, 125, Dino, 130, 132,
Argenta, X1/9, Regata, Campagnola, 238, Fiorino (147) et Ducato (280).
Moteurs à double arbre (FTC), 128 (F128), 100 (F100) et Diesel (D / TD) repris de fiat.py ; Diesel Sofim repris de talbot.py.
Puissances DIN (ch) d'après les catalogues et monographies usuels ; couples, réservoirs et freins indicatifs, à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from . import fiat as fi
from . import talbot as tb

E_, D = "ESS", "DSL"
C, B = "CHAINE", "COURROIE"


def a(l, n, rpm, nmrpm, q, km=3000, h="SAE30", d="NC", c=E_, **kw):
    return f("ATM", c, l, d, n, rpm, nmrpm, h, q, km, **kw)


FAMILLES = {
    "FIAT-ZERO-L4-1.8": a(1.8, 4, 2000, 1200, 4.5, 2000),
    "FIAT-520-I6-2.2": a(2.2, 6, 3400, 1800, 6.0, 2000),
    "FIAT-514-L4-1.4": a(1.4, 4, 3400, 2000, 4.0, 2000),
    "FIAT-522-I6-2.5": a(2.5, 6, 3400, 1800, 6.0, 2000),
    "FIAT-518-L4-1.8": a(1.8, 4, 3600, 2200, 4.5),
    "FIAT-518-L4-2.0": a(2.0, 4, 3600, 2200, 4.5),
    "FIAT-108B-I6-1.5": a(1.5, 6, 4400, 2600, 4.5),
    "FIAT-TOPO-L4-0.57": a(0.57, 4, 4000, 2500, 2.5),
    "FIAT-100B-L4-0.57": a(0.57, 4, 4400, 2800, 2.5),
    "FIAT-103-L4-1.1": a(1.1, 4, 4800, 3000, 3.5, 5000, d=C),
    "FIAT-103-L4-1.2": a(1.2, 4, 5000, 3000, 3.5, 5000, d=C),
    "FIAT-1400-L4-1.4": a(1.4, 4, 4400, 3000, 4.0, 5000, d=C),
    "FIAT-1400D-L4-1.9": a(1.9, 4, 3200, 2000, 5.0, 5000, d=C, c=D),
    "FIAT-1900-L4-1.9": a(1.9, 4, 4400, 3000, 4.5, 5000, d=C),
    "FIAT-8V-V8-2.0": a(2.0, 8, 6000, 4600, 6.0, 3000, d=C, a="V"),
    "FIAT-100-L4-0.6": a(0.6, 4, 4600, 2800, 2.75, 5000, d=C),
    "FIAT-100D-L4-0.77": a(0.77, 4, 4800, 3000, 2.75, 5000, d=C),
    "FIAT-100G-L4-0.85": a(0.85, 4, 5000, 3200, 2.75, 5000, d=C),
    "FIAT-112-I6-1.8": a(1.8, 6, 5000, 3000, 6.0, 5000, d=C),
    "FIAT-112-I6-2.1": a(2.1, 6, 5000, 3000, 6.0, 5000, d=C),
    "FIAT-112-I6-2.3": a(2.3, 6, 5300, 3500, 6.0, 5000, d=C),
    "FIAT-116-L4-1.3": a(1.3, 4, 5200, 3200, 4.0, 5000, d=C),
    "FIAT-116-L4-1.5": a(1.5, 4, 5200, 3200, 4.0, 5000, d=C),
    "FIAT-124-L4-1.2": a(1.2, 4, 5600, 3400, 3.75, 5000, d=C),
    "FIAT-124A-L4-1.4": a(1.4, 4, 5400, 3500, 3.75, 5000, d=C),
    "FTC-1.4": fi.FAMILLES["FTC-1.4"], "FTC-1.6": fi.FAMILLES["FTC-1.6"], "FTC-2.0": fi.FAMILLES["FTC-2.0"],
    "FTC-1.8": f("ATM", E_, 1.8, B, 4, 5800, 4000, "15W40", 4.5, 10000),
    "FIAT-DINO-V6-2.0": f("ATM", E_, 2.0, C, 6, 7200, 6000, "20W50", 7.0, 5000, a="V"),
    "FIAT-DINO-V6-2.4": f("ATM", E_, 2.4, C, 6, 6600, 4600, "20W50", 7.0, 5000, a="V"),
    "FIAT-130-V6-2.8": f("ATM", E_, 2.8, B, 6, 5600, 3400, "20W50", 6.0, 10000, a="V"),
    "FIAT-130-V6-3.2": f("ATM", E_, 3.2, B, 6, 5600, 3400, "20W50", 6.0, 10000, a="V"),
    "FIAT-D-2.5": f("ATM", D, 2.5, B, 4, 4200, 2400, "15W40", 6.0, 10000),
    "FIAT-D-1.3": f("ATM", D, 1.3, B, 4, 5000, 2500, "15W40", 4.0, 10000),
    "F100-0.9": fi.FAMILLES["F100-0.9"], "F100-1.05": fi.FAMILLES["F100-1.05"],
    "F128-1.3": fi.FAMILLES["F128-1.3"], "F128-1.5": fi.FAMILLES["F128-1.5"],
    "D-1.7": fi.FAMILLES["D-1.7"], "D-1.9": fi.FAMILLES["D-1.9"], "TD-1.9": fi.FAMILLES["TD-1.9"], "TD-2.5": fi.FAMILLES["TD-2.5"],
    "SOFIM-2.5D": tb.FAMILLES["SOFIM-2.5D"],
}


def motoriste(fam):
    return "Sofim" if fam == "SOFIM-2.5D" else "Fiat"


mg = SaisieMoteurs(FAMILLES, "Fiat", motoriste)
L = []
IND = "modèle ancien : couple, réservoir et freins indicatifs, à vérifier"


def v(nom, fam, nm, debut=None, fin=None):
    sp = {k: x for k, x in (("debut", debut), ("fin", fin)) if x}
    return (nom, fam, nm, sp) if sp else (nom, fam, nm)


# ---------------------------------------------------------------- avant-guerre
mg(L, "Zero", "Zero", "1", "1912-01", "1915-12", [v("1.8 19", "FIAT-ZERO-L4-1.8", 85)], portes=4, places=4, reservoir=45,
   remarques="Tipo Zero, quatre cylindres soupapes latérales 1 846 cm³, environ 2 000 ex. ; " + IND)
mg(L, "520", "520", "1", "1927-01", "1929-12", [v("2.2 46", "FIAT-520-I6-2.2", 125)], portes=4, places=5, reservoir=55,
   remarques="Six cylindres 2 244 cm³ ; première Fiat à conduite à gauche ; " + IND)
mg(L, "514", "514", "1", "1929-01", "1932-12", [v("1.4 28", "FIAT-514-L4-1.4", 75)], portes=4, places=4, reservoir=40,
   remarques="Quatre cylindres soupapes latérales 1 438 cm³, environ 37 000 ex. ; " + IND)
mg(L, "522", "522", "1", "1931-01", "1933-12", [v("2.5 52", "FIAT-522-I6-2.5", 140)], portes=4, places=5, reservoir=60,
   remarques="Six cylindres 2 516 cm³, freins hydrauliques ; " + IND)
mg(L, "518 Ardita", "518", "1", "1933-01", "1938-12", [v("1.8 40", "FIAT-518-L4-1.8", 105), v("2.0 45", "FIAT-518-L4-2.0", 118)],
   portes=4, places=5, reservoir=48, remarques="Quatre cylindres à soupapes en tête 1 758 cm³ et 1 944 cm³ ; " + IND)
mg(L, "1500", "1500", "1", "1935-01", "1950-12", [v("1.5 45", "FIAT-108B-I6-1.5", 90, fin="1949-12"), v("1.5 E 47", "FIAT-108B-I6-1.5", 92, "1949-01")],
   portes=4, places=5, reservoir=45, remarques="Six cylindres 1 493 cm³, carrosserie aérodynamique, suspension avant indépendante ; " + IND)
mg(L, "500 Topolino", "500", "A", "1936-06", "1948-02", [v("0.6 13", "FIAT-TOPO-L4-0.57", 30)], portes=2, places=2, reservoir=21,
   remarques="Quatre cylindres soupapes latérales 569 cm³, refroidissement par thermosiphon ; " + IND)
mg(L, "500 Topolino", "500", "B", "1948-03", "1949-02", [v("0.6 16", "FIAT-100B-L4-0.57", 33)], portes=2, places=2, reservoir=21,
   remarques="Moteur à soupapes en tête, 16,5 ch ; Giardiniera ; " + IND)
mg(L, "500 Topolino", "500", "C", "1949-03", "1955-12", [v("0.6 16", "FIAT-100B-L4-0.57", 33)], portes=2, places=2, reservoir=21,
   remarques="Carrosserie modernisée, chauffage ; Belvedere (break) ; " + IND)
# ---------------------------------------------------------------- après-guerre
mg(L, "1400", "1400", "1", "1950-03", "1958-12", [v("1.4 44", "FIAT-1400-L4-1.4", 88), v("1.9 D 40", "FIAT-1400D-L4-1.9", 98, "1953-01")],
   portes=4, places=5, reservoir=48, remarques="Première Fiat monocoque ; 1400 Diesel (1 901 cm³) dès 1953 ; " + IND)
mg(L, "1900", "1900", "1", "1952-01", "1959-12", [v("1.9 60", "FIAT-1900-L4-1.9", 120, fin="1954-12"), v("1.9 Granluce 70", "FIAT-1900-L4-1.9", 127, "1955-01")],
   portes=4, places=5, reservoir=48, remarques="Base 1400, boîte 5 rapports à embrayage hydraulique ; " + IND)
mg(L, "8V", "8V", "1", "1952-03", "1954-12", [v("2.0 V8 105", "FIAT-8V-V8-2.0", 145)], portes=2, places=2, reservoir=70,
   remarques="Coupé V8 à 70°, 114 ex. ; " + IND)
mg(L, "1100", "103", "1", "1953-01", "1969-12",
   [v("1.1 36", "FIAT-103-L4-1.1", 72, fin="1956-12"), v("1.1 TV 50", "FIAT-103-L4-1.1", 80, "1953-09", "1956-12"),
    v("1.1 43", "FIAT-103-L4-1.1", 76, "1957-01", "1962-12"), v("1100 D 1.2 50", "FIAT-103-L4-1.2", 86, "1962-03", "1966-12"),
    v("1100 R 1.1 48", "FIAT-103-L4-1.1", 81, "1966-01")], portes=4, places=5, reservoir=38,
   remarques="Nuova 1100 (103), quatre cylindres culbuté ; TV (Turismo Veloce), 1100 D, 1100 R ; " + IND)
mg(L, "600", "100", "1", "1955-03", "1969-12", [v("0.6 22", "FIAT-100-L4-0.6", 40, fin="1960-12"), v("600 D 0.8 29", "FIAT-100D-L4-0.77", 52, "1960-10")],
   portes=2, places=4, reservoir=27, remarques="Moteur arrière refroidi par eau, 633 cm³ puis 767 cm³ (600 D) ; " + IND)
mg(L, "600 Multipla", "100", "1", "1956-01", "1966-12", [v("0.6 22", "FIAT-100-L4-0.6", 40, fin="1960-12"), v("600 D 0.8 29", "FIAT-100D-L4-0.77", 52, "1960-10")],
   portes=4, places=6, reservoir=27, remarques="Monospace à cabine avancée sur base 600 ; " + IND)
mg(L, "1800 / 2100", "112", "1", "1959-03", "1968-12",
   [v("1.8 75", "FIAT-112-I6-1.8", 128), v("2.1 82", "FIAT-112-I6-2.1", 155, fin="1961-12"), v("2300 2.3 105", "FIAT-112-I6-2.3", 172, "1961-10")],
   portes=4, places=5, reservoir=60, remarques="Six cylindres dessinés par Lampredi ; 2300 et 2300 S Coupé (Ghia) ; " + IND)
mg(L, "1300 / 1500", "116", "1", "1961-04", "1967-12", [v("1.3 65", "FIAT-116-L4-1.3", 98), v("1.5 72", "FIAT-116-L4-1.5", 113)],
   portes=4, places=5, reservoir=45, remarques="Freins à disque avant ; 1500 C à empattement long dès 1964 ; " + IND)
mg(L, "850", "100G", "1", "1964-05", "1973-12", [v("0.8 34", "FIAT-100G-L4-0.85", 54), v("Super 0.8 37", "FIAT-100G-L4-0.85", 56)],
   portes=2, places=4, reservoir=30, remarques="Moteur arrière 843 cm³ ; Familiare (cabine avancée) ; " + IND)
mg(L, "850 Coupé / Spider", "100GC", "1", "1965-03", "1973-12",
   [v("Coupé 0.8 47", "FIAT-100G-L4-0.85", 60, fin="1968-12"), v("Spider 0.8 49", "FIAT-100G-L4-0.85", 61, fin="1968-12"),
    v("Sport 0.9 52", "F100-0.9", 65, "1968-09")], portes=2, places=4, reservoir=30,
   remarques="Coupé et Spider (Bertone) ; Sport 903 cm³ dès 1968 ; " + IND)
mg(L, "124", "124", "1", "1966-03", "1974-12",
   [v("1.2 60", "FIAT-124-L4-1.2", 89), v("Special 1.4 70", "FIAT-124A-L4-1.4", 108, "1968-01"), v("Special T 1.4 80", "FTC-1.4", 108, "1968-10")],
   portes=4, places=5, reservoir=39, remarques="Voiture de l'année 1967, quatre freins à disque ; base Lada 2101 ; " + IND)
mg(L, "124 Sport Spider", "124 AS", "1", "1966-11", "1985-12",
   [v("1.4 90", "FTC-1.4", 110, fin="1969-12"), v("1.6 110", "FTC-1.6", 137, "1969-10", "1973-12"), v("1.8 118", "FTC-1.8", 152, "1972-06", "1978-12"),
    v("2.0 105", "FTC-2.0", 160, "1979-01")], portes=2, places=2, reservoir=45,
   remarques="Spider Pininfarina à double arbre ; Coupé (124 BC / CC) de 1967 à 1975 ; Pininfarina Spidereuropa de 1982 à 1985 ; " + IND)
mg(L, "125", "125", "1", "1967-03", "1972-12", [v("1.6 90", "FTC-1.6", 128), v("Special 1.6 100", "FTC-1.6", 132, "1968-10")],
   portes=4, places=5, reservoir=45, remarques="Caisse de 1500 C, moteur à double arbre ; Special à boîte 5 rapports ; " + IND)
mg(L, "Dino", "135", "1", "1966-11", "1973-12", [v("2.0 V6 160", "FIAT-DINO-V6-2.0", 170, fin="1969-12"), v("2.4 V6 180", "FIAT-DINO-V6-2.4", 216, "1969-10")],
   portes=2, places=4, reservoir=65, remarques="Spider (Pininfarina) et Coupé (Bertone), V6 Ferrari Dino ; " + IND)
mg(L, "130", "130", "1", "1969-03", "1977-12", [v("2.8 V6 140", "FIAT-130-V6-2.8", 216, fin="1971-12"), v("3.2 V6 165", "FIAT-130-V6-3.2", 255, "1971-03")],
   portes=4, places=5, reservoir=80, remarques="Berline et Coupé (Pininfarina, dès 1971), V6 Lampredi ; boîte automatique proposée ; " + IND)
mg(L, "132", "132", "1", "1972-04", "1981-12",
   [v("1.6 98", "FTC-1.6", 128), v("1.8 105", "FTC-1.8", 147, fin="1977-12"), v("2.0 112", "FTC-2.0", 162, "1977-01"),
    v("2.5 D 72", "FIAT-D-2.5", 147, "1978-01")], portes=4, places=5, reservoir=55, remarques=IND)
mg(L, "Argenta", "132A", "1", "1981-04", "1985-12",
   [v("1.6 98", "FTC-1.6", 128), v("2.0 113", "FTC-2.0", 162), v("2.0 i.e. 122", "FTC-2.0", 171), v("2.5 D 75", "FIAT-D-2.5", 152)],
   portes=4, places=5, reservoir=60, remarques="Évolution de la 132 ; version VX à compresseur non saisie ; " + IND)
mg(L, "X1/9", "128 AS", "1", "1972-11", "1989-12", [v("1.3 75", "F128-1.3", 98, fin="1978-12"), v("1.5 85", "F128-1.5", 118, "1978-10")],
   portes=2, places=2, reservoir=48, remarques="Targa à moteur central (Bertone), vendue sous la marque Bertone dès 1982 ; " + IND)
mg(L, "Regata", "138 R", "1", "1983-09", "1990-12",
   [v("70 1.3 65", "F128-1.3", 100), v("85 1.5 82", "F128-1.5", 120), v("100 S 1.6 100", "FTC-1.6", 134),
    v("D 1.7 60", "D-1.7", 103, fin="1986-12"), v("D 1.9 65", "D-1.9", 118, "1986-01"), v("Turbo D 1.9 80", "TD-1.9", 172, "1986-01")],
   portes=4, places=5, reservoir=55, remarques="Tricorps dérivé de la Ritmo ; Weekend (break) ; " + IND)
mg(L, "Campagnola", "1107", "1", "1974-01", "1987-12", [v("2.0 80", "FTC-2.0", 145), v("2.5 D 72", "FIAT-D-2.5", 150, "1979-01")],
   portes=2, places=6, reservoir=57, remarques="Tout-terrain 4 × 4 (Nuova Campagnola) ; " + IND)
# ---------------------------------------------------------------- utilitaires
mg(L, "238", "238", "1", "1966-01", "1983-12", [v("1.4 46", "FIAT-124A-L4-1.4", 92)], portes=4, places=3, reservoir=45,
   remarques="Fourgon à traction avant ; " + IND)
mg(L, "Fiorino", "147", "1", "1977-01", "1988-12", [v("1.05 50", "F100-1.05", 78), v("1.3 D 45", "FIAT-D-1.3", 75, "1984-01")],
   portes=3, places=2, reservoir=38, remarques="Fourgonnette sur base 127 ; " + IND)
mg(L, "Ducato", "280", "1", "1981-09", "1993-12",
   [v("2.0 70", "FTC-2.0", 145), v("2.5 D 72", "SOFIM-2.5D", 152), v("2.5 TD 95", "TD-2.5", 216, "1985-01")],
   portes=4, places=3, reservoir=80, remarques="Sevel, jumeau des Peugeot J5 et Citroën C25 ; " + IND)

MOT = Motorisations("Fiat", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)
DETAIL = {"Fiat": L}
MOTEURS = MOT.moteurs()
