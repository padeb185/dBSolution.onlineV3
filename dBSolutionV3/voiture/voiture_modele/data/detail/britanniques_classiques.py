"""Britanniques manquantes (1945-1993) : Jensen, AC, Reliant, Bristol, Standard, Wolseley, Riley d'après-guerre (après la RM),
Jowett, Armstrong Siddeley et Allard.
Moteurs repris : BMC (bmc_classiques.py), MG XPAG (mg.py), Austin 4 litres (vanden_plas.py), V8 Chrysler (plymouth.py),
Lotus 907 (lotus.py), V8 Ford 260 / 289 (rootes_classiques.py), 428 (ford_usa_course.py), V8 Ford 3.6 (matford.py),
Essex (ginetta.py), Cologne 2.8 (ford_complement.py), CVH (ford.py). Moteurs propres des marques ajoutés.
Puissances en ch (bhp × 1,014) ; Bristol ne publiait pas la puissance de ses V8 (valeurs usuelles).
Couples, réservoirs et freins indicatifs, à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from . import bmc_classiques as bc
from . import innocenti as inn
from . import mg as mgm
from . import vanden_plas as vp
from . import plymouth as pl
from . import lotus as lo
from . import rootes_classiques as rc
from . import ford_usa_course as fuc
from . import matford as mf
from . import ginetta as gi
from . import ford_complement as fco
from . import ford as fo

E_, C = "ESS", "CHAINE"


def a(l, n, rpm, nmrpm, q, d=C, h="20W50", t="ATM", **kw):
    return f(t, E_, l, d, n, rpm, nmrpm, h, q, 5000, **kw)


def v(nom, fam, nm, debut=None, fin=None):
    sp = {k: x for k, x in (("debut", debut), ("fin", fin)) if x}
    return (nom, fam, nm, sp) if sp else (nom, fam, nm)


FAMILLES = {
    **{k: bc.FAMILLES[k] for k in ("BMC-A-1.0", "BMC-A-1.1", "BMC-A-1.3", "BMC-B-1.5", "BMC-B-1.6", "BMC-B-1.8",
                                   "BMC-C-2.6", "BMC-C-2.9", "BMC-E6-2.2")},
    "BMC-A-0.85": inn.FAMILLES["BMC-A-0.85"],
    "MG-XPAG-1.25": mgm.FAMILLES["MG-XPAG-1.25"], "AUSTIN-D-4.0": vp.FAMILLES["AUSTIN-D-4.0"],
    "B-6.3": pl.FAMILLES["B-6.3"], "RB-7.2": pl.FAMILLES["RB-7.2"], "LA-5.9": pl.FAMILLES["LA-5.9"], "POLY-5.2": pl.FAMILLES["POLY-5.2"],
    "B-5.9": a(5.9, 8, 4800, 2800, 4.7, h="10W40", a="V"),
    "LOTUS-907-2.0": lo.FAMILLES["LOTUS-907-2.0"],
    "FORD-260-4.3": rc.FAMILLES["FORD-260-4.3"], "FORD-289-4.7": rc.FAMILLES["FORD-289-4.7"], "FORD-428-7.0": fuc.FAMILLES["FORD-428-7.0"],
    "FORD-FE-427-7.0": a(7.0, 8, 6000, 3700, 5.7, h="10W40", a="V"),
    "FORD-V8-3.6": mf.FAMILLES["FORD-V8-3.6"], "ESSEX-3.0V6": gi.FAMILLES["ESSEX-3.0V6"], "COLOGNE-2.8": fco.FAMILLES["COLOGNE-2.8"],
    "CVH-1.3": fo.FAMILLES["CVH-1.3"], "CVH-1.6": fo.FAMILLES["CVH-1.6"],
    "AC-L6-2.0": a(2.0, 6, 4500, 2500, 5.0, d="NC"),
    "BRISTOL-L6-2.0": a(2.0, 6, 5000, 3500, 5.0, d="NC"), "BRISTOL-L6-2.2": a(2.2, 6, 5000, 3500, 5.0, d="NC"),
    "RELIANT-SV-0.75": a(0.75, 4, 4000, 2200, 2.5, d="NC", h="SAE30"), "RELIANT-0.6": a(0.6, 4, 5000, 3000, 2.5),
    "RELIANT-0.75": a(0.75, 4, 5500, 3500, 2.5), "RELIANT-0.85": a(0.85, 4, 5500, 3500, 2.5),
    "STANDARD-0.8": a(0.8, 4, 4500, 2800, 3.0), "STANDARD-0.95": a(0.95, 4, 5000, 3000, 3.0),
    "STANDARD-1.7": a(1.7, 4, 4500, 2500, 4.5, d="NC"), "STANDARD-2.1": a(2.1, 4, 4200, 2000, 4.5, d="NC"),
    "STANDARD-L6-2.0": a(2.0, 6, 5000, 2500, 4.5),
    "WOLSELEY-L6-2.2": a(2.2, 6, 4600, 2500, 5.5),
    "JOWETT-B2-1.0": a(1.0, 2, 3500, 2000, 3.5, d="NC", h="SAE30"), "JOWETT-B4-1.5": a(1.5, 4, 4500, 2600, 4.5, d="NC"),
    "AS-L6-2.0": a(2.0, 6, 4200, 2200, 5.0, d="NC", h="SAE30"), "AS-L6-2.3": a(2.3, 6, 4200, 2200, 5.0, d="NC", h="SAE30"),
    "AS-L4-2.3": a(2.3, 4, 5000, 3000, 5.0, d="NC"), "AS-L6-3.4": a(3.4, 6, 4700, 2000, 6.5, d="NC"), "AS-L6-4.0": a(4.0, 6, 5000, 2500, 6.5, d="NC"),
}


def motoriste(fam):
    if fam.startswith(("BMC", "AUSTIN")):
        return "BMC"
    if fam.startswith(("B-", "RB-", "LA-", "POLY-")):
        return pl.motoriste(fam)
    if fam.startswith(("FORD", "ESSEX", "COLOGNE", "CVH")):
        return "Ford"
    for p, m in (("MG-", "MG"), ("LOTUS", "Lotus"), ("AC-", "AC"), ("BRISTOL", "Bristol"), ("RELIANT", "Reliant"), ("STANDARD", "Standard"),
                 ("WOLSELEY", "Wolseley"), ("JOWETT", "Jowett"), ("AS-", "Armstrong Siddeley")):
        if fam.startswith(p):
            return m
    return "BMC"


IND = "couple, réservoir et freins indicatifs, à vérifier"
LIGNES = {}


def marque(nom):
    LIGNES[nom] = (SaisieMoteurs(FAMILLES, nom, motoriste), [])
    return LIGNES[nom]


# ================================================================ Jensen
mj, LJ = marque("Jensen")
mj(LJ, "541", "541", "1", "1954-01", "1963-12", [v("4.0 L6 132", "AUSTIN-D-4.0", 271, fin="1957-12"), v("541 R 4.0 L6 152", "AUSTIN-D-4.0", 285, "1957-10")],
   portes=2, places=4, reservoir=68, remarques="Coupé en polyester, moteur Austin ; 541 S jusqu'en 1963 ; " + IND)
mj(LJ, "C-V8", "C-V8", "1", "1962-10", "1966-12", [v("5.9 V8 309", "B-5.9", 488, fin="1963-12"), v("Mk II / III 6.3 V8 335", "B-6.3", 576, "1963-10")],
   portes=2, places=4, reservoir=73, remarques="V8 Chrysler, boîte automatique TorqueFlite ; " + IND)
mj(LJ, "Interceptor", "Interceptor", "1", "1966-10", "1976-12",
   [v("6.3 V8 330", "B-6.3", 576, fin="1971-06"), v("7.2 V8 335", "RB-7.2", 515, "1971-07"), v("SP 7.2 V8 390", "RB-7.2", 556, "1971-07", "1973-12")],
   portes=2, places=4, reservoir=91, remarques="Carrosserie Touring de Milan ; cabriolet dès 1974 ; " + IND)
mj(LJ, "FF", "FF", "1", "1966-10", "1971-12", [v("6.3 V8 330", "B-6.3", 576)], portes=2, places=4, reservoir=91,
   remarques="Première voiture de série à transmission intégrale Ferguson et antiblocage Dunlop Maxaret ; " + IND)
mj(LJ, "Jensen-Healey", "Jensen-Healey", "1", "1972-03", "1976-05", [v("2.0 16V 146", "LOTUS-907-2.0", 182)], portes=2, places=2, reservoir=52,
   remarques="Roadster à moteur Lotus 907 ; Jensen GT (break de chasse) en 1975-1976 ; " + IND)
for _d in LJ:
    if _d["modele"] in ("C-V8", "Interceptor", "FF"):
        _d["boites"] = [("Jensen", "BVA 3 rapports")]

# ================================================================ AC
mc, LC = marque("AC")
mc(LC, "Ace", "Ace", "1", "1953-10", "1963-12", [v("2.0 L6 86", "AC-L6-2.0", 149), v("Bristol 2.0 L6 127", "BRISTOL-L6-2.0", 167, "1956-01", "1961-12")],
   portes=2, places=2, reservoir=59, remarques="Roadster à châssis tubulaire (Tojeiro) ; Aceca (coupé) ; " + IND)
mc(LC, "Cobra", "Cobra", "1", "1962-01", "1967-12",
   [v("260 4.3 V8 264", "FORD-260-4.3", 366, fin="1963-03"), v("289 4.7 V8 275", "FORD-289-4.7", 426, "1963-01"), v("427 7.0 V8 431", "FORD-FE-427-7.0", 651, "1965-01")],
   portes=2, places=2, reservoir=68, remarques="Ace à V8 Ford, projet de Carroll Shelby ; " + IND)
mc(LC, "428", "428", "1", "1966-01", "1973-12", [v("7.0 V8 350", "FORD-428-7.0", 624)], portes=2, places=2, reservoir=82,
   remarques="Coupé et cabriolet Frua ; " + IND)
mc(LC, "3000ME", "3000ME", "1", "1979-03", "1984-12", [v("3.0 V6 140", "ESSEX-3.0V6", 236)], portes=2, places=2, reservoir=59,
   remarques="Coupé à moteur central, environ 100 ex. ; " + IND)
for _d in LC:
    if _d["modele"] in ("Cobra", "3000ME"):
        _d["boites"] = [("AC", "BVM 4 rapports")] if _d["modele"] == "Cobra" else [("AC", "BVM 5 rapports")]

# ================================================================ Reliant
mr, LR = marque("Reliant")
mr(LR, "Regal", "Regal", "1", "1953-01", "1973-10", [v("0.75 17", "RELIANT-SV-0.75", 38, fin="1962-12"), v("3/25 0.6 25", "RELIANT-0.6", 39, "1962-09")],
   portes=2, places=4, reservoir=27, remarques="Trois-roues ; moteur aluminium Reliant dès la Regal 3/25 ; " + IND)
mr(LR, "Robin", "Robin", "1", "1973-10", "1981-12", [v("0.75 33", "RELIANT-0.75", 53, fin="1975-09"), v("0.85 41", "RELIANT-0.85", 62, "1975-10")],
   portes=3, places=4, reservoir=27, remarques="Trois-roues en polyester (Ogle) ; " + IND)
mr(LR, "Rialto", "Rialto", "1", "1981-10", "1998-12", [v("0.85 41", "RELIANT-0.85", 62)], portes=3, places=4, reservoir=27, remarques="Trois-roues ; " + IND)
mr(LR, "Kitten", "Kitten", "1", "1975-01", "1982-12", [v("0.85 41", "RELIANT-0.85", 62)], portes=2, places=4, reservoir=27,
   remarques="Version quatre roues de la Robin ; " + IND)
mr(LR, "Scimitar GT", "SE4", "1", "1964-10", "1970-12", [v("3.0 V6 146", "ESSEX-3.0V6", 234)], portes=2, places=4, reservoir=77,
   remarques="Coupé Ogle ; six cylindres Ford Zephyr (1964-1966) non saisi ; " + IND)
mr(LR, "Scimitar GTE", "SE5 / SE6", "1", "1968-10", "1980-12", [v("3.0 V6 140", "ESSEX-3.0V6", 236)], portes=3, places=4, reservoir=77,
   remarques="Break de chasse, voiture de la princesse Anne ; " + IND)
mr(LR, "Scimitar GTE", "SE6b / SE8b", "1", "1980-01", "1986-12", [v("2.8 V6 137", "COLOGNE-2.8", 216)], portes=3, places=4, reservoir=77,
   remarques="GTE et GTC (cabriolet) à moteur Cologne ; " + IND)
mr(LR, "Scimitar SS1", "SS1", "1", "1984-10", "1990-12", [v("1.3 70", "CVH-1.3", 100), v("1.6 97", "CVH-1.6", 132)], portes=2, places=2, reservoir=45,
   remarques="Roadster Michelotti ; version 1.8 Turbo Nissan non saisie ; " + IND)

# ================================================================ Bristol
mb, LB = marque("Bristol")
mb(LB, "400", "400", "1", "1947-01", "1950-12", [v("2.0 L6 81", "BRISTOL-L6-2.0", 145)], portes=2, places=4, reservoir=77,
   remarques="Dérivée de la BMW 326 / 328 (réparations de guerre) ; " + IND)
mb(LB, "401 / 403", "401", "1", "1948-10", "1955-12", [v("401 2.0 L6 86", "BRISTOL-L6-2.0", 149, fin="1953-12"), v("403 2.0 L6 101", "BRISTOL-L6-2.0", 158, "1953-05")],
   portes=2, places=5, reservoir=77, remarques="Carrosserie Superleggera Touring ; " + IND)
mb(LB, "405", "405", "1", "1954-10", "1958-12", [v("2.0 L6 107", "BRISTOL-L6-2.0", 166)], portes=4, places=4, reservoir=82, remarques="Seule Bristol à quatre portes ; " + IND)
mb(LB, "406", "406", "1", "1958-08", "1961-12", [v("2.2 L6 107", "BRISTOL-L6-2.2", 176)], portes=2, places=4, reservoir=82, remarques=IND)
mb(LB, "407-410", "407", "1", "1961-10", "1969-12", [v("5.2 V8 253", "POLY-5.2", 461)], portes=2, places=4, reservoir=82,
   remarques="407, 408, 409 et 410, V8 Chrysler et boîte TorqueFlite ; " + IND)
mb(LB, "411", "411", "1", "1969-10", "1976-12", [v("6.3 V8 340", "B-6.3", 576)], portes=2, places=4, reservoir=82, remarques=IND)
mb(LB, "603", "603", "1", "1976-10", "1982-12", [v("5.9 V8 180", "LA-5.9", 380)], portes=2, places=4, reservoir=82,
   remarques="603 E (5,2 l) et 603 S (5,9 l) ; " + IND)
mb(LB, "Britannia", "603", "2", "1982-10", "1993-12", [v("5.9 V8 180", "LA-5.9", 380)], portes=2, places=4, reservoir=82,
   remarques="Brigand (Turbo) non saisie ; " + IND)
for _d in LB:
    if _d["modele"] in ("407-410", "411", "603", "Britannia"):
        _d["boites"] = [("Bristol", "BVA 3 rapports")]

# ================================================================ Standard
mt, LT = marque("Standard")
mt(LT, "Vanguard", "Phase I-III", "1", "1948-07", "1961-12", [v("2.1 69", "STANDARD-2.1", 146)], portes=4, places=6, reservoir=55,
   remarques="Moteur 2 088 cm³ partagé avec le tracteur Ferguson TE20 ; Diesel Standard (1954-1956) non saisi ; " + IND)
mt(LT, "Vanguard Six", "Phase III", "1", "1960-10", "1963-12", [v("2.0 L6 81", "STANDARD-L6-2.0", 147)], portes=4, places=6, reservoir=55, remarques=IND)
mt(LT, "Ensign", "Ensign", "1", "1957-01", "1963-12", [v("1.7 61", "STANDARD-1.7", 122)], portes=4, places=5, reservoir=55, remarques=IND)
mt(LT, "Eight / Ten / Pennant", "SC", "1", "1953-09", "1960-12",
   [v("Eight 0.8 26", "STANDARD-0.8", 52), v("Ten 0.95 33", "STANDARD-0.95", 65, "1954-01"), v("Pennant 0.95 38", "STANDARD-0.95", 68, "1957-10")],
   portes=4, places=4, reservoir=32, remarques="Moteur repris par la Triumph Herald ; " + IND)

# ================================================================ Wolseley
mw, LW = marque("Wolseley")
mw(LW, "6/80", "6/80", "1", "1948-10", "1954-12", [v("2.2 L6 73", "WOLSELEY-L6-2.2", 142)], portes=4, places=6, reservoir=55,
   remarques="Arbre à cames en tête ; voiture de police ; " + IND)
mw(LW, "4/44 / 15/50", "4/44", "1", "1952-10", "1958-06", [v("4/44 1.25 47", "MG-XPAG-1.25", 87, fin="1956-06"), v("15/50 1.5 51", "BMC-B-1.5", 106, "1956-06")],
   portes=4, places=5, reservoir=45, remarques="Jumelle de la MG Magnette ZA ; " + IND)
mw(LW, "6/90", "6/90", "1", "1954-10", "1959-04", [v("2.6 L6 96", "BMC-C-2.6", 183)], portes=4, places=6, reservoir=55, remarques=IND)
mw(LW, "1500", "1500", "1", "1957-04", "1965-04", [v("1.5 51", "BMC-B-1.5", 106)], portes=4, places=4, reservoir=32,
   remarques="Plateforme de la Morris Minor ; jumelle de la Riley One-Point-Five ; " + IND)
mw(LW, "15/60 / 16/60", "Farina", "1", "1958-12", "1971-04", [v("15/60 1.5 53", "BMC-B-1.5", 112, fin="1961-09"), v("16/60 1.6 62", "BMC-B-1.6", 122, "1961-10")],
   portes=4, places=5, reservoir=45, remarques="Carrosserie Farina ; " + IND)
mw(LW, "6/99 / 6/110", "Farina", "1", "1959-07", "1968-03", [v("6/99 2.9 L6 104", "BMC-C-2.9", 216, fin="1961-09"), v("6/110 2.9 L6 122", "BMC-C-2.9", 221, "1961-10")],
   portes=4, places=5, reservoir=73, remarques="Jumelle de l'Austin Westminster ; " + IND)
mw(LW, "Hornet", "ADO15", "1", "1961-10", "1969-12", [v("0.85 35", "BMC-A-0.85", 60, fin="1963-02"), v("1.0 39", "BMC-A-1.0", 70, "1963-03")],
   portes=2, places=4, reservoir=25, remarques="Mini à malle arrière ; " + IND)
mw(LW, "1100 / 1300", "ADO16", "1", "1965-09", "1973-12", [v("1100 1.1 56", "BMC-A-1.1", 84, fin="1967-10"), v("1300 1.3 66", "BMC-A-1.3", 98, "1967-10")],
   portes=4, places=5, reservoir=36, remarques=IND)
mw(LW, "18/85 / Six", "ADO17", "1", "1967-03", "1975-03", [v("18/85 1.8 86", "BMC-B-1.8", 137, fin="1972-02"), v("Six 2.2 L6 111", "BMC-E6-2.2", 168, "1972-03")],
   portes=4, places=5, reservoir=48, remarques="Puis Wolseley 18-22 (Princess) ; " + IND)

# ================================================================ Riley (après la RM)
mi, LI = marque("Riley")
mi(LI, "One-Point-Five", "1.5", "1", "1957-11", "1965-04", [v("1.5 69", "BMC-B-1.5", 111)], portes=4, places=4, reservoir=32,
   remarques="Plateforme de la Morris Minor, deux carburateurs SU ; " + IND)
mi(LI, "2.6", "2.6", "1", "1957-08", "1959-05", [v("2.6 L6 103", "BMC-C-2.6", 190)], portes=4, places=6, reservoir=55, remarques="Jumelle de la Wolseley 6/90 ; " + IND)
mi(LI, "4/68 / 4/72", "Farina", "1", "1959-04", "1969-10", [v("4/68 1.5 67", "BMC-B-1.5", 113, fin="1961-09"), v("4/72 1.6 69", "BMC-B-1.6", 123, "1961-10")],
   portes=4, places=5, reservoir=45, remarques="Carrosserie Farina ; " + IND)
mi(LI, "Elf", "ADO15", "1", "1961-10", "1969-12", [v("0.85 35", "BMC-A-0.85", 60, fin="1963-02"), v("1.0 39", "BMC-A-1.0", 70, "1963-03")],
   portes=2, places=4, reservoir=25, remarques="Mini à malle arrière ; " + IND)
mi(LI, "Kestrel", "ADO16", "1", "1965-10", "1969-07", [v("1100 1.1 56", "BMC-A-1.1", 84, fin="1967-10"), v("1300 1.3 66", "BMC-A-1.3", 98, "1967-10"),
   v("1300 1.3 71", "BMC-A-1.3", 99, "1968-10")], portes=4, places=5, reservoir=36, remarques="Riley 1300 en 1969 ; " + IND)

# ================================================================ Jowett
mo, LO = marque("Jowett")
mo(LO, "Bradford", "Bradford", "1", "1946-01", "1953-12", [v("1.0 25", "JOWETT-B2-1.0", 65)], portes=2, places=2, reservoir=36,
   remarques="Utilitaire léger à bicylindre à plat ; " + IND)
mo(LO, "Javelin", "Javelin", "1", "1947-01", "1953-12", [v("1.5 51", "JOWETT-B4-1.5", 103)], portes=4, places=5, reservoir=36,
   remarques="Quatre cylindres à plat, carrosserie aérodynamique ; " + IND)
mo(LO, "Jupiter", "Jupiter", "1", "1950-01", "1954-12", [v("1.5 61", "JOWETT-B4-1.5", 114)], portes=2, places=2, reservoir=45,
   remarques="Cabriolet, victoire de classe au Mans 1950 ; " + IND)

# ================================================================ Armstrong Siddeley
ma, LA = marque("Armstrong Siddeley")
ma(LA, "Lancaster / Hurricane / Whitley", "16 / 18 HP", "1", "1945-05", "1953-12",
   [v("16 HP 2.0 L6 71", "AS-L6-2.0", 143, fin="1949-12"), v("18 HP 2.3 L6 76", "AS-L6-2.3", 158, "1949-01")], portes=4, places=5, reservoir=50,
   remarques="Lancaster (berline), Hurricane (cabriolet), Typhoon et Whitley ; boîte présélective proposée ; " + IND)
ma(LA, "Sapphire 346", "346", "1", "1952-10", "1958-12", [v("3.4 L6 127", "AS-L6-3.4", 250), v("3.4 L6 152", "AS-L6-3.4", 258, "1953-06")],
   portes=4, places=6, reservoir=77, remarques="Boîte présélective Wilson ou manuelle ; " + IND)
ma(LA, "234 / 236", "Sapphire", "1", "1955-10", "1958-12", [v("234 2.3 L4 122", "AS-L4-2.3", 178), v("236 2.3 L6 86", "AS-L6-2.3", 165)],
   portes=4, places=5, reservoir=59, remarques=IND)
ma(LA, "Star Sapphire", "Star Sapphire", "1", "1958-10", "1960-12", [v("4.0 L6 167", "AS-L6-4.0", 313)], portes=4, places=6, reservoir=77,
   remarques="Boîte automatique Borg-Warner ; dernière Armstrong Siddeley ; " + IND)
for _d in LA:
    if _d["modele"] == "Star Sapphire":
        _d["boites"] = [("Armstrong Siddeley", "BVA 3 rapports")]
    else:  # boîte synchronisée ou présélective Wilson au choix
        _d["boites"] = [("Armstrong Siddeley", "BVM 4 rapports"), ("Armstrong Siddeley", "Présélective Wilson 4 rapports")]

# ================================================================ Allard
ml, LL = marque("Allard")
ml(LL, "K1 / L / M", "K1", "1", "1946-01", "1950-12", [v("3.6 V8 86", "FORD-V8-3.6", 203)], portes=2, places=4, reservoir=68,
   remarques="Châssis Allard à V8 Ford « flathead » ; " + IND)
ml(LL, "P1", "P1", "1", "1949-01", "1952-12", [v("3.6 V8 86", "FORD-V8-3.6", 203)], portes=2, places=5, reservoir=68,
   remarques="Berline, victoire au Rallye Monte-Carlo 1952 (Sydney Allard) ; " + IND)

for _d in LL:
    _d["boites"] = [("Allard", "BVM 3 rapports")]  # boîte Ford

DETAIL = {nom: l for nom, (_m, l) in LIGNES.items()}
MOTEURS = {}
for _n, (_m, _l) in LIGNES.items():
    _M = Motorisations(_n, FAMILLES, _m.table, _m.eres, prefixes=())
    _M.lier(_l)
    for _k, _x in _M.moteurs().items():
        _deja = {m["code_moteur"] for m in MOTEURS.get(_k, [])}
        MOTEURS.setdefault(_k, []).extend(m for m in _x if m["code_moteur"] not in _deja)
