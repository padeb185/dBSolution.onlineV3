"""Cunningham (voitures de course de Briggs Cunningham) : générations, phases, motorisations et moteurs liés.
C-2R (1951), C-5R (3e au Mans 1953) et C-6R (1955, moteur Offenhauser). Complète cunningham.py (C-3, C-4R). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "CUNNINGHAM-HEMI-5.4": f("ATM", "ESS", 5.4, "NC", 8, 5200, 3500, "SAE30", 7.0, 500, a="V"),
    "OFFENHAUSER-3.0": f("ATM", "ESS", 3.0, "CHAINE", 4, 6500, 5000, "SAE40", 8.0, 500),
}
mg = SaisieMoteurs(FAMILLES, "Chrysler", lambda fam: "Offenhauser" if fam.startswith("OFFEN") else "Chrysler")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "C-2R", "C-2R", "1", "1951-01", "1951-12", [("5.4 V8 Hemi 270", "CUNNINGHAM-HEMI-5.4", 450)], portes=0, places=2, reservoir=180, remarques="Le Mans 1951 ; " + COURSE)
mg(L, "C-5R", "C-5R", "1", "1953-01", "1953-12", [("5.4 V8 Hemi 314", "CUNNINGHAM-HEMI-5.4", 480)], portes=0, places=2, reservoir=180, remarques="3e aux 24 Heures du Mans 1953 ; " + COURSE)
mg(L, "C-6R", "C-6R", "1", "1955-01", "1955-12", [("3.0 Offenhauser 270", "OFFENHAUSER-3.0", 330)], portes=0, places=2, reservoir=150, remarques="Dernière Cunningham de course ; " + COURSE)

MOT = Motorisations("Chrysler", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Cunningham": L}
MOTEURS = MOT.moteurs()
