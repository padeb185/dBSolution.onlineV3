"""Riker (Riker Electric Motor/Vehicle Company, Brooklyn puis Elizabeth, New Jersey, 1897-1902) : générations, phases, motorisations
(marché nord-américain) et moteurs liés. Electric Victoria (voiture électrique de ville) et Electric Torpedo (record de vitesse électrique, 1901).
Batteries plomb-acide ; capacités non connues. Désignations et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f

FAMILLES = {
    "RIKER-EV": electrique(),
}
mg = SaisieMoteurs(FAMILLES, "Riker")
L = []
IND = "marché nord-américain ; données indicatives (marque ancienne), à vérifier"
mg(L, "Electric Victoria", "Victoria", "1", "1897-01", "1900-12", [("Électrique 3", "RIKER-EV", 30)], portes=0, places=2, reservoir=0, remarques="Voiture électrique de ville, batteries plomb-acide ; " + IND)
mg(L, "Electric Torpedo", "Torpedo", "1", "1901-01", "1901-12", [("Électrique Record 5", "RIKER-EV", 50)], portes=0, places=2, reservoir=0,
   remarques="Voiture de record électrique (Andrew Riker, mille en 63 s à Coney Island), non homologuée route ; " + IND)

MOT = Motorisations("Riker", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Riker": L}
MOTEURS = MOT.moteurs()
