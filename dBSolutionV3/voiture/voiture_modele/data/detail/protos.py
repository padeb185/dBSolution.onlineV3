"""Protos (Berlin, groupe Siemens-Schuckert dès 1908, 1898-1926) : générations, phases, motorisations (marché européen) et moteurs liés.
Typ E1 (vainqueur de la course New York-Paris 1908) et Typ C (six cylindres d'après-guerre) ; fusion avec NAG (NAG-Protos). Puissances en ch.
Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "PROTOS-L4-7.2": f("ATM", "ESS", 7.2, "NC", 4, 1500, 900, "SAE30", 7.0, 1000),
    "PROTOS-L4-2.6": f("ATM", "ESS", 2.6, "NC", 4, 2400, 1400, "SAE30", 4.0, 2000),
}
mg = SaisieMoteurs(FAMILLES, "Protos")
L = []
IND = "données indicatives (marque ancienne), à vérifier"
mg(L, "Typ E1", "E1", "1", "1908-01", "1912-12", [("7.2 40", "PROTOS-L4-7.2", 250)], portes=4, places=4, reservoir=90, remarques="Course New York-Paris 1908 ; " + IND)
mg(L, "Typ C", "C", "1", "1920-01", "1926-12", [("2.6 30", "PROTOS-L4-2.6", 110)], portes=4, places=5, reservoir=55, remarques=IND)

MOT = Motorisations("Protos", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Protos": L}
MOTEURS = MOT.moteurs()
