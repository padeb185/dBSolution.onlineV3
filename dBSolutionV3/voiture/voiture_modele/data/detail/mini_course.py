"""Mini (voitures de course et de rallye) : Mini Cooper S de rallye (Monte-Carlo 1964, 1965 et 1967), Mini John Cooper Works WRC (2011-2012),
Mini All4 Racing et John Cooper Works Buggy / Rally (Dakar, X-raid, victoires 2012-2015, 2020-2021). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "BMC-A-1.3-RALLYE": f("ATM", "ESS", 1.3, "CHAINE", 4, 7000, 5000, "20W50", 4.5, 500),
    "MINI-WRC-1.6T": f("TURBO", "ESS", 1.6, "CHAINE", 4, 7500, 5000, "10W60", 5.0, 500),
    "BMW-N57-3.0D-DAKAR": f("TURBO", "DSL", 3.0, "CHAINE", 6, 4500, 2000, "5W30", 8.0, 1000),
}
mg = SaisieMoteurs(FAMILLES, "Mini", lambda fam: "BMC" if fam.startswith("BMC") else ("BMW" if fam.startswith("BMW") else "Mini"))
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Cooper S rallye", "Mk1", "R", "1963-01", "1967-12", [("1.3 Cooper S 110", "BMC-A-1.3-RALLYE", 120)], portes=2, places=2, reservoir=50,
   remarques="Victoires au Monte-Carlo 1964 (Paddy Hopkirk), 1965 et 1967 ; " + RALLYE)
mg(L, "John Cooper Works WRC", "R60", "R", "2011-01", "2012-12", [("1.6 Turbo 300", "MINI-WRC-1.6T", 420)], portes=5, places=2, reservoir=80, remarques="WRC (Prodrive) ; " + RALLYE)
mg(L, "All4 Racing / JCW Rally", "Dakar", "R", "2011-01", "2023-12", [("3.0 D Biturbo 340", "BMW-N57-3.0D-DAKAR", 800)], portes=5, places=2, reservoir=400,
   remarques="Rallye-raid X-raid (All4 Racing, JCW Rally, JCW Buggy), victoires au Dakar 2012-2015 et 2020-2021 ; " + RALLYE)

MOT = Motorisations("Mini", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Mini": L}
MOTEURS = MOT.moteurs()
