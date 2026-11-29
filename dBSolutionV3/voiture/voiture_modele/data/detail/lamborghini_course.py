"""Lamborghini (voitures de course, Squadra Corse) : 291 (F1, équipe Modena 1991), Diablo SV-R / GTR, Murciélago R-GT, Gallardo Super Trofeo / GT3,
Huracán Super Trofeo, Huracán GT3 (EVO, EVO2), Temerario GT3 et SC63 (LMDh). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "LAMBO-F1-V12-3.5": f("ATM", "ESS", 3.5, "CHAINE", 12, 13000, 10500, "10W60", 10.0, 500, a="V"),
    "LAMBO-V12-6.0-COURSE": f("ATM", "ESS", 6.0, "CHAINE", 12, 7300, 5500, "10W60", 12.0, 500, a="V"),
    "LAMBO-V10-5.2-COURSE": f("ATM", "ESS", 5.2, "CHAINE", 10, 8500, 6500, "10W60", 9.0, 1000, a="V"),
    "LAMBO-V8-4.0TT-COURSE": f("TURBO", "ESS", 4.0, "CHAINE", 8, 8000, 5000, "10W60", 9.0, 1000, a="V"),
    "LAMBO-V8-3.8TT-HYB": f("HYB_TE", "ESS", 3.8, "CHAINE", 8, 8500, 6000, "5W40", 9.0, 500, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Lamborghini")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "291", "291", "1", "1991-01", "1991-12", [("3.5 V12 680", "LAMBO-F1-V12-3.5", 400)], portes=0, places=1, reservoir=200, remarques="Monoplace F1 de l'équipe Modena Lambo ; " + F1)
mg(L, "Diablo GTR", "Diablo", "C", "1996-01", "2001-12", [("SV-R 5.7 V12 540", "LAMBO-V12-6.0-COURSE", 600, {"fin": "1998-12"}), ("GTR 6.0 V12 590", "LAMBO-V12-6.0-COURSE", 640, {"debut": "1999-01"})],
   portes=2, places=1, reservoir=100, remarques="Monotypes Diablo SV-R puis GTR ; " + COURSE)
mg(L, "Murciélago R-GT", "Murciélago", "C", "2004-01", "2008-12", [("6.0 V12 600", "LAMBO-V12-6.0-COURSE", 650)], portes=2, places=1, reservoir=100, remarques="FIA GT / Le Mans GT1 (Reiter) ; " + COURSE)
mg(L, "Gallardo Super Trofeo / GT3", "Gallardo", "C", "2009-01", "2013-12", [("5.2 V10 570", "LAMBO-V10-5.2-COURSE", 540)], portes=2, places=1, reservoir=90, remarques="Monotype Super Trofeo et GT3 (Reiter) ; " + COURSE)
mg(L, "Huracán Super Trofeo", "Huracán", "S", "2014-01", None, [("5.2 V10 620", "LAMBO-V10-5.2-COURSE", 570)], portes=2, places=1, reservoir=120, remarques="Monotype Super Trofeo (EVO, EVO2) ; " + COURSE)
mg(L, "Huracán GT3", "Huracán", "C", "2015-01", "2025-12", [("5.2 V10 585", "LAMBO-V10-5.2-COURSE", 560)], portes=2, places=1, reservoir=120,
   remarques="GT3, EVO et EVO2 (victoires aux 24 Heures de Daytona 2018-2020) ; " + COURSE)
mg(L, "Temerario GT3", "Temerario", "C", "2026-01", None, [("4.0 V8 Biturbo 600", "LAMBO-V8-4.0TT-COURSE", 650)], portes=2, places=1, reservoir=120, remarques="GT3 successeur de la Huracán ; " + COURSE)
mg(L, "SC63", "LMDh", "1", "2024-01", "2025-12", [("3.8 V8 Biturbo Hybride 680", "LAMBO-V8-3.8TT-HYB", 650)], portes=0, places=1, reservoir=90, remarques="Hypercar LMDh (châssis Ligier), WEC et IMSA ; " + COURSE)

MOT = Motorisations("Lamborghini", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Lamborghini": L}
MOTEURS = MOT.moteurs()
