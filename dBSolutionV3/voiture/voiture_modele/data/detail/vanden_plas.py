"""Vanden Plas (Kingsbury, Londres ; marque de luxe de BMC puis British Leyland, 1957-1980) : générations, phases, motorisations (marché européen) et moteurs liés.
Princess 3-Litre, Princess 4 Litre (limousine Austin), Princess 4 Litre R (six cylindres Rolls-Royce), Princess 1100 / 1300 (ADO16) et 1500 (Allegro).
Moteurs BMC A et E repris d'innocenti.py et mg.py (mêmes codes) ; moteurs C, D et Rolls-Royce FB60 ajoutés. L'activité de carrossier d'avant-guerre
(torpédos sur châssis divers) n'est pas saisie. Puissances en ch, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .innocenti import FAMILLES as FAMILLES_INN

FAMILLES = {
    "BMC-A-1.1": FAMILLES_INN["BMC-A-1.1"], "BMC-A-1.3": FAMILLES_INN["BMC-A-1.3"], "BMC-E-1.5": FAMILLES_INN["BMC-E-1.5"],
    "BMC-C-2.9": f("ATM", "ESS", 2.9, "CHAINE", 6, 4750, 2750, "20W50", 6.5, 5000),
    "AUSTIN-D-4.0": f("ATM", "ESS", 4.0, "CHAINE", 6, 4000, 2000, "20W50", 7.0, 5000),
    "RR-FB60-3.9": f("ATM", "ESS", 3.9, "CHAINE", 6, 4800, 3000, "20W50", 7.0, 5000),
}
mg = SaisieMoteurs(FAMILLES, "BMC", lambda fam: "Rolls-Royce" if fam.startswith("RR") else "BMC")
L = []
IND = "données indicatives"
mg(L, "Princess 3-Litre", "Princess 3-Litre", "1", "1959-08", "1964-12", [("2.9 L6 109", "BMC-C-2.9", 220), ("2.9 L6 122", "BMC-C-2.9", 230, {"debut": "1961-10"})], portes=4, places=5, reservoir=73,
   remarques="Berline Farina (base Austin A99/A110) ; " + IND)
mg(L, "Princess 4 Litre", "Princess 4 Litre", "1", "1957-01", "1968-12", [("4.0 L6 122", "AUSTIN-D-4.0", 270)], portes=4, places=7, reservoir=73,
   remarques="Limousine (ex-Austin Princess), poursuivie comme Daimler DS420 ; " + IND)
mg(L, "Princess 4 Litre R", "Princess 4 Litre R", "1", "1964-08", "1968-12", [("3.9 L6 177", "RR-FB60-3.9", 295)], portes=4, places=5, reservoir=73,
   remarques="Six cylindres Rolls-Royce FB60, seule voiture de série à moteur Rolls-Royce hors marques du groupe ; " + IND)
mg(L, "Princess 1100", "ADO16", "1", "1963-10", "1974-12", [("1.1 56", "BMC-A-1.1", 84), ("1300 1.3 65", "BMC-A-1.3", 98, {"debut": "1967-10"})], portes=4, places=5, reservoir=36,
   remarques="Version luxe de l'Austin/Morris 1100, puis 1300 ; " + IND)
mg(L, "1500", "Allegro", "1", "1974-10", "1980-12", [("1.5 69", "BMC-E-1.5", 112)], portes=4, places=5, reservoir=48, remarques="Version luxe de l'Austin Allegro, dont 1.7 ; " + IND)

MOT = Motorisations("BMC", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Vanden Plas": L}
MOTEURS = MOT.moteurs()
