"""Hudson (voitures de course) : « Fabulous Hudson Hornet » de NASCAR (titres 1951-1954, six cylindres Twin H-Power). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "HUDSON-L6-5.0-NASCAR": f("ATM", "ESS", 5.0, "NC", 6, 4500, 2600, "SAE30", 7.0, 500),
}
mg = SaisieMoteurs(FAMILLES, "Hudson")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Hornet NASCAR", "Hornet", "C", "1951-01", "1954-12", [("5.0 L6 Twin H 210", "HUDSON-L6-5.0-NASCAR", 400)], portes=2, places=1, reservoir=76,
   remarques="Titres NASCAR 1951-1954 (Herb Thomas, Tim Flock) ; " + COURSE)

MOT = Motorisations("Hudson", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Hudson": L}
MOTEURS = MOT.moteurs()
