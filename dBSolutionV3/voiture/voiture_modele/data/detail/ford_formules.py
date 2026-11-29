"""Ford (monoplaces Formula Ford, créée en Grande-Bretagne en 1967) : Formula Ford 1600 (moteur Kent, encore courue en club et au Festival),
Formula Ford 2000 (Pinto), Formula Ford Zetec 1.8 (1993-2005), Duratec 1.6 (2006-2011), EcoBoost 1.6 turbo (2012-2014) puis Formule 4 britannique
à moteur Ford EcoBoost (2015-2021). Châssis tubulaires acier libres (Lotus, Merlyn, Van Diemen, Reynard, Ray, Mygale…), sans ailerons jusqu'à l'EcoBoost.
Puissances en ch, couples indicatifs, monoplaces non homologuées route.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "FF-KENT-1.6": f("ATM", "ESS", 1.6, "CHAINE", 4, 6000, 4500, "20W50", 4.0, 500),
    "FF-PINTO-2.0": f("ATM", "ESS", 2.0, "COURROIE", 4, 6500, 4500, "20W50", 4.0, 500),
    "FF-ZETEC-1.8": f("ATM", "ESS", 1.8, "COURROIE", 4, 6800, 5000, "10W60", 4.5, 500),
    "FF-DURATEC-1.6": f("ATM", "ESS", 1.6, "COURROIE", 4, 7000, 5000, "10W60", 4.5, 500),
    "FF-ECOBOOST-1.6T": f("TURBO", "ESS", 1.6, "COURROIE", 4, 6000, 2500, "10W60", 4.5, 1000),
}
mg = SaisieMoteurs(FAMILLES, "Ford")
L = []
FORM = "monoplace de formule de promotion, non homologuée route ; une fiche par période réglementaire, données indicatives"
mg(L, "Formula Ford", "1600 Kent", "1", "1967-01", None, [("1.6 Kent 105", "FF-KENT-1.6", 135)], portes=0, places=1, reservoir=35,
   remarques="Formule d'origine (1967), championnat britannique jusqu'en 1992, toujours courue en club, en historique et au Formula Ford Festival ; " + FORM)
mg(L, "Formula Ford", "2000 Pinto", "1", "1975-01", "1994-12", [("2.0 Pinto 150", "FF-PINTO-2.0", 180)], portes=0, places=1, reservoir=40,
   remarques="Formula Ford 2000 à ailerons et pneus slicks (Formula Continental aux États-Unis) ; " + FORM)
mg(L, "Formula Ford", "Zetec 1.8", "1", "1993-01", "2005-12", [("1.8 Zetec 145", "FF-ZETEC-1.8", 175)], portes=0, places=1, reservoir=35, remarques="Moteur 16 soupapes ; " + FORM)
mg(L, "Formula Ford", "Duratec 1.6", "1", "2006-01", "2011-12", [("1.6 Duratec 155", "FF-DURATEC-1.6", 165)], portes=0, places=1, reservoir=35, remarques=FORM)
mg(L, "Formula Ford", "EcoBoost 1.6", "1", "2012-01", "2014-12", [("1.6 EcoBoost Turbo 165", "FF-ECOBOOST-1.6T", 230)], portes=0, places=1, reservoir=35,
   remarques="Premier moteur turbo et boîte séquentielle de la Formula Ford, châssis tubulaire acier (Mygale M12-SJ) ; " + FORM)
mg(L, "Formule 4 Ford", "Mygale M14-F4", "1", "2015-01", "2021-12", [("1.6 EcoBoost Turbo 160", "FF-ECOBOOST-1.6T", 230)], portes=0, places=1, reservoir=35,
   remarques="Championnat britannique de F4 certifié FIA, monocoque carbone, successeur de la Formula Ford ; " + FORM)

MOT = Motorisations("Ford", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Ford": L}
MOTEURS = MOT.moteurs()
