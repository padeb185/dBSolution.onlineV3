"""March Engineering (complément F1 et F2) : 711 à 771, 881 à CG911 (Leyton House) et F2 742 à 812 à moteur BMW.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-BMW-M12-2.0": f("ATM", "ESS", 2.0, "CHAINE", 4, 9500, 8000, "10W60", 9.0, 500, a="EN_LIGNE"),
    "F1-DFV-3.0": f("ATM", "ESS", 3.0, "COURROIE", 8, 10500, 9000, "10W60", 9.0, 500, a="V"),
    "F1-ILMOR-V10-3.5": f("ATM", "ESS", 3.5, "CHAINE", 10, 13500, 11000, "10W60", 9.0, 500, a="V"),
    "F1-JUDD-EV-3.5": f("ATM", "ESS", 3.5, "CHAINE", 8, 12500, 10000, "10W60", 9.0, 500, a="V"),
    "F1-JUDD-V8-3.5": f("ATM", "ESS", 3.5, "CHAINE", 8, 11500, 9500, "10W60", 9.0, 500, a="V"),
}
MOTORISTES = {"F1-BMW-M12-2.0": "BMW", "F1-DFV-3.0": "Cosworth", "F1-ILMOR-V10-3.5": "Ilmor", "F1-JUDD-EV-3.5": "Judd", "F1-JUDD-V8-3.5": "Judd"}
mg = SaisieMoteurs(FAMILLES, "March Engineering", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "711 / 731", "DFV 1971-1973", "1", "1971-01", "1973-12", [("3.0 V8 DFV 450", "F1-DFV-3.0", 315)], portes=0, places=1, reservoir=200, remarques="711 au museau « plateau à thé » : 2e du championnat 1971 (Peterson) ; " + F1)
mg(L, "741 / 771", "DFV 1974-1977", "1", "1974-01", "1977-12", [("3.0 V8 DFV 470", "F1-DFV-3.0", 329)], portes=0, places=1, reservoir=200, remarques="751 : victoire en Autriche 1975 (Brambilla), 2-4-0 à six roues (essais) ; " + F1)
mg(L, "881 / CG911", "Leyton House", "1", "1988-01", "1991-12", [("3.5 V8 Judd 600", "F1-JUDD-V8-3.5", 378, {'fin': '1988-12'}), ("CG891 3.5 V8 Judd EV 620", "F1-JUDD-EV-3.5", 360, {'debut': '1989-01', 'fin': '1990-12'}), ("CG911 3.5 V10 Ilmor 680", "F1-ILMOR-V10-3.5", 381, {'debut': '1991-01'})], portes=0, places=1, reservoir=200, remarques="Dessins d'Adrian Newey, engagées sous le nom Leyton House (1990-1991) ; " + F1)
mg(L, "742 / 812", "Formule 2 BMW", "1", "1974-01", "1982-12", [("2.0 L4 BMW M12/7 300", "F1-BMW-M12-2.0", 240)], portes=0, places=1, reservoir=100, remarques="Monoplaces de F2 européenne (titres 1974, 1978, 1979, 1982) ; " + F2)

MOT = Motorisations("March Engineering", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"March Engineering": L}
MOTEURS = MOT.moteurs()
