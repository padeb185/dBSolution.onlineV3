"""Vector (Vector Aeromotive, Wilmington, Californie, 1989-1999) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
W8 (V8 biturbo Rodeck, 22 exemplaires) et M12 (sur base Lamborghini Diablo, V12 repris de lamborghini.py, même code).
Prototypes Avtech WX-3 et WX-8 non produits (non saisis). Puissances hp converties en ch (× 1,014), données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .lamborghini import FAMILLES as FAMILLES_LAMBO

FAMILLES = {
    "VECTOR-V8-6.0TT": f("TURBO", "ESS", 6.0, "CHAINE", 8, 5700, 4900, "20W50", 9.0, 5000, a="V"),
    "LAMBO-V12-5.7": FAMILLES_LAMBO["LAMBO-V12-5.7"],
}
mg = SaisieMoteurs(FAMILLES, "Vector", lambda fam: "Lamborghini" if fam.startswith("LAMBO") else "Vector")
L = []
IND = "marché nord-américain ; très petite série, données indicatives"
mg(L, "W8", "W8", "1", "1989-01", "1993-12", [("6.0 V8 Biturbo 634", "VECTOR-V8-6.0TT", 881)], portes=2, places=2, reservoir=106, remarques="Supercar en composite et nid d'abeille aluminium, 22 exemplaires ; " + IND)
mg(L, "M12", "M12", "1", "1996-01", "1999-12", [("5.7 V12 492", "LAMBO-V12-5.7", 580)], portes=2, places=2, reservoir=100, remarques="Base mécanique Lamborghini Diablo (période Megatech), 14 exemplaires ; " + IND)

MOT = Motorisations("Vector", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Vector": L}
MOTEURS = MOT.moteurs()
