"""Pontiac (modèles de 1926 à 1994 absents de pontiac.py) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Series 6-27 à 6-29, Big Six, Economy Eight, Deluxe Six / Eight, Tempest, LeMans, Grand Am (1973 et 1978), Ventura, Phoenix,
Astre, Sunbird, T1000, 6000 et Parisienne.
Puissances brutes (SAE gross) jusqu'en 1971, nettes ensuite, converties des hp en ch (× 1,014). Moteurs repris de pontiac.py,
oldsmobile.py, chevrolet_complement.py et cadillac_classiques.py ; moteurs d'avant-guerre, quatre cylindres « Trophy » et six cylindres
à arbre à cames en tête ajoutés. Données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from . import pontiac as po
from . import oldsmobile as ol
from . import chevrolet_complement as ch2
from . import cadillac_classiques as cc

E_, C = "ESS", "CHAINE"


def anc(l, n, rpm, nmrpm, q):
    return f("ATM", E_, l, "NC", n, rpm, nmrpm, "SAE30", q, 3000)


PONTIAC = {
    "PONT-L6-3.1": anc(3.1, 6, 2400, 1200, 4.5),
    "PONT-L6-3.3": anc(3.3, 6, 3000, 1400, 4.5),
    "PONT-L6-3.4": anc(3.4, 6, 3400, 1600, 4.7),
    "PONT-I8-3.7": anc(3.7, 8, 3400, 1600, 5.5),
    "PONT-I4-3.2": f("ATM", E_, 3.2, C, 4, 4800, 2800, "10W30", 4.7, 5000),
    "PONT-OHC-3.8": f("ATM", E_, 3.8, "COURROIE", 6, 5200, 3600, "10W30", 4.7, 5000),
    "PONT-OHC-4.1": f("ATM", E_, 4.1, "COURROIE", 6, 5200, 3600, "10W30", 4.7, 5000),
    **{k: po.FAMILLES[k] for k in ("PONT-I6-3.9", "PONT-I8-4.1", "PONT-V8-5.2", "PONT-V8-5.7", "PONT-V8-6.4", "PONT-V8-6.6", "PONT-V8-7.5",
                                   "PONT-V8-4.9", "IRON-DUKE-2.5", "GM-3800", "GM-V6-2.8", "GM-3.1", "SBC-5.7")},
}
AUTRES = {
    "BUICK-215-3.5": ol.FAMILLES["BUICK-215-3.5"], "OLDS-350D-5.7": ol.FAMILLES["OLDS-350D-5.7"], "GM-J-2.0": ol.FAMILLES["GM-J-2.0"],
    **{k: ch2.FAMILLES[k] for k in ("CHV-I6-3.8", "CHEVY-I6-4.1", "SBC-5.0", "CHV-VEGA-2.3", "CHV-I4-1.6")},
    "GM-I4-1.8": cc.FAMILLES["GM-I4-1.8"],
}
FAMILLES = {**PONTIAC, **AUTRES}


def motoriste(fam):
    if fam in ("BUICK-215-3.5",):
        return "Buick"
    if fam in ("OLDS-350D-5.7", "GM-J-2.0"):
        return "Oldsmobile"
    if fam in AUTRES:
        return "Chevrolet"
    return "Pontiac"


mg = SaisieMoteurs(FAMILLES, "Pontiac", motoriste)
L = []
IND = "marché nord-américain ; données indicatives"
M = {
    "3.1 L6 37": ("PONT-L6-3.1", 175), "3.3 L6 49": ("PONT-L6-3.3", 190), "3.3 L6 61": ("PONT-L6-3.3", 210), "3.7 L8 78": ("PONT-I8-3.7", 230),
    "3.4 L6 81": ("PONT-L6-3.4", 220), "3.9 L6 86": ("PONT-I6-3.9", 240), "4.1 L8 101": ("PONT-I8-4.1", 260),
    "3.2 I4 112": ("PONT-I4-3.2", 258), "3.2 I4 168": ("PONT-I4-3.2", 291), "3.5 V8 157": ("BUICK-215-3.5", 298), "5.3 V8 264": ("PONT-V8-5.2", 475),
    "3.8 I6 142": ("CHV-I6-3.8", 298), "3.8 OHC 167": ("PONT-OHC-3.8", 312), "3.8 OHC Sprint 210": ("PONT-OHC-3.8", 325),
    "4.1 OHC 177": ("PONT-OHC-4.1", 325), "4.1 OHC Sprint 218": ("PONT-OHC-4.1", 346), "5.3 V8 254": ("PONT-V8-5.2", 461),
    "5.7 V8 269": ("PONT-V8-5.7", 481), "6.6 V8 335": ("PONT-V8-6.6", 583), "4.1 I6 101": ("CHEVY-I6-4.1", 237), "5.7 V8 152": ("PONT-V8-5.7", 373),
    "6.6 V8 177": ("PONT-V8-6.6", 400), "6.6 V8 233": ("PONT-V8-6.6", 441), "7.5 V8 254": ("PONT-V8-7.5", 515), "3.8 V6 107": ("GM-3800", 251),
    "4.9 V8 137": ("PONT-V8-4.9", 319), "4.9 V8 152": ("PONT-V8-4.9", 339), "5.0 V8 147": ("SBC-5.0", 325), "5.7 V8 Diesel 106": ("OLDS-350D-5.7", 278),
    "4.1 I6 147": ("CHEVY-I6-4.1", 312), "5.7 V8 162": ("SBC-5.7", 366), "2.5 I4 91": ("IRON-DUKE-2.5", 180), "2.8 V6 113": ("GM-V6-2.8", 197),
    "2.8 V6 132": ("GM-V6-2.8", 217), "3.1 V6 142": ("GM-3.1", 251), "2.3 I4 79": ("CHV-VEGA-2.3", 163), "1.6 I4 71": ("CHV-I4-1.6", 111),
    "1.8 I4 89": ("GM-I4-1.8", 133), "2.0 I4 97": ("GM-J-2.0", 160),
}


def w(nom, debut=None, fin=None):
    fam, nm = M[nom]
    sp = {k: x for k, x in (("debut", debut), ("fin", fin)) if x}
    return (nom, fam, nm, sp) if sp else (nom, fam, nm)


B = dict(portes=4, places=5)
mg(L, "Series 6-27", "1926", "1", "1926-01", "1929-12", [w("3.1 L6 37", fin="1927-12"), w("3.3 L6 49", "1928-01")], **B, reservoir=50,
   remarques="Première Pontiac (« Chief of the Sixes »), Series 6-27 à 6-29 ; " + IND)
mg(L, "Big Six", "1930", "1", "1930-01", "1932-12", [w("3.3 L6 61")], **B, reservoir=55, remarques="Series 6-30 à 6-32 ; " + IND)
mg(L, "Economy Eight", "1933", "1", "1933-01", "1934-12", [w("3.7 L8 78")], **B, reservoir=60, remarques="Premier huit cylindres en ligne Pontiac ; " + IND)
mg(L, "Deluxe", "1935", "1", "1935-01", "1939-12", [w("3.4 L6 81", fin="1936-12"), w("3.9 L6 86", "1937-01"), w("4.1 L8 101", "1937-01")], **B, reservoir=60,
   remarques="Master / Deluxe Six et Deluxe Eight, « Silver Streak » ; " + IND)
mg(L, "Tempest", "Y-body", "1", "1960-10", "1963-12", [w("3.2 I4 112"), w("3.2 I4 168"), w("3.5 V8 157", fin="1962-12"), w("5.3 V8 264", "1963-01")],
   **B, reservoir=76, remarques="Quatre cylindres « Trophy 4 », boîte-pont arrière (transaxle), LeMans ; " + IND)
mg(L, "Tempest", "A-body 1964", "1", "1964-01", "1967-12", [w("3.8 I6 142", fin="1965-12"), w("3.8 OHC 167", "1966-01"), w("3.8 OHC Sprint 210", "1966-01"),
   w("5.3 V8 254")], portes=2, places=5, reservoir=76, remarques="Tempest et LeMans (GTO dans pontiac.py) ; " + IND)
mg(L, "LeMans", "A-body 1968", "1", "1968-01", "1972-12", [w("4.1 OHC 177", fin="1969-12"), w("4.1 OHC Sprint 218", fin="1969-12"), w("4.1 I6 147", "1970-01"),
   w("5.7 V8 269"), w("6.6 V8 335")], portes=2, places=5, reservoir=79, remarques="Tempest, LeMans et LeMans Sport ; " + IND)
mg(L, "LeMans", "A-body 1973", "1", "1973-01", "1977-12", [w("4.1 I6 101"), w("5.7 V8 152"), w("6.6 V8 177"), w("7.5 V8 254", fin="1974-12")],
   portes=2, places=5, reservoir=83, remarques="« Colonnade », dont Can Am (1977) ; " + IND)
mg(L, "LeMans", "A-body 1978", "1", "1977-10", "1981-12", [w("3.8 V6 107"), w("4.9 V8 137"), w("5.0 V8 147")], portes=4, places=5, reservoir=68,
   remarques="Intermédiaire réduite (G-body dès 1982) ; " + IND)
mg(L, "Grand Am", "A-body 1973", "1", "1973-01", "1975-12", [w("6.6 V8 233"), w("7.5 V8 254")], portes=2, places=5, reservoir=83,
   remarques="Grand Am « européenne » ; " + IND)
mg(L, "Grand Am", "A-body 1978", "1", "1977-10", "1980-12", [w("3.8 V6 107"), w("4.9 V8 137"), w("4.9 V8 152")], portes=2, places=5, reservoir=68, remarques=IND)
mg(L, "Ventura", "X-body", "1", "1970-09", "1972-12", [w("4.1 I6 147"), w("5.7 V8 162")], **B, reservoir=61, remarques="Ventura II (base Chevrolet Nova) ; " + IND)
mg(L, "Ventura", "X-body 1973", "1", "1973-01", "1979-12", [w("4.1 I6 101"), w("5.7 V8 152"), w("4.9 V8 137", "1977-01")], **B, reservoir=79,
   remarques="Ventura puis Phoenix (1977-1979) ; " + IND)
mg(L, "Phoenix", "X-body 1980", "1", "1979-04", "1984-12", [w("2.5 I4 91"), w("2.8 V6 113"), w("2.8 V6 132", "1981-01")], **B, reservoir=53,
   remarques="Traction avant ; " + IND)
mg(L, "Astre", "H-body", "1", "1975-01", "1977-12", [w("2.3 I4 79", fin="1976-12"), w("2.5 I4 91", "1977-01")], portes=3, places=4, reservoir=60,
   remarques="Base Chevrolet Vega ; " + IND)
mg(L, "Sunbird", "H-body", "1", "1975-09", "1980-12", [w("2.3 I4 79", fin="1976-12"), w("2.5 I4 91", "1977-01"), w("3.8 V6 107"), w("5.0 V8 147", "1977-01", "1979-12")],
   portes=2, places=4, reservoir=70, remarques="Coupé compact (base Monza) ; " + IND)
mg(L, "Sunbird", "J-body", "1", "1981-09", "1994-12", [w("1.8 I4 89", fin="1986-12"), w("2.0 I4 97", "1987-01"), w("3.1 V6 142", "1991-01")],
   portes=4, places=5, reservoir=51, remarques="J2000 puis Sunbird, dont GT turbo ; " + IND)
mg(L, "T1000", "T-body", "1", "1980-09", "1987-12", [w("1.6 I4 71")], portes=5, places=4, reservoir=47, remarques="Base Chevrolet Chevette ; " + IND)
mg(L, "6000", "A-body 1982", "1", "1981-09", "1991-12", [w("2.5 I4 91"), w("2.8 V6 113", fin="1984-12"), w("2.8 V6 132", "1985-01"), w("3.1 V6 142", "1990-01")],
   portes=4, places=6, reservoir=59, remarques="Berline et break, dont STE ; " + IND)
mg(L, "Parisienne", "B-body 1977", "1", "1983-01", "1986-12", [w("3.8 V6 107"), w("5.0 V8 147"), w("5.7 V8 Diesel 106")], portes=4, places=6, reservoir=79,
   remarques="Version Pontiac de la Chevrolet Caprice ; " + IND)

MOT = Motorisations("Pontiac", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Pontiac": L}
MOTEURS = MOT.moteurs()
