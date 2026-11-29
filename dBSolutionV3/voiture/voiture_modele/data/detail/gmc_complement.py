"""GMC (complément) : Jimmy (K5 et S-15), Sonoma, Safari, Caballero et camping-car GMC Motorhome. Moteurs GM repris de chevrolet.py, oldsmobile.py,
buick.py et checker.py (mêmes codes) ; V8 Oldsmobile 455 ajouté. Puissances nettes converties en ch (× 1,014). Marché nord-américain, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .chevrolet import FAMILLES as FAMILLES_CHEV
from .oldsmobile import FAMILLES as FAMILLES_OLDS
from .buick import FAMILLES as FAMILLES_BUICK
from .checker import FAMILLES as FAMILLES_CHECKER

FAMILLES = {
    "SBC-5.7": FAMILLES_CHEV["SBC-5.7"], "VORTEC-4.3": FAMILLES_OLDS["VORTEC-4.3"], "GM-3800": FAMILLES_BUICK["GM-3800"], "SBC-5.0": FAMILLES_CHECKER["SBC-5.0"],
    "OLDS-V8-7.5": f("ATM", "ESS", 7.5, "NC", 8, 3600, 2400, "10W40", 4.7, 5000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "General Motors")
L = []
NA = "marché nord-américain ; données indicatives"
mg(L, "Jimmy", "K5", "1", "1969-09", "1991-12", [("5.7 V8 147", "SBC-5.7", 339), ("5.0 V8 157", "SBC-5.0", 325, {"debut": "1977-01"})], portes=3, places=5, reservoir=95, remarques="Grand Jimmy (jumeau du K5 Blazer) ; " + NA)
mg(L, "Jimmy", "S-15", "1", "1982-09", "2005-12", [("4.3 V6 162", "VORTEC-4.3", 312, {"fin": "1994-12"}), ("4.3 V6 193", "VORTEC-4.3", 339, {"debut": "1995-01"})], portes=5, places=5, reservoir=72,
   remarques="S-15 Jimmy puis Jimmy compact (jumeau du S-10 Blazer), dont Typhoon dans gmc.py ; " + NA)
mg(L, "Sonoma", "GMT325", "1", "1990-09", "2004-12", [("4.3 V6 162", "VORTEC-4.3", 312, {"fin": "1994-12"}), ("4.3 V6 193", "VORTEC-4.3", 339, {"debut": "1995-01"})], portes=2, places=3, reservoir=72,
   remarques="Pick-up compact (jumeau du S-10), Syclone dans gmc.py ; " + NA)
mg(L, "Safari", "M-body", "1", "1984-09", "2005-05", [("4.3 V6 193", "VORTEC-4.3", 339)], portes=4, places=8, reservoir=95, remarques="Monospace et fourgon (jumeau de l'Astro) ; " + NA)
mg(L, "Caballero", "G-body", "1", "1977-10", "1987-12", [("3.8 V6 112", "GM-3800", 258), ("5.0 V8 157", "SBC-5.0", 325)], portes=2, places=3, reservoir=68, remarques="Coupé utilitaire (jumeau de l'El Camino) ; " + NA)
mg(L, "Motorhome", "Motorhome", "1", "1972-09", "1978-12", [("7.5 V8 Oldsmobile 253", "OLDS-V8-7.5", 500)], portes=2, places=6, reservoir=190, remarques="Camping-car monocorps à traction avant ; " + NA)

MOT = Motorisations("General Motors", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"GMC": L}
MOTEURS = MOT.moteurs()
