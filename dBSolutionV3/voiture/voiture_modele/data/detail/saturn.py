"""Saturn (Saturn Corporation, General Motors, Spring Hill, Tennessee, 1985-2010) : générations, phases, motorisations (marché nord-américain)
et moteurs liés. S-Series (SL, SC, SW), L-Series, Ion, Vue, Relay, Aura, Sky, Outlook et Astra (Opel Astra H importée).
Moteurs GM repris de buick.py, Opel de opel.py et Honda J35 d'acura.py (mêmes codes) ; moteurs Saturn ajoutés. Puissances hp converties en ch (× 1,014).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .buick import FAMILLES as FAMILLES_BUICK
from .opel import FAMILLES as FAMILLES_OPEL
from .acura import FAMILLES as FAMILLES_ACURA

FAMILLES = {
    "SATURN-1.9": f("ATM", "ESS", 1.9, "CHAINE", 4, 5000, 2400, "5W30", 4.3, 8000),
    "SATURN-1.9-DOHC": f("ATM", "ESS", 1.9, "CHAINE", 4, 5600, 4800, "5W30", 4.3, 8000),
    "LSJ-2.0SC": f("TURBO", "ESS", 2.0, "CHAINE", 4, 5600, 4400, "5W30", 4.7, 8000),
    "FAM2-2.2": FAMILLES_OPEL["FAM2-2.2"], "FAM2-1.8-16V": FAMILLES_OPEL["FAM2-1.8-16V"], "X30XE-3.0V6": FAMILLES_OPEL["X30XE-3.0V6"],
    "GM-2.4": FAMILLES_BUICK["GM-2.4"], "GM-2.4-EASSIST": FAMILLES_BUICK["GM-2.4-EASSIST"], "GM-2.0T": FAMILLES_BUICK["GM-2.0T"],
    "GM-3.5": FAMILLES_BUICK["GM-3.5"], "GM-3.6": FAMILLES_BUICK["GM-3.6"], "GM-3.9": FAMILLES_BUICK["GM-3.9"],
    "J35": FAMILLES_ACURA["J35"],
}
def motoriste(fam):
    if fam.startswith(("FAM2", "X30XE")):
        return "Opel"
    if fam == "J35":
        return "Honda"
    return "Saturn" if fam.startswith(("SATURN", "LSJ")) else "General Motors"


mg = SaisieMoteurs(FAMILLES, "Saturn", motoriste)
L = []
IND = "marché nord-américain"
mg(L, "S-Series", "S-Series", "1", "1990-07", "1995-12", [("1.9 86", "SATURN-1.9", 154), ("1.9 DOHC 126", "SATURN-1.9-DOHC", 165)], portes=4, places=5, reservoir=48,
   remarques="SL berline, SC coupé, SW break (1993-), carrosserie en polymère ; " + IND)
mg(L, "S-Series", "S-Series", "2", "1996-01", "2002-12", [("1.9 101", "SATURN-1.9", 155), ("1.9 DOHC 126", "SATURN-1.9-DOHC", 165)], portes=4, places=5, reservoir=46,
   remarques="SC coupé à troisième porte (1999-) ; " + IND)
mg(L, "L-Series", "L-Series", "1", "1999-07", "2005-06", [("2.2 139", "FAM2-2.2", 193), ("3.0 V6 185", "X30XE-3.0V6", 258)], portes=4, places=5, reservoir=49,
   remarques="LS berline, LW break, plateforme Opel Vectra B allongée ; " + IND)
mg(L, "Ion", "Ion", "1", "2002-09", "2007-06", [("2.2 142", "FAM2-2.2", 197), ("2.4 172", "GM-2.4", 220, {"debut": "2006-01"}),
   ("Red Line 2.0 Compresseur 208", "LSJ-2.0SC", 271, {"debut": "2004-01"})], portes=4, places=5, reservoir=50, remarques="Berline et Quad Coupe à portes antagonistes ; " + IND)
mg(L, "Vue", "Vue", "1", "2001-07", "2007-12", [("2.2 145", "FAM2-2.2", 206), ("3.0 V6 184", "X30XE-3.0V6", 258, {"fin": "2003-12"}), ("3.5 V6 253", "J35", 329, {"debut": "2004-01"}),
   ("Green Line 2.4 172", "GM-2.4-EASSIST", 220, {"debut": "2007-01"})], portes=5, places=5, reservoir=62, remarques="Dont Red Line (3.5 Honda) ; " + IND)
mg(L, "Vue", "Vue", "2", "2007-07", "2010-06", [("2.4 171", "GM-2.4", 222), ("3.5 V6 225", "GM-3.5", 298), ("3.6 V6 260", "GM-3.6", 339),
   ("Green Line 2.4 172", "GM-2.4-EASSIST", 220, {"debut": "2008-07"})], portes=5, places=5, reservoir=70, remarques="Opel Antara rebadgée ; " + IND)
mg(L, "Relay", "Relay", "1", "2004-07", "2007-06", [("3.5 V6 203", "GM-3.5", 298), ("3.9 V6 243", "GM-3.9", 325, {"debut": "2005-07"})], portes=5, places=7, reservoir=76,
   remarques="Monospace, jumeau des Chevrolet Uplander et Pontiac Montana SV6 ; " + IND)
mg(L, "Aura", "Aura", "1", "2006-07", "2009-12", [("3.5 V6 227", "GM-3.5", 298), ("XR 3.6 V6 256", "GM-3.6", 339), ("2.4 171", "GM-2.4", 222, {"debut": "2007-07"}),
   ("Green Line 2.4 166", "GM-2.4-EASSIST", 220, {"debut": "2007-01"})], portes=4, places=5, reservoir=61, remarques="Plateforme Epsilon (Opel Vectra C) ; " + IND)
mg(L, "Sky", "Sky", "1", "2006-07", "2009-12", [("2.4 179", "GM-2.4", 225), ("Red Line 2.0 Turbo 264", "GM-2.0T", 353, {"debut": "2007-01"})], portes=2, places=2, reservoir=51,
   remarques="Roadster, jumeau des Pontiac Solstice et Opel GT ; " + IND)
mg(L, "Outlook", "Outlook", "1", "2006-10", "2010-03", [("3.6 V6 274", "GM-3.6", 336, {"fin": "2008-12"}), ("3.6 V6 285", "GM-3.6", 343, {"debut": "2009-01"})], portes=5, places=8, reservoir=83,
   remarques="SUV 7/8 places Lambda, jumeau des GMC Acadia et Buick Enclave ; " + IND)
mg(L, "Astra", "Astra", "1", "2007-10", "2009-12", [("1.8 140", "FAM2-1.8-16V", 175)], portes=5, places=5, reservoir=52, remarques="Opel Astra H importée de Belgique (Anvers), trois et cinq portes ; " + IND)

MOT = Motorisations("Saturn", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Saturn": L}
MOTEURS = MOT.moteurs()
