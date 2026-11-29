"""Saxon (Saxon Motor Car Company, Detroit, 1913-1923) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Model A (petit roadster quatre cylindres) et Six (six cylindres Continental). Puissances brutes converties en ch (× 1,014).
Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "SAXON-L4-1.6": f("ATM", "ESS", 1.6, "NC", 4, 2000, 1200, "SAE30", 3.0, 2000),
    "SAXON-L6-2.9": f("ATM", "ESS", 2.9, "NC", 6, 2400, 1200, "SAE30", 5.0, 3000),
}
mg = SaisieMoteurs(FAMILLES, "Saxon", lambda fam: "Continental" if "L6" in fam else "Saxon")
L = []
IND = "marché nord-américain ; données indicatives (marque ancienne), à vérifier"
mg(L, "Model A", "Model A", "1", "1914-01", "1915-12", [("1.6 12", "SAXON-L4-1.6", 50)], portes=2, places=2, reservoir=30, remarques="Roadster économique ; " + IND)
mg(L, "Six", "Six", "1", "1915-01", "1922-12", [("2.9 L6 28", "SAXON-L6-2.9", 120)], portes=4, places=5, reservoir=50, remarques="Torpédo ; " + IND)

MOT = Motorisations("Saxon", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Saxon": L}
MOTEURS = MOT.moteurs()
