"""Force India (Silverstone, ex-Jordan, Midland et Spyker, F1 de 2008 à 2018, puis Racing Point 2019-2020 et Aston Martin depuis 2021) : M16, F8-VII, VJM01 à VJM11, RP19 / RP20.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-FERRARI-V8-2.4": f("ATM", "ESS", 2.4, "CHAINE", 8, 18000, 14500, "10W60", 9.0, 500, a="V"),
    "F1-MERCEDES-V6-1.6T-HYB": f("HYB_TE", "ESS", 1.6, "CHAINE", 6, 15000, 10500, "10W60", 9.0, 500, a="V"),
    "F1-MERCEDES-V8-2.4": f("ATM", "ESS", 2.4, "CHAINE", 8, 18000, 14500, "10W60", 9.0, 500, a="V"),
    "F1-TOYOTA-V8-2.4": f("ATM", "ESS", 2.4, "CHAINE", 8, 19000, 15000, "10W60", 9.0, 500, a="V"),
}
MOTORISTES = {"F1-FERRARI-V8-2.4": "Ferrari", "F1-MERCEDES-V6-1.6T-HYB": "Mercedes-Benz", "F1-MERCEDES-V8-2.4": "Mercedes-Benz", "F1-TOYOTA-V8-2.4": "Toyota"}
mg = SaisieMoteurs(FAMILLES, "Force India", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "M16 / F8-VII", "Midland / Spyker", "1", "2006-01", "2007-12", [("2.4 V8 Toyota 740", "F1-TOYOTA-V8-2.4", 281, {'fin': '2006-12'}), ("2.4 V8 Ferrari 750", "F1-FERRARI-V8-2.4", 285, {'debut': '2007-01'})], portes=0, places=1, reservoir=110, remarques="Midland F1 Racing (2006) puis Spyker F1 (2007) ; " + F1)
mg(L, "VJM01 / VJM06", "V8", "1", "2008-01", "2013-12", [("2.4 V8 Ferrari 750", "F1-FERRARI-V8-2.4", 285, {'fin': '2008-12'}), ("2.4 V8 Mercedes 750", "F1-MERCEDES-V8-2.4", 285, {'debut': '2009-01'})], portes=0, places=1, reservoir=150, remarques="Pole et 2e place au GP de Belgique 2009 (Fisichella, VJM02) ; " + F1)
mg(L, "VJM07 / VJM11", "V6 hybride", "1", "2014-01", "2018-12", [("1.6 V6 Turbo Hybride Mercedes 900", "F1-MERCEDES-V6-1.6T-HYB", 612, {'fin': '2016-12'}), ("1.6 V6 Turbo Hybride Mercedes 950", "F1-MERCEDES-V6-1.6T-HYB", 646, {'debut': '2017-01'})], portes=0, places=1, reservoir=135, remarques="4e du championnat constructeurs 2016 et 2017 ; " + F1)
mg(L, "RP19 / RP20", "Racing Point", "1", "2019-01", "2020-12", [("1.6 V6 Turbo Hybride Mercedes 1000", "F1-MERCEDES-V6-1.6T-HYB", 680)], portes=0, places=1, reservoir=135, remarques="Racing Point ; victoire au GP de Sakhir 2020 (Pérez) ; devient Aston Martin en 2021 ; " + F1)

MOT = Motorisations("Force India", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Force India": L}
MOTEURS = MOT.moteurs()
