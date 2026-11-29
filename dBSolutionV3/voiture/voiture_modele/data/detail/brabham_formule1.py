"""Brabham (complément F1) : BT3 à BT11, BT19 / BT20 (titres 1966), BT26 / BT33, BT37 / BT42, BT46 / BT48 Alfa Romeo, BT53 à BT55 BMW turbo et BT58 / BT59 Judd.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-ALFA-B12-3.0": f("ATM", "ESS", 3.0, "CHAINE", 12, 12000, 9500, "10W60", 9.0, 500, a="PLAT"),
    "F1-ALFA-V12-3.0": f("ATM", "ESS", 3.0, "CHAINE", 12, 12300, 10000, "10W60", 9.0, 500, a="V"),
    "F1-BMW-M12-1.5T": f("TURBO", "ESS", 1.5, "CHAINE", 4, 11000, 9000, "10W60", 9.0, 500, a="EN_LIGNE"),
    "F1-CLIMAX-FWMV-1.5": f("ATM", "ESS", 1.5, "NC", 8, 10500, 8000, "20W50", 9.0, 500, a="V"),
    "F1-DFV-3.0": f("ATM", "ESS", 3.0, "COURROIE", 8, 10500, 9000, "10W60", 9.0, 500, a="V"),
    "F1-JUDD-V8-3.5": f("ATM", "ESS", 3.5, "CHAINE", 8, 11500, 9500, "10W60", 9.0, 500, a="V"),
    "F1-REPCO-V8-3.0": f("ATM", "ESS", 3.0, "CHAINE", 8, 8000, 6000, "20W50", 9.0, 500, a="V"),
}
MOTORISTES = {"F1-ALFA-B12-3.0": "Alfa Romeo", "F1-ALFA-V12-3.0": "Alfa Romeo", "F1-BMW-M12-1.5T": "BMW", "F1-CLIMAX-FWMV-1.5": "Coventry Climax", "F1-DFV-3.0": "Cosworth", "F1-JUDD-V8-3.5": "Judd", "F1-REPCO-V8-3.0": "Repco"}
mg = SaisieMoteurs(FAMILLES, "Brabham", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "BT3 / BT11", "Climax", "1", "1962-08", "1965-12", [("1.5 V8 Climax FWMV 190", "F1-CLIMAX-FWMV-1.5", 162)], portes=0, places=1, reservoir=130, remarques="BT3 (1962), BT7, BT11 ; première victoire au GP de France 1964 (Gurney) ; " + F1)
mg(L, "BT19 / BT20", "Repco 1966", "1", "1966-01", "1967-12", [("3.0 V8 Repco 620 310", "F1-REPCO-V8-3.0", 294)], portes=0, places=1, reservoir=180, remarques="Titres pilotes (Jack Brabham, seul champion sur sa propre voiture) et constructeurs 1966 ; " + F1)
mg(L, "BT26 / BT33", "1968-1970", "1", "1968-01", "1970-12", [("3.0 V8 Repco 860 330", "F1-REPCO-V8-3.0", 314, {'fin': '1968-12'}), ("3.0 V8 DFV 440", "F1-DFV-3.0", 308, {'debut': '1969-01'})], portes=0, places=1, reservoir=200, remarques="BT33 : monocoque, dernière victoire de Jack Brabham (Afrique du Sud 1970) ; " + F1)
mg(L, "BT37 / BT42", "Ecclestone", "1", "1972-01", "1974-12", [("3.0 V8 DFV 465", "F1-DFV-3.0", 326)], portes=0, places=1, reservoir=200, remarques="Ère Bernie Ecclestone, dessins de Gordon Murray ; " + F1)
mg(L, "BT46 / BT48", "Alfa Romeo", "1", "1978-01", "1979-12", [("3.0 Flat-12 Alfa 520", "F1-ALFA-B12-3.0", 312, {'fin': '1978-12'}), ("3.0 V12 Alfa 525", "F1-ALFA-V12-3.0", 315, {'debut': '1979-01'})], portes=0, places=1, reservoir=200, remarques="BT46B « aspirateur » à ventilateur (victoire en Suède 1978, Lauda) puis BT48 ; " + F1)
mg(L, "BT53 / BT55", "BMW turbo", "1", "1984-01", "1986-12", [("1.5 L4 Turbo BMW 850", "F1-BMW-M12-1.5T", 527, {'fin': '1985-12'}), ("BT55 1.5 L4 Turbo BMW 900", "F1-BMW-M12-1.5T", 558, {'debut': '1986-01'})], portes=0, places=1, reservoir=220, remarques="BT55 « surbaissée » couchée à 72° ; " + F1)
mg(L, "BT58 / BT59", "Judd", "1", "1989-01", "1990-12", [("3.5 V8 Judd 600", "F1-JUDD-V8-3.5", 378)], portes=0, places=1, reservoir=200, remarques="Retour de Brabham après une année d'absence (1988) ; " + F1)

MOT = Motorisations("Brabham", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Brabham": L}
MOTEURS = MOT.moteurs()
