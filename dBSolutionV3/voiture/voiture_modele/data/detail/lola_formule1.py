"""Lola (complément F1) : Mk4, T370, THL1 / THL2, LC87 à LC91 (Larrousse), T93/30 et T97/30.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-CLIMAX-FWMV-1.5": f("ATM", "ESS", 1.5, "NC", 8, 10500, 8000, "20W50", 9.0, 500, a="V"),
    "F1-DFR-3.5": f("ATM", "ESS", 3.5, "COURROIE", 8, 11000, 9500, "10W60", 9.0, 500, a="V"),
    "F1-DFV-3.0": f("ATM", "ESS", 3.0, "COURROIE", 8, 10500, 9000, "10W60", 9.0, 500, a="V"),
    "F1-ED-3.0": f("ATM", "ESS", 3.0, "CHAINE", 8, 14000, 11500, "10W60", 9.0, 500, a="V"),
    "F1-FERRARI-V12-3.5": f("ATM", "ESS", 3.5, "CHAINE", 12, 14500, 12000, "10W60", 9.0, 500, a="V"),
    "F1-FORD-TC-1.5T": f("TURBO", "ESS", 1.5, "CHAINE", 6, 11000, 9000, "10W60", 9.0, 500, a="V"),
    "F1-HART-415T-1.5T": f("TURBO", "ESS", 1.5, "CHAINE", 4, 10500, 8500, "10W60", 9.0, 500, a="EN_LIGNE"),
    "F1-LAMBO-V12-3.5": f("ATM", "ESS", 3.5, "CHAINE", 12, 13500, 11000, "10W60", 9.0, 500, a="V"),
}
MOTORISTES = {"F1-CLIMAX-FWMV-1.5": "Coventry Climax", "F1-DFR-3.5": "Cosworth", "F1-DFV-3.0": "Cosworth", "F1-ED-3.0": "Cosworth", "F1-FERRARI-V12-3.5": "Ferrari", "F1-FORD-TC-1.5T": "Cosworth", "F1-HART-415T-1.5T": "Hart", "F1-LAMBO-V12-3.5": "Lamborghini"}
mg = SaisieMoteurs(FAMILLES, "Lola", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "Mk4", "Climax", "1", "1962-01", "1963-12", [("1.5 V8 Climax FWMV 185", "F1-CLIMAX-FWMV-1.5", 157)], portes=0, places=1, reservoir=130, remarques="Bowmaker Racing, pole au GP des Pays-Bas 1962 (Surtees) ; " + F1)
mg(L, "T370", "Embassy Hill", "1", "1974-01", "1975-12", [("3.0 V8 DFV 470", "F1-DFV-3.0", 329)], portes=0, places=1, reservoir=200, remarques="Équipe de Graham Hill ; " + F1)
mg(L, "THL1 / THL2", "Haas Lola", "1", "1985-08", "1986-12", [("1.5 L4 Turbo Hart 750", "F1-HART-415T-1.5T", 465, {'fin': '1985-12'}), ("THL2 1.5 V6 Turbo Ford 850", "F1-FORD-TC-1.5T", 527, {'debut': '1986-01'})], portes=0, places=1, reservoir=220, remarques="Team Haas USA (Carl Haas, sans lien avec Haas F1) ; " + F1)
mg(L, "LC87 / LC91", "Larrousse", "1", "1987-01", "1991-12", [("3.5 V8 DFZ 575", "F1-DFR-3.5", 362, {'fin': '1988-12'}), ("LC89 3.5 V12 Lamborghini 650", "F1-LAMBO-V12-3.5", 358, {'debut': '1989-01', 'fin': '1990-12'}), ("LC91 3.5 V8 DFR 620", "F1-DFR-3.5", 391, {'debut': '1991-01'})], portes=0, places=1, reservoir=200, remarques="Larrousse-Lola ; LC90 : 3e au GP du Japon 1990 (Aguri Suzuki) ; " + F1)
mg(L, "T93/30 / T97/30", "1993-1997", "1", "1993-01", "1997-03", [("3.5 V12 Ferrari 720", "F1-FERRARI-V12-3.5", 382, {'fin': '1993-12'}), ("T97/30 3.0 V8 Ford 600", "F1-ED-3.0", 330, {'debut': '1997-01'})], portes=0, places=1, reservoir=150, remarques="T93/30 (Scuderia Italia) puis T97/30 (MasterCard Lola, un seul Grand Prix) ; " + F1)

MOT = Motorisations("Lola", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Lola": L}
MOTEURS = MOT.moteurs()
