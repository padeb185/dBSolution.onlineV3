"""Rezvani (Rezvani Motors, Irvine, Californie, 2014-) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Beast (roadster sur base Ariel Atom, 2014-2017, puis Beast sur base Chevrolet Corvette C8, 2024-), Tank (sur base Jeep Wrangler JK puis JL, 2017-),
Hercules 6x6 (sur base Jeep Gladiator, 2020-), Vengeance (sur base Cadillac Escalade, 2022-) et Arsenal (2024-). Knight (base Lamborghini Urus)
et RR1 (base Porsche 911) non saisis (conversions à l'unité). Moteurs Chrysler repris de dodge.py et jeep.py, Honda de honda.py,
GM de chevrolet.py et cadillac.py (mêmes codes) ; versions préparées Rezvani ajoutées. Puissances hp converties en ch (× 1,014). Données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .dodge import FAMILLES as FAMILLES_DODGE
from .jeep import FAMILLES as FAMILLES_JEEP
from .honda import FAMILLES as FAMILLES_HONDA
from .chevrolet import FAMILLES as FAMILLES_CHEV
from .cadillac import FAMILLES as FAMILLES_CAD

FAMILLES = {
    "PENTASTAR-3.6": FAMILLES_DODGE["PENTASTAR-3.6"], "HEMI-6.4": FAMILLES_DODGE["HEMI-6.4"], "HELLCAT-6.2SC": FAMILLES_DODGE["HELLCAT-6.2SC"],
    "VM-3.0CRD": FAMILLES_JEEP["VM-3.0CRD"], "K24": FAMILLES_HONDA["K24"], "LT2-6.2": FAMILLES_CHEV["LT2-6.2"], "L86-6.2": FAMILLES_CAD["L86-6.2"],
    "REZVANI-K24-2.4SC": f("TURBO", "ESS", 2.4, "CHAINE", 4, 7000, 5000, "5W30", 4.2, 8000),
    "REZVANI-2.5T": f("TURBO", "ESS", 2.5, "CHAINE", 4, 7500, 5000, "5W40", 4.5, 8000),
    "REZVANI-V8-7.0SC": f("TURBO", "ESS", 7.0, "CHAINE", 8, 6300, 4500, "0W40", 6.6, 8000, a="V"),
    "REZVANI-LT2-6.2TT": f("TURBO", "ESS", 6.2, "CHAINE", 8, 6500, 4500, "0W40", 7.6, 8000, a="V"),
    "REZVANI-L86-6.2SC": f("TURBO", "ESS", 6.2, "CHAINE", 8, 6200, 4000, "0W40", 7.6, 8000, a="V"),
}
def motoriste(fam):
    if fam.startswith(("PENTASTAR", "HEMI", "HELLCAT")):
        return "Chrysler"
    if fam.startswith("VM"):
        return "VM Motori"
    if fam.startswith("K24"):
        return "Honda"
    if fam.startswith("LT2"):
        return "Chevrolet"
    if fam.startswith("L86"):
        return "Cadillac"
    return "Rezvani"


mg = SaisieMoteurs(FAMILLES, "Rezvani", motoriste)
L = []
IND = "marché nord-américain (non commercialisé en Europe) ; petite série sur base de grande série, données indicatives"
mg(L, "Beast", "Beast", "1", "2014-06", "2017-12", [("2.4 319", "K24", 230, {"fin": "2015-12"}), ("Alpha 2.4 Compresseur 507", "REZVANI-K24-2.4SC", 488),
   ("X 2.5 Turbo 710", "REZVANI-2.5T", 610, {"debut": "2016-06"})], portes=0, places=2, reservoir=40,
   remarques="Roadster sans portes sur châssis Ariel Atom, carrosserie carbone ; Beast X « Blackbird » de 700 hp ; " + IND)
mg(L, "Beast", "Beast", "2", "2024-01", None, [("6.2 V8 573", "LT2-6.2", 650), ("6.2 V8 Biturbo 1014", "REZVANI-LT2-6.2TT", 1250)], portes=2, places=2, reservoir=70,
   remarques="Supercar sur base Chevrolet Corvette C8, jusqu'à 1 000 hp ; " + IND)
mg(L, "Tank", "Tank", "1", "2017-01", "2018-12", [("3.6 V6 289", "PENTASTAR-3.6", 353, {"debut": "2017-11"}), ("6.4 V8 507", "HEMI-6.4", 644), ("6.2 V8 Compresseur 717", "HELLCAT-6.2SC", 881)],
   portes=5, places=5, reservoir=85, remarques="Base Jeep Wrangler JK Unlimited, version blindée Military Edition ; " + IND)
mg(L, "Tank", "Tank", "2", "2019-01", None, [("3.6 V6 289", "PENTASTAR-3.6", 353), ("3.0 EcoDiesel 264", "VM-3.0CRD", 599, {"fin": "2023-06"}), ("6.4 V8 507", "HEMI-6.4", 644),
   ("6.2 V8 Compresseur 717", "HELLCAT-6.2SC", 881, {"fin": "2025-12"}), ("7.0 V8 Compresseur 1014", "REZVANI-V8-7.0SC", 1150, {"debut": "2026-01"})],
   portes=5, places=5, reservoir=81, remarques="Base Jeep Wrangler JL Unlimited, V8 1 000 hp proposé à partir du millésime 2026 ; " + IND)
mg(L, "Hercules", "Hercules 6x6", "1", "2020-11", None, [("3.6 V6 289", "PENTASTAR-3.6", 353), ("3.0 EcoDiesel 264", "VM-3.0CRD", 599, {"fin": "2023-06"}), ("6.4 V8 507", "HEMI-6.4", 644),
   ("7.0 V8 Compresseur 1318", "REZVANI-V8-7.0SC", 1500)], portes=4, places=5, reservoir=83,
   remarques="Pick-up 6x6 sur base Jeep Gladiator, V8 Demon réalésé à 7,0 L de 1 300 hp, Military Edition blindée ; " + IND)
mg(L, "Vengeance", "Vengeance", "1", "2022-01", None, [("6.2 V8 426", "L86-6.2", 623), ("6.2 V8 Compresseur 811", "REZVANI-L86-6.2SC", 950)], portes=5, places=7, reservoir=91,
   remarques="SUV 7 places sur base Cadillac Escalade, blindage optionnel ; " + IND)
mg(L, "Arsenal", "Arsenal", "1", "2024-01", None, [("6.2 V8 426", "L86-6.2", 623), ("6.2 V8 Compresseur 710", "REZVANI-L86-6.2SC", 880)], portes=5, places=7, reservoir=91,
   remarques="SUV blindé (100 exemplaires annoncés) sur base Cadillac Escalade, diesel 3.0 non saisi ; " + IND)

MOT = Motorisations("Rezvani", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Rezvani": L}
MOTEURS = MOT.moteurs()
