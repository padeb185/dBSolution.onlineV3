"""Chevrolet (complément des modèles nord-américains) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Corvair, Chevelle, El Camino, Monte Carlo, Caprice, Chevette, Vega, Monza, Citation, Celebrity, Cavalier, Beretta, Corsica, Lumina, S-10, Astro,
Express, Avalanche, SSR, HHR, Cobalt, Sonic et SS. Moteurs GM repris de chevrolet.py, buick.py, pontiac.py, oldsmobile.py, cadillac.py, checker.py,
jeep.py, saturn.py et opel.py (mêmes codes) ; moteurs Chevrolet spécifiques ajoutés. Puissances brutes jusqu'en 1971, nettes ensuite, converties en ch (× 1,014).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .chevrolet import FAMILLES as FAMILLES_CHEV
from .buick import FAMILLES as FAMILLES_BUICK
from .pontiac import FAMILLES as FAMILLES_PONT
from .oldsmobile import FAMILLES as FAMILLES_OLDS
from .cadillac import FAMILLES as FAMILLES_CAD
from .checker import FAMILLES as FAMILLES_CHECKER
from .jeep import FAMILLES as FAMILLES_JEEP
from .saturn import FAMILLES as FAMILLES_SATURN
from .opel import FAMILLES as FAMILLES_OPEL

FAMILLES = {
    **{k: FAMILLES_CHEV[k] for k in ("SBC-5.4", "SBC-5.7", "BBC-7.4", "CHEVY-I6-4.1", "STOVEBOLT-3.9", "L84-5.3", "LS2-6.0", "LS3-6.2", "LT1-5.7", "GM-2.4", "GM-2.0T", "ECOTEC-1.8", "ECOTEC-1.4T")},
    **{k: FAMILLES_BUICK[k] for k in ("GM-3.1", "GM-3.4", "GM-3.5", "GM-3800", "GM-3800-SC", "GM-2.3-QUAD4")},
    "IRON-DUKE-2.5": FAMILLES_PONT["IRON-DUKE-2.5"], "VORTEC-4.3": FAMILLES_OLDS["VORTEC-4.3"], "VORTEC-6.0": FAMILLES_CAD["VORTEC-6.0"],
    "SBC-5.0": FAMILLES_CHECKER["SBC-5.0"], "GM-2.8V6": FAMILLES_JEEP["GM-2.8V6"], "LSJ-2.0SC": FAMILLES_SATURN["LSJ-2.0SC"], "FAM2-2.2": FAMILLES_OPEL["FAM2-2.2"],
    "CHV-CORVAIR-2.4": f("ATM", "ESS", 2.4, "NC", 6, 4400, 2400, "10W30", 4.0, 5000, a="PLAT"),
    "CHV-CORVAIR-2.4T": f("TURBO", "ESS", 2.4, "NC", 6, 4400, 3200, "10W30", 4.0, 5000, a="PLAT"),
    "CHV-CORVAIR-2.7": f("ATM", "ESS", 2.7, "NC", 6, 5200, 3600, "10W30", 4.0, 5000, a="PLAT"),
    "CHV-CORVAIR-2.7T": f("TURBO", "ESS", 2.7, "NC", 6, 4000, 3200, "10W30", 4.0, 5000, a="PLAT"),
    "CHV-I6-3.8": f("ATM", "ESS", 3.8, "NC", 6, 4400, 2000, "10W30", 4.7, 5000),
    "CHV-BBC-6.5": f("ATM", "ESS", 6.5, "NC", 8, 5200, 3400, "10W30", 5.7, 5000, a="V"),
    "CHV-VEGA-2.3": f("ATM", "ESS", 2.3, "COURROIE", 4, 4600, 2400, "10W30", 3.8, 5000),
    "CHV-COSWORTH-2.0": f("ATM", "ESS", 2.0, "COURROIE", 4, 5600, 4800, "10W30", 3.8, 5000),
    "CHV-I4-1.6": f("ATM", "ESS", 1.6, "COURROIE", 4, 5200, 3200, "10W30", 3.8, 5000),
    "CHV-I4-2.0": f("ATM", "ESS", 2.0, "NC", 4, 5000, 2800, "10W30", 3.8, 5000),
    "CHV-I4-2.2": f("ATM", "ESS", 2.2, "NC", 4, 5000, 3600, "5W30", 3.8, 5000),
    "CHV-LD9-2.4": f("ATM", "ESS", 2.4, "CHAINE", 4, 5600, 4400, "5W30", 4.0, 5000),
    "CHV-VORTEC-8.1": f("ATM", "ESS", 8.1, "NC", 8, 4200, 3200, "5W30", 6.1, 5000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Chevrolet")
L = []
NA = "marché nord-américain ; données indicatives"
mg(L, "Corvair", "Corvair I", "1", "1959-10", "1964-12", [("2.3 Flat-6 81", "CHV-CORVAIR-2.4", 170, {"fin": "1960-12"}), ("2.4 Flat-6 103", "CHV-CORVAIR-2.4", 180, {"debut": "1961-01"}),
   ("Monza Spyder 2.4 Turbo 152", "CHV-CORVAIR-2.4T", 285, {"debut": "1962-04"})], portes=4, places=5, reservoir=53, remarques="Flat-6 arrière refroidi par air, dont Lakewood, Greenbrier et Rampside ; " + NA)
mg(L, "Corvair", "Corvair II", "1", "1965-01", "1969-05", [("2.7 Flat-6 96", "CHV-CORVAIR-2.7", 210), ("2.7 Flat-6 142", "CHV-CORVAIR-2.7", 237), ("Corsa 2.7 Turbo 182", "CHV-CORVAIR-2.7T", 312, {"fin": "1966-12"})],
   portes=2, places=5, reservoir=53, remarques="Coupé et cabriolet hardtop ; " + NA)
mg(L, "Chevelle", "Chevelle I", "1", "1963-09", "1967-12", [("3.8 I6 122", "CHV-I6-3.8", 230), ("5.4 V8 254", "SBC-5.4", 441), ("SS 396 6.5 V8 330", "CHV-BBC-6.5", 515, {"debut": "1965-01"})],
   portes=2, places=5, reservoir=76, remarques="Malibu, SS ; " + NA)
mg(L, "Chevelle", "Chevelle II", "1", "1968-01", "1972-12", [("4.1 I6 157", "CHEVY-I6-4.1", 319), ("5.7 V8 253", "SBC-5.7", 468), ("SS 396 6.5 V8 380", "CHV-BBC-6.5", 563),
   ("SS 454 LS6 7.4 V8 456", "BBC-7.4", 678, {"debut": "1970-01"})], portes=2, places=5, reservoir=76, remarques="Muscle car, SS 454 LS6 (1970) ; " + NA)
mg(L, "Chevelle", "Chevelle III", "1", "1973-01", "1977-12", [("5.7 V8 147", "SBC-5.7", 339), ("7.4 V8 218", "BBC-7.4", 481, {"fin": "1975-12"})], portes=2, places=5, reservoir=83, remarques="Colonnade ; " + NA)
mg(L, "El Camino", "El Camino I", "1", "1958-10", "1960-12", [("3.9 I6 137", "STOVEBOLT-3.9", 285), ("5.4 V8 254", "SBC-5.4", 441)], portes=2, places=3, reservoir=76, remarques="Coupé utilitaire sur base Impala ; " + NA)
mg(L, "El Camino", "El Camino II-IV", "1", "1964-01", "1977-12", [("5.7 V8 253", "SBC-5.7", 468, {"fin": "1972-12"}), ("SS 396 6.5 V8 380", "CHV-BBC-6.5", 563, {"fin": "1972-12"}),
   ("5.7 V8 147", "SBC-5.7", 339, {"debut": "1973-01"})], portes=2, places=3, reservoir=76, remarques="Dérivé de la Chevelle ; " + NA)
mg(L, "El Camino", "El Camino V", "1", "1978-01", "1987-12", [("3.8 V6 112", "GM-3800", 258), ("5.0 V8 157", "SBC-5.0", 325)], portes=2, places=3, reservoir=68, remarques="Plateforme G, dont SS ; " + NA)
mg(L, "Monte Carlo", "Monte Carlo I-II", "1", "1969-09", "1977-12", [("5.7 V8 253", "SBC-5.7", 468, {"fin": "1972-12"}), ("SS 454 7.4 V8 365", "BBC-7.4", 678, {"fin": "1971-12"}),
   ("5.7 V8 147", "SBC-5.7", 339, {"debut": "1973-01"})], portes=2, places=5, reservoir=83, remarques="Coupé personnel ; " + NA)
mg(L, "Monte Carlo", "Monte Carlo III-IV", "1", "1978-01", "1988-12", [("3.8 V6 112", "GM-3800", 258), ("SS 5.0 V8 182", "SBC-5.0", 340, {"debut": "1983-01"})], portes=2, places=5, reservoir=68,
   remarques="Plateforme G, Monte Carlo SS « Aerocoupe » (1986-1987) ; " + NA)
mg(L, "Monte Carlo", "Monte Carlo V-VI", "1", "1994-10", "2005-12", [("3.1 V6 162", "GM-3.1", 251, {"fin": "1999-12"}), ("Z34 3.4 V6 213", "GM-3.4", 292, {"fin": "1999-12"}),
   ("3.4 V6 182", "GM-3.4", 278, {"debut": "2000-01"}), ("3.8 V6 203", "GM-3800", 312, {"debut": "2000-01"}), ("SS 3.8 V6 Compresseur 243", "GM-3800-SC", 380, {"debut": "2004-01"})],
   portes=2, places=5, reservoir=64, remarques="Traction avant (plateforme W) ; " + NA)
mg(L, "Monte Carlo", "Monte Carlo VII", "1", "2006-01", "2007-12", [("3.5 V6 213", "GM-3.5", 288), ("SS 5.3 V8 307", "L84-5.3", 441)], portes=2, places=5, reservoir=64, remarques=NA)
mg(L, "Caprice", "Caprice I-II", "1", "1965-01", "1976-12", [("5.4 V8 254", "SBC-5.4", 441, {"fin": "1970-12"}), ("6.5 V8 330", "CHV-BBC-6.5", 515, {"fin": "1970-12"}),
   ("5.7 V8 147", "SBC-5.7", 339, {"debut": "1971-01"}), ("7.4 V8 218", "BBC-7.4", 481, {"debut": "1971-01"})], portes=4, places=6, reservoir=91, remarques="Version luxe de l'Impala ; " + NA)
mg(L, "Caprice", "Caprice III", "1", "1977-01", "1990-12", [("5.0 V8 157", "SBC-5.0", 325)], portes=4, places=6, reservoir=79, remarques="Plateforme B réduite, dont break et police ; " + NA)
mg(L, "Caprice", "Caprice IV", "1", "1991-01", "1996-12", [("5.0 V8 172", "SBC-5.0", 345), ("5.7 V8 LT1 264", "LT1-5.7", 447, {"debut": "1994-01"})], portes=4, places=6, reservoir=87,
   remarques="Dont Impala SS (1994-1996) et Caprice 9C1 de police ; " + NA)
mg(L, "Chevette", "T-body", "1", "1975-09", "1987-12", [("1.6 71", "CHV-I4-1.6", 120)], portes=5, places=4, reservoir=47, remarques="Plateforme T (Opel Kadett C) ; " + NA)
mg(L, "Vega", "H-body", "1", "1970-09", "1977-12", [("2.3 91", "CHV-VEGA-2.3", 165), ("Cosworth 2.0 112", "CHV-COSWORTH-2.0", 166, {"debut": "1975-01", "fin": "1976-12"})],
   portes=2, places=4, reservoir=60, remarques="Bloc aluminium, Cosworth Vega (3 508 ex.) ; " + NA)
mg(L, "Monza", "H-body", "1", "1974-09", "1980-12", [("2.3 79", "CHV-VEGA-2.3", 163, {"fin": "1976-12"}), ("2.5 91", "IRON-DUKE-2.5", 182, {"debut": "1977-01"}),
   ("3.8 V6 107", "GM-3800", 258, {"debut": "1978-01"}), ("5.0 V8 132", "SBC-5.0", 320)], portes=2, places=4, reservoir=70, remarques="Coupé 2+2 ; " + NA)
mg(L, "Citation", "X-body", "1", "1979-04", "1985-12", [("2.5 91", "IRON-DUKE-2.5", 182), ("2.8 V6 117", "GM-2.8V6", 203), ("X-11 2.8 V6 137", "GM-2.8V6", 220, {"debut": "1981-01"})],
   portes=5, places=5, reservoir=53, remarques="Traction avant ; " + NA)
mg(L, "Celebrity", "A-body", "1", "1981-09", "1990-12", [("2.5 93", "IRON-DUKE-2.5", 183), ("2.8 V6 127", "GM-2.8V6", 217), ("3.1 V6 142", "GM-3.1", 251, {"debut": "1989-01"})],
   portes=4, places=6, reservoir=59, remarques="Berline, coupé et break ; " + NA)
mg(L, "Cavalier", "J-body I", "1", "1981-05", "1987-12", [("2.0 89", "CHV-I4-2.0", 150), ("Z24 2.8 V6 127", "GM-2.8V6", 217, {"debut": "1985-01"})], portes=4, places=5, reservoir=53, remarques=NA)
mg(L, "Cavalier", "J-body II", "1", "1988-01", "1994-12", [("2.0 97", "CHV-I4-2.0", 159), ("2.2 112", "CHV-I4-2.2", 176, {"debut": "1990-01"}), ("Z24 3.1 V6 142", "GM-3.1", 251, {"debut": "1990-01"})],
   portes=4, places=5, reservoir=51, remarques=NA)
mg(L, "Cavalier", "J-body III", "1", "1994-09", "2005-06", [("2.2 122", "CHV-I4-2.2", 176), ("2.4 Twin Cam 152", "CHV-LD9-2.4", 211, {"debut": "1996-01", "fin": "2002-12"}),
   ("2.2 Ecotec 142", "FAM2-2.2", 197, {"debut": "2002-01"})], portes=4, places=5, reservoir=58, remarques="Dont Z24 et cabriolet ; " + NA)
mg(L, "Beretta", "L-body", "1", "1987-03", "1996-12", [("2.0 92", "CHV-I4-2.0", 159), ("2.8 V6 127", "GM-2.8V6", 217, {"fin": "1989-12"}), ("3.1 V6 142", "GM-3.1", 251, {"debut": "1990-01"}),
   ("GTZ 2.3 Quad 4 182", "GM-2.3-QUAD4", 217, {"debut": "1990-01", "fin": "1993-12"})], portes=2, places=5, reservoir=58, remarques="Coupé ; " + NA)
mg(L, "Corsica", "L-body", "1", "1987-03", "1996-12", [("2.2 112", "CHV-I4-2.2", 176), ("3.1 V6 142", "GM-3.1", 251)], portes=4, places=5, reservoir=58, remarques="Berline ; " + NA)
mg(L, "Lumina", "W-body", "1", "1989-09", "2001-12", [("3.1 V6 142", "GM-3.1", 251), ("Z34 3.4 V6 213", "GM-3.4", 292, {"debut": "1991-01", "fin": "1997-12"}),
   ("LTZ 3.8 V6 203", "GM-3800", 312, {"debut": "1998-01", "fin": "1999-12"})], portes=4, places=6, reservoir=62, remarques="Berline et coupé (monospace Lumina APV non saisi) ; " + NA)
mg(L, "S-10", "S-10 I", "1", "1981-09", "1993-12", [("2.5 93", "IRON-DUKE-2.5", 183), ("2.8 V6 117", "GM-2.8V6", 203), ("4.3 V6 162", "VORTEC-4.3", 312, {"debut": "1988-01"})],
   portes=2, places=3, reservoir=76, remarques="Pick-up compact, S-10 Blazer ; " + NA)
mg(L, "S-10", "S-10 II", "1", "1993-09", "2004-12", [("2.2 120", "CHV-I4-2.2", 176), ("4.3 V6 193", "VORTEC-4.3", 339), ("ZR2 4.3 V6 203", "VORTEC-4.3", 353, {"debut": "1996-01"})],
   portes=2, places=3, reservoir=72, remarques="Dont ZR2 et S-10 Xtreme ; " + NA)
mg(L, "Astro", "M-body", "1", "1984-09", "2005-05", [("4.3 V6 193", "VORTEC-4.3", 339)], portes=4, places=8, reservoir=95, remarques="Monospace et fourgon propulsion ; " + NA)
mg(L, "Express", "GMT600", "1", "1995-09", None, [("4.3 V6 203", "VORTEC-4.3", 353), ("6.0 V8 350", "VORTEC-6.0", 515)], portes=4, places=12, reservoir=117, remarques="Fourgon et minibus (jumeau du GMC Savana) ; " + NA)
mg(L, "Avalanche", "GMT800 / GMT900", "1", "2001-09", "2013-12", [("5.3 V8 299", "L84-5.3", 447), ("8.1 V8 345", "CHV-VORTEC-8.1", 617, {"fin": "2006-12"})], portes=4, places=5, reservoir=117,
   remarques="Pick-up à cloison « Midgate » ; " + NA)
mg(L, "SSR", "GMT368", "1", "2003-01", "2006-12", [("5.3 V8 304", "L84-5.3", 447, {"fin": "2004-12"}), ("6.0 V8 395", "LS2-6.0", 542, {"debut": "2005-01"})], portes=2, places=2, reservoir=95,
   remarques="Pick-up roadster à toit rigide escamotable ; " + NA)
mg(L, "HHR", "Delta", "1", "2005-09", "2011-12", [("2.2 145", "FAM2-2.2", 206), ("2.4 174", "GM-2.4", 224), ("SS 2.0 Turbo 264", "GM-2.0T", 353, {"debut": "2008-01"})], portes=5, places=5, reservoir=60,
   remarques="Break rétro, dont Panel ; " + NA)
mg(L, "Cobalt", "Delta", "1", "2004-09", "2010-12", [("2.2 145", "FAM2-2.2", 206), ("2.4 174", "GM-2.4", 224, {"debut": "2006-01"}), ("SS 2.0 Compresseur 208", "LSJ-2.0SC", 271, {"fin": "2007-12"}),
   ("SS 2.0 Turbo 264", "GM-2.0T", 353, {"debut": "2008-01"})], portes=4, places=5, reservoir=50, remarques="Berline et coupé ; " + NA)
mg(L, "Sonic", "Gamma II", "1", "2011-08", "2020-10", [("1.8 140", "ECOTEC-1.8", 175), ("1.4 Turbo 140", "ECOTEC-1.4T", 200)], portes=5, places=5, reservoir=46, remarques="Version nord-américaine de l'Aveo ; " + NA)
mg(L, "SS", "VF", "1", "2013-09", "2017-12", [("6.2 V8 421", "LS3-6.2", 529)], portes=4, places=5, reservoir=71, remarques="Holden Commodore VF importée d'Australie ; " + NA)

MOT = Motorisations("Chevrolet", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Chevrolet": L}
MOTEURS = MOT.moteurs()
