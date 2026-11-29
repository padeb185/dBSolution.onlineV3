"""Buick (complément) : Regal G-body (1978-1987) dont Grand National et GNX turbo, et prototypes Buick V6 d'Indianapolis.
Complète buick.py (Regal W-body et suivantes). Puissances SAE nettes en hp converties en ch (× 1,014), marché nord-américain.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "BUICK-V6-3.8": f("ATM", "ESS", 3.8, "CHAINE", 6, 4000, 2000, "10W30", 4.3, 5000, a="V"),
    "BUICK-V6-3.8T": f("TURBO", "ESS", 3.8, "CHAINE", 6, 4400, 3000, "10W30", 4.3, 5000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Buick")
L = []
NA = "marché nord-américain"
mg(L, "Regal", "G-body", "1", "1977-10", "1987-12", [("3.8 V6 112", "BUICK-V6-3.8", 197), ("Turbo 3.8 V6 Turbo 172", "BUICK-V6-3.8T", 373, {"debut": "1978-01", "fin": "1983-12"}),
   ("Grand National 3.8 V6 Turbo 203", "BUICK-V6-3.8T", 407, {"debut": "1984-01", "fin": "1985-12"}), ("Grand National 3.8 V6 Turbo SFI 248", "BUICK-V6-3.8T", 481, {"debut": "1986-01"}),
   ("GNX 3.8 V6 Turbo 280", "BUICK-V6-3.8T", 488, {"debut": "1987-01"})], portes=2, places=5, reservoir=68,
   remarques="Coupé et berline, Grand National noir et GNX (547 ex., 1987) ; " + NA)

MOT = Motorisations("Buick", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Buick": L}
MOTEURS = MOT.moteurs()
