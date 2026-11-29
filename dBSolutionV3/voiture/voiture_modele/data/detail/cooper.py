"""Cooper Car Company (Surbiton, 1946-1969) : F3 500, puis F2 et F1 à moteur arrière (T43 à T86). Titres pilotes et constructeurs 1959 et 1960 (Jack Brabham).
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-CLIMAX-FPF-1.5": f("ATM", "ESS", 1.5, "NC", 4, 7300, 5500, "20W50", 5.0, 500, a="EN_LIGNE"),
    "F1-CLIMAX-FPF-2.5": f("ATM", "ESS", 2.5, "NC", 4, 6750, 5000, "20W50", 6.0, 500, a="EN_LIGNE"),
    "F1-CLIMAX-FWMV-1.5": f("ATM", "ESS", 1.5, "NC", 8, 10500, 8000, "20W50", 9.0, 500, a="V"),
    "F1-JAP-0.5": f("ATM", "ESS", 0.5, "NC", 1, 6000, 5000, "SAE40", 3.0, 500, a="EN_LIGNE"),
    "F1-MASERATI-V12-3.0": f("ATM", "ESS", 3.0, "NC", 12, 9500, 7500, "20W50", 9.0, 500, a="V"),
}
MOTORISTES = {"F1-CLIMAX-FPF-1.5": "Coventry Climax", "F1-CLIMAX-FPF-2.5": "Coventry Climax", "F1-CLIMAX-FWMV-1.5": "Coventry Climax", "F1-JAP-0.5": "JAP / Norton", "F1-MASERATI-V12-3.0": "Maserati"}
mg = SaisieMoteurs(FAMILLES, "Cooper", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "500 Mk", "Formule 3 500", "1", "1946-01", "1959-12", [("0.5 monocylindre JAP / Norton 50", "F1-JAP-0.5", 45)], portes=0, places=1, reservoir=25, remarques="Monoplaces de Formule 3 500 cm³ à moteur arrière (moto JAP / Norton), base de la révolution du moteur arrière ; " + COURSE)
mg(L, "T43 / T45", "Climax F2", "1", "1957-01", "1958-12", [("1.5 L4 Climax FPF 141", "F1-CLIMAX-FPF-1.5", 141), ("2.0 L4 Climax FPF 180", "F1-CLIMAX-FPF-2.5", 216)], portes=0, places=1, reservoir=100, remarques="Formule 2 et F1 ; première victoire d'une F1 à moteur arrière (Moss, Argentine 1958) ; " + F1)
mg(L, "T51 / T53", "Climax 2,5 litres", "1", "1959-01", "1960-12", [("2.5 L4 Climax FPF 240", "F1-CLIMAX-FPF-2.5", 288)], portes=0, places=1, reservoir=150, remarques="Titres pilotes (Jack Brabham) et constructeurs 1959 et 1960 ; " + F1)
mg(L, "T55 / T77", "Climax 1,5 litre", "1", "1961-01", "1965-12", [("1.5 V8 Climax FWMV 190", "F1-CLIMAX-FWMV-1.5", 162)], portes=0, places=1, reservoir=140, remarques="Victoire au GP de Monaco 1962 (McLaren) ; " + F1)
mg(L, "T81 / T86", "Maserati V12", "1", "1966-01", "1968-12", [("3.0 V12 Maserati 360", "F1-MASERATI-V12-3.0", 306)], portes=0, places=1, reservoir=180, remarques="Victoires au Mexique 1966 (Surtees) et en Afrique du Sud 1967 (Rodríguez) ; " + F1)

MOT = Motorisations("Cooper", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Cooper": L}
MOTEURS = MOT.moteurs()
