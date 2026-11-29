"""Dodge (complément des modèles nord-américains) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Coronet (dont Super Bee), Charger de première à troisième génération (dont Charger Daytona 1969), Challenger E-body, Dart (1960-1976), Polara / Monaco,
Aspen, Omni (dont GLH-S), Aries, Daytona, Shadow, Spirit, Stealth, Intrepid, Stratus, Dakota et Magnum. Moteurs Chrysler repris de plymouth.py, chrysler.py,
dodge.py et jeep.py (mêmes codes) ; moteurs complémentaires ajoutés. Puissances brutes jusqu'en 1971, nettes ensuite, converties en ch (× 1,014).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .plymouth import FAMILLES as FAMILLES_PLY
from .chrysler import FAMILLES as FAMILLES_CHR
from .dodge import FAMILLES as FAMILLES_DODGE
from .jeep import FAMILLES as FAMILLES_JEEP

FAMILLES = {
    **{k: FAMILLES_PLY[k] for k in ("HEMI-7.0", "RB-7.2", "LA-5.2", "LA-5.9", "B-6.3", "SLANT6-3.7", "K-2.2")},
    **{k: FAMILLES_CHR[k] for k in ("K-2.5", "EGA-3.3", "MITSU-3.0", "NEON-2.0", "K-2.5T")},
    **{k: FAMILLES_DODGE[k] for k in ("EGJ-3.5", "EER-2.7", "HEMI-5.7", "HEMI-6.1")},
    "MAGNUM-5.2": FAMILLES_JEEP["MAGNUM-5.2"], "MAGNUM-5.9": FAMILLES_JEEP["MAGNUM-5.9"], "POWERTECH-4.7": FAMILLES_JEEP["POWERTECH-4.7"],
    "LA-5.6": f("ATM", "ESS", 5.6, "NC", 8, 5000, 3200, "10W40", 4.7, 5000, a="V"),
    "VW-1.7-OMNI": f("ATM", "ESS", 1.7, "COURROIE", 4, 5200, 2800, "10W40", 3.8, 5000),
    "K-2.2T": f("TURBO", "ESS", 2.2, "COURROIE", 4, 5300, 3200, "10W30", 4.0, 5000),
    "MITSU-3.0TT": f("TURBO", "ESS", 3.0, "COURROIE", 6, 6000, 2500, "10W30", 4.3, 5000, a="V"),
    "CHR-2.5-V6": f("ATM", "ESS", 2.5, "COURROIE", 6, 5800, 4350, "5W30", 4.3, 5000, a="V"),
    "LH-3.9-V6": f("ATM", "ESS", 3.9, "NC", 6, 4400, 2800, "10W30", 4.3, 5000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Dodge", lambda fam: "Mitsubishi" if fam.startswith("MITSU") else ("Volkswagen" if fam.startswith("VW") else "Chrysler"))
L = []
NA = "marché nord-américain ; données indicatives"
mg(L, "Coronet", "B-body", "1", "1964-09", "1976-12", [("5.2 V8 233", "LA-5.2", 461), ("6.3 V8 335", "B-6.3", 576), ("R/T 7.2 V8 380", "RB-7.2", 651, {"debut": "1967-01"}),
   ("7.0 Hemi 431", "HEMI-7.0", 664, {"debut": "1966-01", "fin": "1971-12"})], portes=4, places=6, reservoir=72, remarques="Dont Coronet R/T et Super Bee (1968-1971) ; " + NA)
mg(L, "Charger", "B-body", "1", "1965-09", "1974-12", [("5.2 V8 233", "LA-5.2", 461), ("6.3 V8 335", "B-6.3", 576), ("R/T 7.2 V8 380", "RB-7.2", 651, {"debut": "1967-01"}),
   ("7.0 Hemi 431", "HEMI-7.0", 664, {"fin": "1971-12"})], portes=2, places=4, reservoir=72, remarques="Fastback (1966-1967), « Coke bottle » (1968-1970), puis 1971-1974 ; " + NA)
mg(L, "Charger", "B-body", "D", "1969-01", "1969-12", [("Daytona 7.2 V8 380", "RB-7.2", 651), ("Daytona 7.0 Hemi 431", "HEMI-7.0", 664)], portes=2, places=4, reservoir=72,
   remarques="Charger Daytona à aileron et nez profilé (homologation NASCAR, 503 ex.) ; " + NA)
mg(L, "Challenger", "E-body", "1", "1969-09", "1974-04", [("5.2 V8 233", "LA-5.2", 461), ("T/A 5.6 V8 Six Pack 294", "LA-5.6", 461, {"debut": "1970-01", "fin": "1970-12"}),
   ("R/T 7.2 V8 380", "RB-7.2", 651, {"fin": "1971-12"}), ("7.0 Hemi 431", "HEMI-7.0", 664, {"fin": "1971-12"})], portes=2, places=4, reservoir=68, remarques="Pony car, dont R/T et T/A ; " + NA)
mg(L, "Dart", "A-body", "1", "1959-10", "1976-12", [("3.7 Slant-6 147", "SLANT6-3.7", 291), ("5.2 V8 233", "LA-5.2", 461), ("Swinger 5.6 V8 279", "LA-5.6", 461, {"debut": "1968-01"})],
   portes=4, places=5, reservoir=68, remarques="Dont Dart GTS et Demon ; " + NA)
mg(L, "Polara", "C-body", "1", "1960-01", "1973-12", [("6.3 V8 335", "B-6.3", 576), ("7.2 V8 355", "RB-7.2", 651)], portes=4, places=6, reservoir=87, remarques="Grande berline (dont Monaco) ; " + NA)
mg(L, "Aspen", "F-body", "1", "1975-09", "1980-12", [("3.7 Slant-6 101", "SLANT6-3.7", 230), ("5.2 V8 147", "LA-5.2", 339)], portes=4, places=6, reservoir=68, remarques=NA)
mg(L, "Omni", "L-body", "1", "1977-12", "1990-12", [("1.7 70", "VW-1.7-OMNI", 115, {"fin": "1983-12"}), ("2.2 85", "K-2.2", 151, {"debut": "1981-01"}),
   ("GLH-S 2.2 Turbo 177", "K-2.2T", 237, {"debut": "1986-01", "fin": "1986-12"})], portes=5, places=5, reservoir=49, remarques="Dont GLH et GLH-S (Shelby) ; " + NA)
mg(L, "Aries", "K-body", "1", "1980-10", "1989-12", [("2.2 85", "K-2.2", 151), ("2.5 101", "K-2.5", 180, {"debut": "1986-01"})], portes=4, places=6, reservoir=49, remarques="« K-car » ; " + NA)
mg(L, "Daytona", "G-body", "1", "1983-10", "1993-12", [("2.5 101", "K-2.5", 180), ("Turbo 2.2 Turbo 147", "K-2.2T", 217), ("3.0 V6 143", "MITSU-3.0", 233, {"debut": "1990-01"})],
   portes=3, places=4, reservoir=53, remarques="Dont Shelby Z et IROC R/T ; " + NA)
mg(L, "Shadow", "P-body", "1", "1986-09", "1994-12", [("2.2 95", "K-2.2", 163), ("2.5 101", "K-2.5", 180), ("2.5 Turbo 152", "K-2.5T", 285)], portes=5, places=5, reservoir=53, remarques=NA)
mg(L, "Spirit", "AA-body", "1", "1988-10", "1995-12", [("2.5 101", "K-2.5", 180), ("3.0 V6 143", "MITSU-3.0", 233), ("R/T 2.2 Turbo III 227", "K-2.2T", 294, {"debut": "1991-01", "fin": "1992-12"})],
   portes=4, places=5, reservoir=60, remarques=NA)
mg(L, "Stealth", "Z16A", "1", "1990-09", "1996-12", [("3.0 V6 166", "MITSU-3.0", 251), ("R/T Turbo 3.0 V6 Biturbo 304", "MITSU-3.0TT", 427)], portes=3, places=4, reservoir=72,
   remarques="Jumelle de la Mitsubishi 3000GT ; " + NA)
mg(L, "Intrepid", "LH", "1", "1992-06", "2004-12", [("3.3 V6 155", "EGA-3.3", 244), ("3.5 V6 217", "EGJ-3.5", 300), ("2.7 V6 203", "EER-2.7", 258, {"debut": "1998-01"})],
   portes=4, places=5, reservoir=68, remarques=NA)
mg(L, "Stratus", "JA / JR", "1", "1994-09", "2006-12", [("2.0 134", "NEON-2.0", 176), ("2.5 V6 170", "CHR-2.5-V6", 221)], portes=4, places=5, reservoir=60, remarques="Berline puis coupé (2001-2005) ; " + NA)
mg(L, "Dakota", "AN / ND", "1", "1986-10", "2011-08", [("3.9 V6 177", "LH-3.9-V6", 305), ("5.2 V8 223", "MAGNUM-5.2", 386), ("R/T 5.9 V8 248", "MAGNUM-5.9", 468, {"debut": "1998-01", "fin": "2003-12"}),
   ("4.7 V8 238", "POWERTECH-4.7", 407, {"debut": "2000-01"})], portes=4, places=5, reservoir=76, remarques="Pick-up intermédiaire ; " + NA)
mg(L, "Magnum", "LX", "1", "2004-09", "2008-12", [("2.7 V6 192", "EER-2.7", 258), ("3.5 V6 254", "EGJ-3.5", 340), ("R/T 5.7 Hemi 345", "HEMI-5.7", 529), ("SRT8 6.1 Hemi 431", "HEMI-6.1", 569, {"debut": "2006-01"})],
   portes=5, places=5, reservoir=72, remarques="Break sur base Charger ; " + NA)

MOT = Motorisations("Chrysler", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Dodge": L}
MOTEURS = MOT.moteurs()
