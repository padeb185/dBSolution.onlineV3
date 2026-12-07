"""Mercedes-AMG : voitures de course et séries spéciales, AMG d'avant la gamme officielle et modèles complémentaires
(les AMG de série sont dans mercedes.py, liste LA).

- Course : SLS AMG GT3 (2011-2015), AMG GT3 / GT2 / GT4 (2016-) et Mercedes-AMG ONE (hypercar homologuée à moteur de F1, 2022-).
- AMG indépendant puis partenaire (1986-1998) : « Hammer » (300 E / 300 CE W124 à V8 5.6 puis 6.0), E 36, E 60, E 50, SL 60.
- Compléments : SL 55 et SL 73 (R129), C 30 CDI (W203, seul diesel AMG), CLK DTM (C209), SLK 55 Black Series (R171),
  CLE 53 (C236).
Puissances en ch, couples indicatifs ; dates au mois près indicatives (anciennes AMG : à vérifier).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .mercedes import FAMILLES as FAMILLES_MB

FAMILLES = {
    "M159-6.2": FAMILLES_MB["M159-6.2"], "M178-4.0": FAMILLES_MB["M178-4.0"],
    "M104-3.6-AMG": FAMILLES_MB["M104-3.6-AMG"], "M113-5.4-AMG": FAMILLES_MB["M113-5.4-AMG"],
    "M113-5.4K": FAMILLES_MB["M113-5.4K"], "M256-AMG": FAMILLES_MB["M256-AMG"],
    "AMG-M159-6.3-GT3": f("ATM", "ESS", 6.3, "CHAINE", 8, 7500, 5000, "10W60", 12.0, 2000, a="V"),
    "AMG-ONE-1.6T-HYB": f("HYB_TE", "ESS", 1.6, "CHAINE", 6, 11000, 9000, "5W40", 9.0, 50000, a="V"),
    # AMG d'avant la gamme officielle (V8 M117 « Hammer », V8 M119 et V12 M120 réalésés)
    "M117-5.6-AMG": f("ATM", "ESS", 5.6, "CHAINE", 8, 5500, 4000, "15W40", 8.0, 10000, a="V"),
    "M117-6.0-AMG": f("ATM", "ESS", 6.0, "CHAINE", 8, 5500, 4000, "15W40", 8.0, 10000, a="V"),
    "M119-5.0-AMG": f("ATM", "ESS", 5.0, "CHAINE", 8, 5750, 3750, "10W40", 8.0, 15000, a="V"),
    "M119-6.0-AMG": f("ATM", "ESS", 6.0, "CHAINE", 8, 5500, 3750, "10W40", 8.0, 15000, a="V"),
    "M120-7.3-AMG": f("ATM", "ESS", 7.3, "CHAINE", 12, 5500, 4000, "10W40", 9.5, 15000, a="V"),
    # Seul diesel AMG : 5 cylindres OM612 3.0
    "OM612-3.0-AMG": f("TURBO", "DSL", 3.0, "CHAINE", 5, 3800, 1800, "5W30", 7.0, 15000),
}
mg = SaisieMoteurs(FAMILLES, "Mercedes-AMG")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
ANCIENNE = "AMG d'avant l'intégration à Mercedes-Benz (1999) ; dates et données indicatives, à vérifier"

# ---------------------------------------------------------------- Course et hypercar
mg(L, "SLS AMG GT3", "C197", "C", "2011-01", "2015-12", [("6.3 V8 600", "AMG-M159-6.3-GT3", 650)], portes=2, places=1, reservoir=120, remarques="Client GT3 (Spa 24 h 2013) ; " + COURSE)
mg(L, "AMG GT3", "C190 / C192", "C", "2016-01", None, [("6.3 V8 550", "AMG-M159-6.3-GT3", 650)], portes=2, places=1, reservoir=120, remarques="Client GT3 (Evo 2020), dont AMG GT2 et GT4 ; " + COURSE)
mg(L, "ONE", "C298", "1", "2022-06", None, [("1.6 V6 Turbo Hybride 1063", "AMG-ONE-1.6T-HYB", 1000)], portes=2, places=2, reservoir=60,
   remarques="Hypercar homologuée route à moteur de F1 (275 ex.), quatre moteurs électriques ; données indicatives")

# ---------------------------------------------------------------- AMG d'avant la gamme officielle
mg(L, "Hammer", "W124", "1", "1986-01", "1990-12",
   [("300 E 5.6 AMG 360", "M117-5.6-AMG", 510, {"fin": "1987-12"}), ("300 E 6.0 AMG 385", "M117-6.0-AMG", 566, {"debut": "1987-01"})],
   portes=4, reservoir=70, remarques="Berline W124 « Hammer » et coupé C124 (quelques dizaines d'exemplaires) ; " + ANCIENNE)
mg(L, "E 36", "W124", "2", "1993-06", "1996-06", [("E 36 272", "M104-3.6-AMG", 385)], portes=4, reservoir=70,
   remarques="Berline, Break, Coupé et Cabriolet ; " + ANCIENNE)
mg(L, "E 60", "W124", "2", "1993-06", "1995-06", [("E 60 381", "M119-6.0-AMG", 580)], portes=4, reservoir=70,
   remarques="Berline et Break (ex-500 E 6.0 AMG) ; " + ANCIENNE)
mg(L, "E 50", "W210", "1", "1996-01", "1997-06", [("E 50 347", "M119-5.0-AMG", 480)], portes=4, reservoir=80,
   remarques="Berline (remplacée par l'E 55) ; " + ANCIENNE)
mg(L, "SL 60", "R129", "1", "1993-06", "1998-12", [("SL 60 381", "M119-6.0-AMG", 580)], portes=2, places=2, reservoir=80,
   remarques="Roadster à hard-top ; " + ANCIENNE)

# ---------------------------------------------------------------- Compléments de la gamme
mg(L, "SL 55", "R129", "2", "1999-01", "2001-10", [("SL 55 354", "M113-5.4-AMG", 530)], portes=2, places=2, reservoir=80,
   remarques="Roadster à hard-top ; dates indicatives")
mg(L, "SL 73", "R129", "2", "1999-01", "2001-10", [("SL 73 525", "M120-7.3-AMG", 750)], portes=2, places=2, reservoir=80,
   remarques="Roadster à hard-top, V12 7.3 (produit à quelques dizaines d'exemplaires) ; dates indicatives")
mg(L, "C 30 CDI", "W203", "1", "2002-09", "2004-02", [("C 30 CDI 231", "OM612-3.0-AMG", 540)], portes=4, reservoir=62,
   remarques="Berline, Break et Sport Coupé ; seule AMG diesel")
mg(L, "CLK DTM", "C209", "1", "2004-09", "2006-06", [("CLK DTM 582", "M113-5.4K", 800)], portes=2, places=4, reservoir=62,
   remarques="Série limitée (100 coupés, 80 cabriolets) ; dates indicatives")
mg(L, "SLK 55", "R171", "1", "2006-09", "2008-03", [("SLK 55 Black Series 400", "M113-5.4-AMG", 520)], portes=2, places=2,
   reservoir=70, remarques="SLK 55 Black Series (coupé à toit fixe) ; les SLK 55 de série sont dans mercedes.py")
mg(L, "CLE 53", "C236", "1", "2024-03", None, [("CLE 53 449", "M256-AMG", 560)], portes=2, places=4, reservoir=66,
   remarques="Coupé C236 et Cabriolet A236 (2024-09)")

MOT = Motorisations("Mercedes-AMG", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Mercedes-AMG": L}
MOTEURS = MOT.moteurs()
