"""Tucker (Tucker Corporation, Chicago, 1947-1948) : Tucker 48 « Torpedo » (51 exemplaires), flat-6 arrière Air Cooled Motors converti au refroidissement
liquide, phare central directionnel « Cyclops Eye ». Puissance brute convertie en ch (× 1,014), marché nord-américain, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "TUCKER-B6-5.5": f("ATM", "ESS", 5.5, "NC", 6, 3200, 2000, "SAE30", 8.0, 3000, a="PLAT"),
}
mg = SaisieMoteurs(FAMILLES, "Tucker")
L = []
mg(L, "48 Torpedo", "48", "1", "1947-06", "1948-12", [("5.5 Flat-6 168", "TUCKER-B6-5.5", 504)], portes=4, places=6, reservoir=76,
   remarques="51 exemplaires, sécurité passive avancée (pare-brise éjectable, habitacle renforcé) ; marché nord-américain ; données indicatives")

MOT = Motorisations("Tucker", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Tucker": L}
MOTEURS = MOT.moteurs()
