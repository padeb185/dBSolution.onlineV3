"""Buick (modèles de 1904 à 1991 absents de buick.py et buick_complement.py) : générations, phases, motorisations
(marché nord-américain) et moteurs liés.
Model B, Model 10, Six (1916-1924), Standard et Master Six, huit cylindres en ligne (Series 50 / 90, Special, Century, Super,
Roadmaster, Limited), V8 « Nailhead », LeSabre, Invicta, Wildcat, Electra 225, Centurion, Riviera (1963-1993), Special / Skylark
(1961-1991), Century (1973-1996), Regal W-body (1988-1996), Skyhawk et Reatta.
Puissances brutes (SAE gross) jusqu'en 1971, nettes ensuite, converties des hp en ch (× 1,014). Moteurs GM repris de buick.py,
buick_complement.py, oldsmobile.py, pontiac.py, chevrolet_complement.py, jeep.py et cadillac_classiques.py. Données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from . import buick as bu
from . import buick_complement as buc
from . import oldsmobile as ol
from . import pontiac as po
from . import chevrolet_complement as ch2
from . import jeep as je
from . import cadillac_classiques as cc

E_, C = "ESS", "CHAINE"


def anc(l, n, rpm, nmrpm, q, a="EN_LIGNE"):
    return f("ATM", E_, l, "NC", n, rpm, nmrpm, "SAE30", q, 3000, a=a)


def v8(l, rpm, nmrpm, q=4.7, h="10W30"):
    return f("ATM", E_, l, C, 8, rpm, nmrpm, h, q, 5000, a="V")


def v6(l, rpm, nmrpm, h="10W30"):
    return f("ATM", E_, l, C, 6, rpm, nmrpm, h, 4.3, 5000, a="V")


BUICK = {
    "BUICK-B2-2.6": anc(2.6, 2, 1200, 800, 3.0, a="PLAT"),
    "BUICK-L4-2.7": anc(2.7, 4, 1800, 1000, 3.5),
    "BUICK-L6-3.9": anc(3.9, 6, 2300, 1200, 5.0),
    "BUICK-L6-3.1": anc(3.1, 6, 2800, 1400, 4.5),
    "BUICK-L6-4.7": anc(4.7, 6, 2800, 1400, 6.0),
    "BUICK-L6-5.5": anc(5.5, 6, 2800, 1400, 6.5),
    "BUICK-L8-3.6": anc(3.6, 8, 3200, 1600, 6.0),
    "BUICK-L8-4.1": anc(4.1, 8, 3400, 1800, 6.0),
    "BUICK-L8-4.3": anc(4.3, 8, 3600, 2000, 6.0),
    "BUICK-L8-5.2": anc(5.2, 8, 3600, 2000, 7.0),
    "BUICK-L8-5.6": anc(5.6, 8, 3200, 1600, 7.0),
    "BUICK-V8-4.3": v8(4.3, 4200, 2400), "BUICK-V8-5.3": v8(5.3, 4400, 2400), "BUICK-V8-5.9": v8(5.9, 4400, 2800),
    "BUICK-V8-6.6": v8(6.6, 4400, 2800), "BUICK-V8-7.0": v8(7.0, 4400, 2800), "BUICK-V8-3.5": v8(3.5, 4800, 2800, q=3.8),
    "BUICK-V8-4.9": v8(4.9, 4600, 2400), "BUICK-V8-5.6": v8(5.6, 4000, 2400), "BUICK-V8-5.7": v8(5.7, 4600, 2800),
    "BUICK-V8-6.6-400": v8(6.6, 5000, 3200), "BUICK-V8-7.0-430": v8(7.0, 5000, 3200), "BUICK-V8-7.5": v8(7.5, 4600, 2800),
    "BUICK-V6-3.2": v6(3.2, 4600, 2400), "BUICK-V6-3.7": v6(3.7, 4400, 2400), "BUICK-V6-4.1": v6(4.1, 4000, 2000, "10W40"),
    "BUICK-V6-3.0": v6(3.0, 4800, 2600, "10W40"), "BUICK-V6-3.3": v6(3.3, 5200, 2800, "5W30"),
}
AUTRES = {
    **{k: buc.FAMILLES[k] for k in ("BUICK-V6-3.8", "BUICK-V6-3.8T")},
    **{k: bu.FAMILLES[k] for k in ("GM-3800", "GM-3.1")},
    **{k: ol.FAMILLES[k] for k in ("OLDS-403-6.6", "OLDS-350D-5.7")},
    "PONT-V8-4.9": po.FAMILLES["PONT-V8-4.9"], "IRON-DUKE-2.5": po.FAMILLES["IRON-DUKE-2.5"],
    "SBC-5.0": ch2.FAMILLES["SBC-5.0"], "CHV-I4-2.0": ch2.FAMILLES["CHV-I4-2.0"],
    "GM-2.8V6": je.FAMILLES["GM-2.8V6"], "GM-I4-1.8": cc.FAMILLES["GM-I4-1.8"],
}
FAMILLES = {**BUICK, **AUTRES}


def motoriste(fam):
    if fam.startswith("OLDS-"):
        return "Oldsmobile"
    if fam in ("PONT-V8-4.9", "IRON-DUKE-2.5"):
        return "Pontiac"
    if fam in ("SBC-5.0", "CHV-I4-2.0", "GM-2.8V6", "GM-I4-1.8"):
        return "Chevrolet"
    return "Buick"


mg = SaisieMoteurs(FAMILLES, "Buick", motoriste)
L = []
IND = "marché nord-américain ; données indicatives"

# nom de variante → (famille, couple N·m)
M = {
    "2.6 Flat-twin 22": ("BUICK-B2-2.6", 150), "2.7 L4 22": ("BUICK-L4-2.7", 140), "3.9 L6 46": ("BUICK-L6-3.9", 210),
    "3.1 L6 51": ("BUICK-L6-3.1", 170), "3.4 L6 64": ("BUICK-L6-3.1", 200), "4.7 L6 76": ("BUICK-L6-4.7", 270), "5.5 L6 100": ("BUICK-L6-5.5", 320),
    "3.6 L8 78": ("BUICK-L8-3.6", 220), "4.1 L8 94": ("BUICK-L8-4.1", 270), "4.1 L8 108": ("BUICK-L8-4.1", 280), "4.1 L8 117": ("BUICK-L8-4.1", 285),
    "4.3 L8 130": ("BUICK-L8-4.3", 300), "5.6 L8 106": ("BUICK-L8-5.6", 320), "5.2 L8 122": ("BUICK-L8-5.2", 360), "5.2 L8 143": ("BUICK-L8-5.2", 380),
    "5.2 L8 152": ("BUICK-L8-5.2", 380), "5.2 L8 154": ("BUICK-L8-5.2", 380),
    "5.3 V8 190": ("BUICK-V8-5.3", 407), "4.3 V8 145": ("BUICK-V8-4.3", 315), "5.3 V8 203": ("BUICK-V8-5.3", 420), "5.3 V8 239": ("BUICK-V8-5.3", 441),
    "5.3 V8 259": ("BUICK-V8-5.3", 448), "5.9 V8 254": ("BUICK-V8-5.9", 515), "5.9 V8 304": ("BUICK-V8-5.9", 542),
    "6.6 V8 330": ("BUICK-V8-6.6", 603), "7.0 V8 345": ("BUICK-V8-7.0", 630), "7.0 V8 365": ("BUICK-V8-7.0", 637),
    "3.5 V8 157": ("BUICK-V8-3.5", 298), "3.5 V8 188": ("BUICK-V8-3.5", 312), "3.2 V6 137": ("BUICK-V6-3.2", 253), "3.7 V6 157": ("BUICK-V6-3.7", 305),
    "4.9 V8 213": ("BUICK-V8-4.9", 420), "4.9 V8 254": ("BUICK-V8-4.9", 454), "5.6 V8 264": ("BUICK-V8-5.6", 495),
    "5.7 V8 233": ("BUICK-V8-5.7", 515), "5.7 V8 284": ("BUICK-V8-5.7", 515), "5.7 V8 157": ("BUICK-V8-5.7", 373), "5.7 V8 142": ("BUICK-V8-5.7", 366),
    "GS 6.6 V8 330": ("BUICK-V8-6.6", 603), "GS 6.6 V8 345": ("BUICK-V8-6.6-400", 597), "7.0 V8 365 430": ("BUICK-V8-7.0-430", 644),
    "GS 7.5 V8 355": ("BUICK-V8-7.5", 691), "GS Stage 1 7.5 V8 365": ("BUICK-V8-7.5", 691), "7.5 V8 375": ("BUICK-V8-7.5", 691),
    "7.5 V8 320": ("BUICK-V8-7.5", 610), "7.5 V8 254": ("BUICK-V8-7.5", 529), "7.5 V8 208": ("BUICK-V8-7.5", 481),
    "3.8 V6 107": ("BUICK-V6-3.8", 251), "3.8 V6 112": ("BUICK-V6-3.8", 258), "3.8 V6 Turbo 172": ("BUICK-V6-3.8T", 373),
    "3.8 V6 Turbo 188": ("BUICK-V6-3.8T", 380), "4.1 V6 127": ("BUICK-V6-4.1", 278), "3.0 V6 112": ("BUICK-V6-3.0", 197),
    "3.3 V6 162": ("BUICK-V6-3.3", 251), "3.8 V6 142": ("GM-3800", 271), "3.8 V6 167": ("GM-3800", 285), "3.1 V6 142": ("GM-3.1", 251),
    "6.6 V8 187": ("OLDS-403-6.6", 434), "5.7 V8 Diesel 106": ("OLDS-350D-5.7", 278), "4.9 V8 142": ("PONT-V8-4.9", 319),
    "5.0 V8 147": ("SBC-5.0", 325), "2.5 I4 91": ("IRON-DUKE-2.5", 180), "2.8 V6 113": ("GM-2.8V6", 197), "2.8 V6 132": ("GM-2.8V6", 217),
    "1.8 I4 89": ("GM-I4-1.8", 133), "2.0 I4 91": ("CHV-I4-2.0", 149),
}


def w(nom, debut=None, fin=None):
    fam, nm = M[nom]
    sp = {k: x for k, x in (("debut", debut), ("fin", fin)) if x}
    return (nom, fam, nm, sp) if sp else (nom, fam, nm)


B = dict(portes=4, places=6)

# ---------------------------------------------------------------- pionnières et avant-guerre
mg(L, "Model B", "Model B", "1", "1904-07", "1906-12", [w("2.6 Flat-twin 22")], portes=0, places=2, reservoir=35,
   remarques="Première Buick de série, bicylindre à plat à soupapes en tête ; transmission planétaire ; " + IND)
mg(L, "Model 10", "Model 10", "1", "1908-01", "1910-12", [w("2.7 L4 22")], portes=0, places=2, reservoir=40,
   remarques="Runabout à quatre cylindres à soupapes en tête ; transmission planétaire ; " + IND)
mg(L, "Six", "1916", "1", "1916-01", "1924-12", [w("3.9 L6 46")], portes=4, places=5, reservoir=65,
   remarques="Series D, E, H, K, 21 à 50 ; freins sur les quatre roues en 1924 ; " + IND)
mg(L, "Standard Six", "1925", "1", "1925-01", "1930-12", [w("3.1 L6 51", fin="1927-12"), w("3.4 L6 64", "1928-01")], portes=4, places=5, reservoir=60,
   remarques="Standard Six puis Series 116 / 40 ; " + IND)
mg(L, "Master Six", "1925", "1", "1925-01", "1930-12", [w("4.7 L6 76", fin="1929-12"), w("5.5 L6 100", "1930-01")], portes=4, places=5, reservoir=75,
   remarques="Master Six puis Series 121 / 129 / 60 ; " + IND)
mg(L, "Series 50", "1931", "1", "1931-01", "1935-12", [w("3.6 L8 78", fin="1933-12"), w("4.1 L8 94", "1934-01")], portes=4, places=5, reservoir=65,
   remarques="Premiers huit cylindres en ligne Buick, Series 40 / 50 ; " + IND)
mg(L, "Series 90", "1931", "1", "1931-01", "1935-12", [w("5.6 L8 106")], portes=4, places=7, reservoir=90, remarques="Series 80 / 90, haut de gamme ; " + IND)
mg(L, "Special", "1936", "1", "1936-01", "1942-12", [w("4.1 L8 94", fin="1937-12"), w("4.1 L8 108", "1938-01")], portes=4, places=5, reservoir=68,
   remarques="Series 40, dont Super (Series 50) à partir de 1940 ; " + IND)
mg(L, "Century", "1936", "1", "1936-01", "1942-12", [w("5.2 L8 122", fin="1937-12"), w("5.2 L8 143", "1938-01")], portes=4, places=5, reservoir=72,
   remarques="Series 60, « banker's hot rod » ; " + IND)
mg(L, "Roadmaster", "1936", "1", "1936-01", "1942-12", [w("5.2 L8 122", fin="1937-12"), w("5.2 L8 143", "1938-01")], portes=4, places=6, reservoir=72,
   remarques="Series 80, dont Limited (Series 90) ; " + IND)
mg(L, "Special", "1946", "1", "1946-01", "1948-12", [w("4.1 L8 108")], portes=4, places=6, reservoir=72,
   remarques="Special et Super (Series 40 / 50) ; " + IND)
mg(L, "Roadmaster", "1946", "1", "1946-01", "1948-12", [w("5.2 L8 143")], **B, reservoir=76,
   remarques="Series 70, Dynaflow proposée en 1948 ; " + IND)

# ---------------------------------------------------------------- après-guerre
mg(L, "Special", "1949", "1", "1949-01", "1953-12", [w("4.1 L8 117", fin="1952-12"), w("4.3 L8 130", "1953-01")], **B, reservoir=72,
   remarques="Special et Super, hublots « VentiPorts » ; " + IND)
mg(L, "Roadmaster", "1949", "1", "1949-01", "1953-12", [w("5.2 L8 152", fin="1952-12"), w("5.3 V8 190", "1953-01")], **B, reservoir=76,
   remarques="Skylark cabriolet (1953), premier V8 « Nailhead » en 1953 ; " + IND)
mg(L, "Special", "1954", "1", "1954-01", "1956-12", [w("4.3 V8 145", fin="1954-12"), w("5.3 V8 190", "1955-01")], **B, reservoir=76, remarques=IND)
mg(L, "Century", "1954", "1", "1954-01", "1958-12", [w("5.3 V8 203", fin="1954-12"), w("5.3 V8 239", "1955-01", "1956-12"), w("5.9 V8 304", "1957-01")],
   **B, reservoir=76, remarques="Retour de la Century en 1954 ; " + IND)
mg(L, "Roadmaster", "1954", "1", "1954-01", "1958-12", [w("5.3 V8 203", fin="1954-12"), w("5.3 V8 259", "1955-01", "1956-12"), w("5.9 V8 304", "1957-01")],
   **B, reservoir=76, remarques="Super, Roadmaster et Limited (1958) ; " + IND)
mg(L, "LeSabre", "1959", "1", "1959-01", "1960-12", [w("5.9 V8 254")], **B, reservoir=76, remarques="Remplace la Special ; " + IND)
mg(L, "Invicta", "1959", "1", "1959-01", "1964-12", [w("6.6 V8 330")], **B, reservoir=76, remarques=IND)
mg(L, "Electra 225", "1959", "1", "1959-01", "1960-12", [w("6.6 V8 330")], **B, reservoir=76, remarques="Electra et Electra 225 ; " + IND)
mg(L, "LeSabre", "1961", "1", "1961-01", "1964-12", [w("5.9 V8 254"), w("6.6 V8 330")], **B, reservoir=76, remarques=IND)
mg(L, "Electra 225", "1961", "1", "1961-01", "1964-12", [w("6.6 V8 330", fin="1963-12"), w("7.0 V8 345", "1964-01")], **B, reservoir=76, remarques=IND)
mg(L, "Wildcat", "1963", "1", "1962-09", "1964-12", [w("6.6 V8 330"), w("7.0 V8 345", "1964-01")], portes=2, places=5, reservoir=76, remarques=IND)
mg(L, "LeSabre", "1965", "1", "1965-01", "1970-12", [w("4.9 V8 213", fin="1967-12"), w("5.7 V8 233", "1968-01"), w("6.6 V8 330", fin="1966-12")],
   **B, reservoir=95, remarques=IND)
mg(L, "Wildcat", "1965", "1", "1965-01", "1970-12", [w("6.6 V8 330", fin="1966-12"), w("7.0 V8 365 430", "1967-01", "1969-12"), w("7.5 V8 375", "1970-01")],
   **B, reservoir=95, remarques=IND)
mg(L, "Electra 225", "1965", "1", "1965-01", "1970-12", [w("6.6 V8 330", fin="1966-12"), w("7.0 V8 365 430", "1967-01", "1969-12"), w("7.5 V8 375", "1970-01")],
   **B, reservoir=95, remarques=IND)
mg(L, "LeSabre", "1971", "1", "1971-01", "1976-12", [w("5.7 V8 233", fin="1971-12"), w("5.7 V8 157", "1972-01"), w("3.8 V6 112", "1976-01")],
   **B, reservoir=98, remarques=IND)
mg(L, "Centurion", "1971", "1", "1971-01", "1973-12", [w("7.5 V8 320", fin="1971-12"), w("7.5 V8 254", "1972-01")], **B, reservoir=98, remarques=IND)
mg(L, "Electra 225", "1971", "1", "1971-01", "1976-12", [w("7.5 V8 320", fin="1971-12"), w("7.5 V8 254", "1972-01", "1974-12"), w("7.5 V8 208", "1975-01")],
   **B, reservoir=98, remarques=IND)
mg(L, "LeSabre", "1977", "1", "1977-01", "1985-12",
   [w("3.8 V6 107"), w("4.9 V8 142", fin="1979-12"), w("5.7 V8 157"), w("6.6 V8 187", fin="1979-12"), w("4.1 V6 127", "1980-01"),
    w("5.7 V8 Diesel 106", "1980-01"), w("5.0 V8 147", "1980-01")], **B, reservoir=79, remarques="Pleine taille réduite ; " + IND)
mg(L, "Electra 225", "1977", "1", "1977-01", "1984-12",
   [w("5.7 V8 157"), w("6.6 V8 187", fin="1979-12"), w("4.1 V6 127", "1980-01"), w("5.7 V8 Diesel 106", "1980-01")], **B, reservoir=95,
   remarques="Electra, Limited et Park Avenue ; " + IND)
mg(L, "LeSabre", "H-body 1986", "1", "1985-09", "1991-12", [w("3.0 V6 112", fin="1987-12"), w("3.8 V6 142", fin="1988-12"), w("3.8 V6 167", "1989-01")],
   **B, reservoir=68, remarques="Traction avant, dont T-Type ; " + IND)

# ---------------------------------------------------------------- Riviera
R2 = dict(portes=2, places=5)
mg(L, "Riviera", "1963", "1", "1962-10", "1965-12", [w("6.6 V8 330", fin="1963-12"), w("7.0 V8 345", "1964-01")], **R2, reservoir=76,
   remarques="Coupé personnel, Gran Sport (1965) ; " + IND)
mg(L, "Riviera", "1966", "1", "1966-01", "1970-12", [w("7.0 V8 345", fin="1966-12"), w("7.0 V8 365 430", "1967-01", "1969-12"), w("7.5 V8 375", "1970-01")],
   **R2, reservoir=79, remarques="Plateforme E partagée avec l'Oldsmobile Toronado (propulsion chez Buick) ; " + IND)
mg(L, "Riviera", "1971", "1", "1971-01", "1973-12", [w("7.5 V8 320", fin="1971-12"), w("7.5 V8 254", "1972-01")], **R2, reservoir=95,
   remarques="« Boattail » ; " + IND)
mg(L, "Riviera", "1974", "1", "1974-01", "1976-12", [w("7.5 V8 208")], **R2, reservoir=98, remarques=IND)
mg(L, "Riviera", "1977", "1", "1977-01", "1978-12", [w("5.7 V8 157"), w("6.6 V8 187")], **R2, reservoir=79, remarques="Sur base LeSabre ; " + IND)
mg(L, "Riviera", "E-body 1979", "1", "1979-01", "1985-12",
   [w("3.8 V6 Turbo 188"), w("5.7 V8 157", fin="1980-12"), w("5.0 V8 147", "1981-01"), w("4.1 V6 127", "1981-01"), w("5.7 V8 Diesel 106", "1980-01")],
   **R2, reservoir=79, remarques="Traction avant, S-Type turbo, cabriolet (1982-1985) ; " + IND)
mg(L, "Riviera", "E-body 1986", "1", "1985-10", "1993-12", [w("3.8 V6 142", fin="1988-12"), w("3.8 V6 167", "1989-01")], **R2, reservoir=68,
   remarques="Riviera raccourcie, allongée en 1989 ; " + IND)
mg(L, "Reatta", "E-body 1988", "1", "1988-01", "1991-12", [w("3.8 V6 167")], portes=2, places=2, reservoir=68,
   remarques="Coupé et cabriolet (1990) biplaces ; " + IND)

# ---------------------------------------------------------------- Special / Skylark / Century / Regal / Skyhawk
mg(L, "Skylark", "Y-body", "1", "1960-10", "1963-12", [w("3.5 V8 157"), w("3.5 V8 188", "1962-01"), w("3.2 V6 137", "1962-01")], portes=4, places=5,
   reservoir=60, remarques="Special et Skylark compacts, V8 aluminium 215 ; " + IND)
mg(L, "Skylark", "A-body 1964", "1", "1964-01", "1967-12",
   [w("3.7 V6 157"), w("4.9 V8 213"), w("4.9 V8 254", fin="1965-12"), w("5.6 V8 264", "1966-01"), w("GS 6.6 V8 330", "1965-01", "1966-12"), w("GS 6.6 V8 345", "1967-01")],
   portes=2, places=5, reservoir=76, remarques="Special, Skylark et Gran Sport ; " + IND)
mg(L, "Skylark", "A-body 1968", "1", "1968-01", "1972-12",
   [w("5.7 V8 233"), w("5.7 V8 284"), w("GS 6.6 V8 345", fin="1969-12"), w("GS 7.5 V8 355", "1970-01"), w("GS Stage 1 7.5 V8 365", "1970-01")],
   portes=2, places=5, reservoir=76, remarques="Skylark, GS, GSX (1970-1972) ; " + IND)
mg(L, "Skylark", "X-body 1973", "1", "1975-01", "1979-12", [w("3.8 V6 112"), w("5.7 V8 142")], portes=4, places=5, reservoir=79,
   remarques="Apollo (1973-1974) puis Skylark ; " + IND)
mg(L, "Skylark", "X-body 1980", "1", "1979-04", "1985-12", [w("2.5 I4 91"), w("2.8 V6 113"), w("2.8 V6 132", "1981-01")], portes=4, places=5, reservoir=53,
   remarques="Traction avant ; " + IND)
mg(L, "Skylark", "N-body 1985", "1", "1985-01", "1991-12", [w("2.5 I4 91"), w("3.0 V6 112", fin="1988-12"), w("3.3 V6 162", "1989-01")], portes=4, places=5,
   reservoir=51, remarques="Skylark et Somerset ; " + IND)
mg(L, "Century", "A-body 1973", "1", "1973-01", "1977-12", [w("3.8 V6 112", "1975-01"), w("5.7 V8 142"), w("7.5 V8 254", fin="1975-12")], portes=2, places=5,
   reservoir=83, remarques="Century et Regal « Colonnade » ; " + IND)
mg(L, "Century", "A-body 1978", "1", "1977-10", "1981-12", [w("3.8 V6 107"), w("3.8 V6 Turbo 172", "1979-01", "1980-12"), w("4.9 V8 142", fin="1979-12"), w("5.0 V8 147")],
   portes=4, places=5, reservoir=68, remarques="Plateforme A réduite (dite G-body dès 1982), dont Turbo Coupe ; " + IND)
mg(L, "Century", "A-body 1982", "1", "1981-09", "1996-12",
   [w("2.5 I4 91"), w("2.8 V6 113", fin="1985-12"), w("3.0 V6 112", fin="1985-12"), w("3.8 V6 142", "1986-01", "1988-12"), w("3.3 V6 162", "1989-01"), w("3.1 V6 142", "1994-01")],
   portes=4, places=6, reservoir=62, remarques="Traction avant, berline, coupé et break ; " + IND)
mg(L, "Regal", "W-body 1988", "1", "1987-10", "1996-12", [w("2.8 V6 132", fin="1989-12"), w("3.1 V6 142", "1990-01"), w("3.8 V6 167", "1990-01")], portes=2, places=5,
   reservoir=62, remarques="Coupé puis berline (1991), traction avant ; " + IND)
mg(L, "Skyhawk", "H-body", "1", "1974-09", "1980-12", [w("3.8 V6 112")], portes=3, places=4, reservoir=70, remarques="Coupé compact (base Chevrolet Monza) ; " + IND)
mg(L, "Skyhawk", "J-body", "1", "1981-09", "1989-12", [w("1.8 I4 89"), w("2.0 I4 91", "1983-01")], portes=4, places=5, reservoir=51, remarques="Dont T-Type turbo ; " + IND)

MOT = Motorisations("Buick", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Buick": L}
MOTEURS = MOT.moteurs()
