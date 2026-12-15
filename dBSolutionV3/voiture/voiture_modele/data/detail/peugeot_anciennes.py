"""Peugeot (modèles anciens absents de peugeot.py et peugeot_classiques.py) : générations, phases, motorisations (marché français)
et moteurs liés.
Type 3 (moteur Daimler construit par Panhard & Levassor), Bébé, Type 153, Quadrilette, 5 CV (Type 172), Type 177, Type 183,
Type 190, 301, 401, 601, 302, 402, 403, 404, 504 (berline et coupé / cabriolet), 604 et utilitaires J7, J9 et J5.
Moteurs XN1, XD3 et XD3T repris de peugeot_classiques.py ; moteurs d'avant-guerre, 403, XC, XM, Indenor et V6 PRV ajoutés.
Puissances en ch. Données d'avant-guerre et des années 1950-1970 indicatives, à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from . import peugeot_classiques as pc

E_, D, C = "ESS", "DSL", "CHAINE"


def anc(l, n, rpm, nmrpm, q, a="EN_LIGNE"):
    return f("ATM", E_, l, "NC", n, rpm, nmrpm, "SAE30", q, 3000, a=a)


def ess(l, rpm, nmrpm, q=4.0, h="20W50", km=5000, t="ATM"):
    return f(t, E_, l, C, 4, rpm, nmrpm, h, q, km)


def dsl(l, rpm, nmrpm, q=5.0, t="ATM"):
    return f(t, D, l, C, 4, rpm, nmrpm, "15W40", q, 5000)


ANCIENS = {
    "PEU-DAIMLER-0.6": anc(0.56, 2, 750, 500, 1.0, a="V"),
    "PEU-BEBE-0.86": anc(0.86, 4, 2000, 1200, 1.5),
    "PEU-153-3.0": anc(2.95, 4, 1800, 1000, 5.0),
    "PEU-QUAD-0.67": anc(0.67, 4, 2000, 1200, 1.5),
    "PEU-172-0.72": anc(0.72, 4, 2600, 1400, 1.5),
    "PEU-177-1.5": anc(1.52, 4, 2800, 1500, 3.5),
    "PEU-183-2.0": anc(1.99, 6, 3000, 1600, 4.5),
    "PEU-301-1.5": anc(1.47, 4, 3500, 2000, 4.0),
    "PEU-401-1.7": anc(1.72, 4, 3500, 2000, 4.0),
    "PEU-601-2.1": anc(2.15, 6, 3500, 2000, 5.0),
    "PEU-302-1.8": anc(1.76, 4, 3500, 2000, 4.0),
    "PEU-402-2.0": anc(1.99, 4, 3500, 2000, 4.5),
    "PEU-403-1.5": ess(1.47, 4900, 2500),
    "PEU-403-1.3": ess(1.29, 5000, 2500),
    "PEU-XC-1.6": ess(1.62, 5600, 2500),
    "PEU-XC-1.6-INJ": ess(1.62, 5500, 3000),
    "PEU-XM-1.8": ess(1.8, 5500, 3000, h="15W40", km=7500),
    "INDENOR-1.8D": dsl(1.82, 4000, 2000),
    "INDENOR-XD88-1.9D": dsl(1.95, 4500, 2250),
    "INDENOR-XD90-2.1D": dsl(2.11, 4500, 2250),
    "INDENOR-XD2-2.3D": dsl(2.3, 4500, 2000),
    "INDENOR-XD2S-2.3TD": dsl(2.3, 4150, 2000, t="TURBO"),
    "PRV-2.7": f("ATM", E_, 2.66, C, 6, 5750, 3000, "15W40", 5.0, 7500, a="V"),
}
FAMILLES = {**ANCIENS, **{k: pc.FAMILLES[k] for k in ("XN1", "XD3", "XD3T")}}

mg = SaisieMoteurs(FAMILLES, "Peugeot")
L = []
IND = "données indicatives"


def v(nom, fam, nm, debut=None, fin=None):
    sp = {k: x for k, x in (("debut", debut), ("fin", fin)) if x}
    return (nom, fam, nm, sp) if sp else (nom, fam, nm)


B = dict(portes=4, places=5)

# ---------------------------------------------------------------- pionnières et avant-guerre
mg(L, "Type 3", "Type 3", "1", "1891-01", "1894-12", [v("0.6 V2 2", "PEU-DAIMLER-0.6", 6)], portes=0, places=2, reservoir=10,
   remarques="Types 2 à 8, moteur Daimler construit sous licence par Panhard & Levassor ; " + IND)
mg(L, "Bébé", "BP1", "1", "1913-01", "1916-12", [v("0.86 10", "PEU-BEBE-0.86", 30)], portes=2, places=2, reservoir=20,
   remarques="Dessinée par Ettore Bugatti ; " + IND)
mg(L, "Type 153", "153", "1", "1913-01", "1926-12", [v("3.0 L4 30", "PEU-153-3.0", 150)], **B, reservoir=60, remarques="Types 153 B, BR et BS ; " + IND)
mg(L, "Quadrilette", "161", "1", "1920-01", "1924-12", [v("0.67 L4 10", "PEU-QUAD-0.67", 28)], portes=2, places=2, reservoir=20,
   remarques="Types 161 et 161 E, places en tandem puis côte à côte ; " + IND)
mg(L, "5 CV", "172", "1", "1924-01", "1929-12", [v("0.72 L4 11", "PEU-172-0.72", 32)], portes=2, places=2, reservoir=25,
   remarques="Types 172 BC, BS et R ; " + IND)
mg(L, "Type 177", "177", "1", "1925-01", "1929-12", [v("1.5 L4 26", "PEU-177-1.5", 70)], **B, reservoir=40, remarques="Types 177 B, M et R ; " + IND)
mg(L, "Type 183", "183", "1", "1928-01", "1931-12", [v("2.0 L6 35", "PEU-183-2.0", 95)], **B, reservoir=50, remarques="Six cylindres ; " + IND)
mg(L, "Type 190", "190", "1", "1928-01", "1931-12", [v("0.72 L4 14", "PEU-172-0.72", 35)], portes=2, places=2, reservoir=25,
   remarques="Successeur de la 5 CV ; " + IND)
mg(L, "301", "301", "1", "1932-04", "1936-12", [v("1.5 35", "PEU-301-1.5", 85)], **B, reservoir=40, remarques="Berline, coupé, cabriolet ; " + IND)
mg(L, "401", "401", "1", "1934-01", "1935-12", [v("1.7 44", "PEU-401-1.7", 100)], **B, reservoir=45,
   remarques="Dont Éclipse à toit rigide escamotable ; " + IND)
mg(L, "601", "601", "1", "1934-01", "1935-12", [v("2.1 L6 60", "PEU-601-2.1", 140)], **B, reservoir=55, remarques="Six cylindres, dont Éclipse ; " + IND)
mg(L, "302", "302", "1", "1936-10", "1938-12", [v("1.8 43", "PEU-302-1.8", 105)], **B, reservoir=45, remarques="Carrosserie « Fuseau Sochaux » ; " + IND)
mg(L, "402", "402", "1", "1935-10", "1942-12", [v("2.0 55", "PEU-402-2.0", 125), v("Légère 2.1 60", "PEU-402-2.0", 130, "1938-01")], **B, reservoir=50,
   remarques="402, 402 Légère, Éclipse et Darl'mat ; " + IND)

# ---------------------------------------------------------------- après-guerre
mg(L, "403", "403", "1", "1955-04", "1966-10",
   [v("1.5 58", "PEU-403-1.5", 102), v("1.3 54", "PEU-403-1.3", 92, "1960-10"), v("1.8 D 48", "INDENOR-1.8D", 103, "1959-01")], **B, reservoir=48,
   remarques="Berline, Familiale, Break, Cabriolet, Commerciale et pick-up ; dessinée par Pininfarina ; " + IND)
mg(L, "404", "404", "1", "1960-05", "1975-12",
   [v("1.6 72", "PEU-XC-1.6", 127), v("Injection 1.6 96", "PEU-XC-1.6-INJ", 140, "1962-10", "1970-12"), v("1.9 D 55", "INDENOR-XD88-1.9D", 115, "1964-01")],
   **B, reservoir=50, remarques="Berline, Break, Familiale, Coupé et Cabriolet (Pininfarina), pick-up ; " + IND)
mg(L, "504", "504", "1", "1968-09", "1983-12",
   [v("1.8 79", "PEU-XM-1.8", 140), v("2.0 93", "XN1", 160, "1970-09"), v("Injection 2.0 106", "XN1", 168, "1970-09"),
    v("2.1 D 65", "INDENOR-XD90-2.1D", 125, "1971-01", "1977-12"), v("2.3 D 70", "INDENOR-XD2-2.3D", 135, "1977-01"), v("2.5 D 76", "XD3", 150, "1980-01")],
   **B, reservoir=56, remarques="Berline, Break, Familiale ; pick-up produit au-delà de 1983 ; " + IND)
mg(L, "504 Coupé / Cabriolet", "504", "C", "1969-03", "1983-12",
   [v("Injection 2.0 106", "XN1", 168, fin="1983-12"), v("V6 2.7 136", "PRV-2.7", 206, "1974-09")], portes=2, places=4, reservoir=56,
   remarques="Dessinés et assemblés par Pininfarina ; " + IND)
mg(L, "604", "604", "1", "1975-03", "1985-12",
   [v("V6 2.7 136", "PRV-2.7", 206), v("V6 2.7 144", "PRV-2.7", 213, "1979-01"), v("2.3 TD 80", "INDENOR-XD2S-2.3TD", 186, "1979-10"),
    v("2.5 TD 95", "XD3T", 210, "1984-01")], **B, reservoir=70, remarques="Première berline turbodiesel européenne (1979) ; " + IND)

# ---------------------------------------------------------------- utilitaires
mg(L, "J7", "J7", "1", "1965-01", "1980-12", [v("1.6 63", "PEU-XC-1.6", 120), v("1.9 D 55", "INDENOR-XD88-1.9D", 115)], portes=3, places=3, reservoir=55,
   remarques="Fourgon à traction avant ; " + IND)
mg(L, "J9", "J9", "1", "1981-01", "1991-12", [v("2.0 74", "XN1", 150), v("2.5 D 76", "XD3", 150)], portes=3, places=3, reservoir=70,
   remarques="Fourgon (succède au J7), assemblé par Chausson ; " + IND)
mg(L, "J5", "280", "1", "1981-07", "1993-12", [v("1.8 69", "PEU-XM-1.8", 135), v("2.5 D 76", "XD3", 150), v("2.5 TD 95", "XD3T", 210, "1987-01")],
   portes=3, places=3, reservoir=80, remarques="Fourgon Sevel, jumeau du Citroën C25 et du Fiat Ducato ; " + IND)

MOT = Motorisations("Peugeot", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Peugeot": L}
MOTEURS = MOT.moteurs()
