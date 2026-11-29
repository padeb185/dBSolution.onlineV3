"""Renault (monoplaces de formule de promotion) : Formule France / Formule Renault (1968-2020, moteurs R8 Gordini 1.3, R12 Gordini 1.6,
1.6 turbo, 1.7, 2.0 8V puis F4R 2.0 des Clio RS ; châssis Alpine, Martini, Tatuus, Barazi-Epsilon), Formule Renault 1.6 / Formule Campus / F4 Eurocup
(moteur K4M), Formula Renault V6 Eurocup et Formula Renault 3.5 (World Series by Renault), Formula Regional by Alpine (moteur Renault 1.8 turbo).
Puissances en ch, couples indicatifs, monoplaces non homologuées route.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "FR-R8G-1.3": f("ATM", "ESS", 1.3, "CHAINE", 4, 7000, 5000, "20W50", 3.5, 500),
    "FR-R12G-1.6": f("ATM", "ESS", 1.6, "CHAINE", 4, 7200, 5500, "20W50", 4.0, 500),
    "FR-1.6T": f("TURBO", "ESS", 1.6, "CHAINE", 4, 6500, 4500, "10W60", 4.0, 500),
    "FR-F2N-1.7": f("ATM", "ESS", 1.7, "COURROIE", 4, 7000, 5000, "10W60", 4.0, 500),
    "FR-F3R-2.0": f("ATM", "ESS", 2.0, "COURROIE", 4, 6800, 5000, "10W60", 4.5, 500),
    "FR-F4R-2.0": f("ATM", "ESS", 2.0, "COURROIE", 4, 7500, 5500, "10W60", 4.5, 500),
    "FR-K4M-1.6": f("ATM", "ESS", 1.6, "COURROIE", 4, 7000, 5000, "10W60", 4.5, 500),
    "FR-VQ-3.5": f("ATM", "ESS", 3.5, "CHAINE", 6, 8500, 6500, "10W60", 7.0, 500, a="V"),
    "FR-ZYTEK-3.4": f("ATM", "ESS", 3.4, "CHAINE", 8, 10500, 8000, "10W60", 7.0, 500, a="V"),
    "FR-M5P-1.8T": f("TURBO", "ESS", 1.8, "CHAINE", 4, 6500, 3500, "10W60", 5.0, 1000),
}
mg = SaisieMoteurs(FAMILLES, "Renault", lambda fam: "Nissan" if fam == "FR-VQ-3.5" else ("Zytek" if fam == "FR-ZYTEK-3.4" else "Renault"))
L = []
FORM = "monoplace de formule de promotion, non homologuée route ; une fiche par période réglementaire, données indicatives"
mg(L, "Formule Renault", "Formule France 1.3", "1", "1968-01", "1971-12", [("1.3 Gordini 110", "FR-R8G-1.3", 117)], portes=0, places=1, reservoir=40,
   remarques="Formule France renommée Formule Renault en 1971, moteur/boîte de Renault 8 Gordini (châssis Alpine A362, Martini, AGS…) ; " + FORM)
mg(L, "Formule Renault", "1.6 Gordini", "1", "1972-01", "1981-12", [("1.6 Gordini 130", "FR-R12G-1.6", 150)], portes=0, places=1, reservoir=40,
   remarques="Moteur/boîte de Renault 12 Gordini (Alpine A364, Martini, March 75R…), dont Formule Renault Europe ; " + FORM)
mg(L, "Formule Renault", "1.6 Turbo", "1", "1982-01", "1988-12", [("1.6 Turbo 160", "FR-1.6T", 210)], portes=0, places=1, reservoir=40, remarques=FORM)
mg(L, "Formule Renault", "1.7", "1", "1989-01", "1994-12", [("1.7 150", "FR-F2N-1.7", 170)], portes=0, places=1, reservoir=40, remarques="Moteur 1 721 cm³ ; " + FORM)
mg(L, "Formule Renault", "2.0 8V", "1", "1995-01", "1999-12", [("2.0 8V 160", "FR-F3R-2.0", 185)], portes=0, places=1, reservoir=40, remarques=FORM)
mg(L, "Formule Renault", "2000 (Tatuus)", "1", "2000-01", "2009-12", [("2.0 16V 185", "FR-F4R-2.0", 200, {"fin": "2005-12"}), ("2.0 16V 210", "FR-F4R-2.0", 220, {"debut": "2006-01"})],
   portes=0, places=1, reservoir=45, remarques="Châssis Tatuus FR2000, moteur F4R de Clio RS, boîte Sadev (rebaptisée Formule Renault 2.0 en 2005) ; " + FORM)
mg(L, "Formule Renault", "2.0 (Barazi-Epsilon / Tatuus)", "1", "2010-01", "2020-12", [("2.0 16V 210", "FR-F4R-2.0", 220)], portes=0, places=1, reservoir=45,
   remarques="Barazi-Epsilon FR2.0-10 (2010-2017) puis Tatuus FR2.0-18 (2018-2020), boîte séquentielle 7 rapports ; Eurocup jusqu'en 2020 ; " + FORM)
mg(L, "Formule Renault 1.6", "Campus / F4 Eurocup", "1", "1993-01", "2017-12", [("1.6 16V 140", "FR-K4M-1.6", 160)], portes=0, places=1, reservoir=40,
   remarques="Formule Campus Renault Elf, Formul'Academy puis F4 Eurocup 1.6 ; Formula Renault 1.6 nationales (moteur K4M) ; " + FORM)
mg(L, "Formula Renault 3.5", "V6 (Tatuus / Dallara)", "1", "2003-01", "2011-12", [("3.5 V6 425", "FR-VQ-3.5", 390, {"fin": "2004-12"}), ("3.5 V6 485", "FR-VQ-3.5", 420, {"debut": "2005-01"})],
   portes=0, places=1, reservoir=110, remarques="Formula Renault V6 Eurocup (Tatuus, 2003-2004) puis Formula Renault 3.5 (Dallara T05 / T08), V6 base Nissan VQ ; " + FORM)
mg(L, "Formula Renault 3.5", "V8 (Dallara T12)", "1", "2012-01", "2015-12", [("3.4 V8 530", "FR-ZYTEK-3.4", 420)], portes=0, places=1, reservoir=110,
   remarques="V8 Zytek, devenue Formula V8 3.5 (2016-2017, hors Renault) ; " + FORM)
mg(L, "Formula Regional by Alpine", "Tatuus T-318", "1", "2021-01", None, [("1.8 Turbo 270", "FR-M5P-1.8T", 350)], portes=0, places=1, reservoir=45,
   remarques="Formula Regional European Championship by Alpine, successeur de l'Eurocup Formule Renault, moteur Renault 1.8 turbo ; " + FORM)

MOT = Motorisations("Renault", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Renault": L}
MOTEURS = MOT.moteurs()
