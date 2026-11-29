"""McLaren (voitures de course et séries de piste) : M8 (Can-Am, 1967-1972), M16 (Indianapolis), F1 GTR (victoire au Mans 1995), MP4-12C GT3,
650S GT3, 720S GT3, Artura GT4 / GT2, P1 GTR et Senna GTR (séries de piste). Complète mclaren.py. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "CHEVROLET-V8-7.0-CANAM": f("ATM", "ESS", 7.0, "NC", 8, 7000, 5000, "20W50", 10.0, 500, a="V"),
    "OFFENHAUSER-2.6T": f("TURBO", "ESS", 2.6, "CHAINE", 4, 9000, 7000, "SAE40", 8.0, 500),
    "BMW-S70-6.1-GTR": f("ATM", "ESS", 6.1, "CHAINE", 12, 7500, 5500, "10W60", 12.0, 500, a="V"),
    "MCLAREN-M838T-3.8-GT3": f("TURBO", "ESS", 3.8, "CHAINE", 8, 7500, 5000, "10W60", 9.0, 1000, a="V"),
    "MCLAREN-M840T-4.0-GT3": f("TURBO", "ESS", 4.0, "CHAINE", 8, 7500, 5000, "10W60", 9.0, 1000, a="V"),
    "MCLAREN-M630-3.0-GT": f("TURBO", "ESS", 3.0, "CHAINE", 6, 7500, 4000, "10W60", 7.0, 1000, a="V"),
    "MCLAREN-M838TQ-3.8-HYB": f("HYB_TE", "ESS", 3.8, "CHAINE", 8, 7500, 4000, "10W60", 9.0, 2000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "McLaren", lambda fam: {"CHEVROLET": "Chevrolet", "OFFENHAUSER": "Offenhauser", "BMW": "BMW"}.get(fam.split("-")[0], "McLaren"))
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "M8", "M8", "1", "1967-01", "1972-12", [("7.0 V8 Chevrolet 680", "CHEVROLET-V8-7.0-CANAM", 850)], portes=0, places=2, reservoir=200, remarques="Can-Am (M6A, M8A à M8F), cinq titres 1967-1971 ; " + COURSE)
mg(L, "M16", "M16", "1", "1971-01", "1979-12", [("2.6 Offenhauser Turbo 800", "OFFENHAUSER-2.6T", 700)], portes=0, places=1, reservoir=150, remarques="Indianapolis 500 (victoires 1974 et 1976, Johnny Rutherford) ; " + COURSE)
mg(L, "F1 GTR", "F1", "C", "1995-01", "1997-12", [("6.1 V12 BMW 600", "BMW-S70-6.1-GTR", 650)], portes=2, places=1, reservoir=100, remarques="Victoire aux 24 Heures du Mans 1995, titres BPR / FIA GT ; " + COURSE)
mg(L, "MP4-12C GT3", "12C", "C", "2011-01", "2014-12", [("3.8 V8 Biturbo 500", "MCLAREN-M838T-3.8-GT3", 500)], portes=2, places=1, reservoir=120, remarques="Client GT3 (dont 650S GT3 en 2015-2018) ; " + COURSE)
mg(L, "720S GT3", "720S", "C", "2019-01", None, [("4.0 V8 Biturbo 550", "MCLAREN-M840T-4.0-GT3", 600)], portes=2, places=1, reservoir=120, remarques="Client GT3 (Evo 2023) ; " + COURSE)
mg(L, "Artura GT4", "Artura", "C", "2023-01", None, [("3.0 V6 Biturbo 500", "MCLAREN-M630-3.0-GT", 500)], portes=2, places=1, reservoir=100, remarques="Client GT4 (et Artura Trophy) ; " + COURSE)
mg(L, "P1 GTR", "P1", "C", "2015-01", "2016-12", [("3.8 V8 Biturbo Hybride 1000", "MCLAREN-M838TQ-3.8-HYB", 1000)], portes=2, places=2, reservoir=72, remarques="Série de piste (58 ex.), non homologuée route ; données indicatives")
mg(L, "Senna GTR", "Senna", "C", "2019-01", "2020-12", [("4.0 V8 Biturbo 825", "MCLAREN-M840T-4.0-GT3", 800)], portes=2, places=2, reservoir=72, remarques="Série de piste (75 ex.), non homologuée route ; données indicatives")

MOT = Motorisations("McLaren", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"McLaren": L}
MOTEURS = MOT.moteurs()
