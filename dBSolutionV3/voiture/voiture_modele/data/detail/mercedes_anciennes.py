"""Mercedes-Benz manquants (1902-1996) : Simplex, Stuttgart (W02), Mannheim (W10), 170 (W15), 200 (W21), 130 H (W23), 150 H (W30),
170 H (W28), 290 (W18), 380 (W22), 500 K (W29), 230 (W143 / W153), 260 D (W138), 320 (W142), et utilitaires L 319, T2
« Düsseldorfer », T1 « Bremer Transporter » (207 D à 310) et MB 100.
Moteurs d'après-guerre (M115, M102, M121, OM615, OM616, OM636, OM602) repris de mercedes.py ; moteurs d'avant-guerre ajoutés.
Compresseur saisi en type « TURBO » comme dans mercedes_complement.py. Puissances en ch ; couples, réservoirs et freins indicatifs.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from . import mercedes as mb

E_, D = "ESS", "DSL"


def a(l, n, rpm, nmrpm, q, km=3000, t="ATM", c=E_, d="NC"):
    return f(t, c, l, d, n, rpm, nmrpm, "SAE30", q, km)


def v(nom, fam, nm, debut=None, fin=None):
    sp = {k: x for k, x in (("debut", debut), ("fin", fin)) if x}
    return (nom, fam, nm, sp) if sp else (nom, fam, nm)


FAMILLES = {
    "MB-SIMPLEX-L4-6.8": a(6.8, 4, 1100, 800, 10.0, 2000),
    "MB-M02-L6-2.0": a(2.0, 6, 3400, 1800, 5.0), "MB-M11-L6-2.6": a(2.6, 6, 3400, 1800, 5.5),
    "MB-M10-L6-3.7": a(3.7, 6, 3300, 1800, 7.0), "MB-M15-L6-1.7": a(1.7, 6, 3200, 1800, 4.5),
    "MB-M21-L6-2.0": a(2.0, 6, 3400, 1800, 5.0), "MB-M23-L4-1.3": a(1.3, 4, 3400, 2000, 3.5),
    "MB-M30-L4-1.5": a(1.5, 4, 4600, 2800, 4.0), "MB-M136-L4-1.7": a(1.7, 4, 3200, 1800, 4.0),
    "MB-M18-L6-2.9": a(2.9, 6, 3200, 1800, 6.0), "MB-M22-L8-3.8": a(3.8, 8, 3200, 2000, 8.0),
    "MB-M22-L8-3.8C": a(3.8, 8, 3400, 2200, 8.0, t="TURBO"), "MB-M24-L8-5.0C": a(5.0, 8, 3400, 2200, 12.0, t="TURBO"),
    "MB-M143-L6-2.2": a(2.2, 6, 3600, 2000, 5.0), "MB-OM138-L4-2.6D": a(2.6, 4, 3000, 1800, 6.0, c=D),
    "MB-M142-L6-3.2": a(3.2, 6, 4000, 2200, 6.0), "MB-M142-L6-3.4": a(3.4, 6, 4000, 2200, 6.0),
    **{k: mb.FAMILLES[k] for k in ("M121-1.9", "M115-2.3", "M102-2.3", "OM636-1.8", "OM615-2.2", "OM616-2.4", "OM602-2.9T")},
}
mg = SaisieMoteurs(FAMILLES, "Mercedes-Benz")
L = []
IND = "modèle ancien : couple, réservoir et freins indicatifs, à vérifier"
UT = "utilitaire ; couple et freins indicatifs, à vérifier"

mg(L, "Simplex 40 PS", "Simplex", "1", "1902-03", "1909-12", [v("6.8 40", "MB-SIMPLEX-L4-6.8", 230)], portes=4, places=4, reservoir=80,
   remarques="Mercedes (Daimler-Motoren-Gesellschaft) ; transmission par chaînes ; " + IND)
mg(L, "Stuttgart", "W02", "1", "1926-01", "1933-12", [v("200 2.0 38", "MB-M02-L6-2.0", 105, fin="1929-12"), v("260 2.6 50", "MB-M11-L6-2.6", 140, "1928-01")],
   portes=4, places=5, reservoir=50, remarques="8/38 PS « Stuttgart 200 » puis « Stuttgart 260 » ; " + IND)
mg(L, "Mannheim", "W10", "1", "1929-01", "1934-12", [v("3.7 75", "MB-M10-L6-3.7", 210)], portes=4, places=5, reservoir=70, remarques="Mannheim 350 / 370 ; " + IND)
mg(L, "170", "W15", "1", "1931-10", "1936-12", [v("1.7 32", "MB-M15-L6-1.7", 90)], portes=4, places=4, reservoir=40,
   remarques="Première Mercedes à roues avant indépendantes ; " + IND)
mg(L, "200", "W21", "1", "1933-01", "1936-12", [v("2.0 40", "MB-M21-L6-2.0", 110)], portes=4, places=5, reservoir=45, remarques=IND)
mg(L, "130 H", "W23", "1", "1934-02", "1936-12", [v("1.3 26", "MB-M23-L4-1.3", 68)], portes=2, places=4, reservoir=30,
   remarques="Moteur arrière (Heckmotor), carrosserie « Cabrio-Limousine » ; " + IND)
mg(L, "150 H", "W30", "1", "1935-01", "1936-12", [v("1.5 55", "MB-M30-L4-1.5", 98)], portes=2, places=2, reservoir=35,
   remarques="Roadster sport à moteur central-arrière ; " + IND)
mg(L, "170 H", "W28", "1", "1936-01", "1939-12", [v("1.7 38", "MB-M136-L4-1.7", 100)], portes=4, places=4, reservoir=40, remarques="Moteur arrière ; " + IND)
mg(L, "290", "W18", "1", "1933-01", "1937-12", [v("2.9 68", "MB-M18-L6-2.9", 177)], portes=4, places=5, reservoir=65, remarques=IND)
mg(L, "380", "W22", "1", "1933-02", "1934-12", [v("3.8 L8 90", "MB-M22-L8-3.8", 230), v("3.8 L8 Compresseur 120", "MB-M22-L8-3.8C", 275)],
   portes=2, places=4, reservoir=90, remarques="Premier essieu arrière à double articulation chez Mercedes ; " + IND)
mg(L, "500 K", "W29", "500", "1934-01", "1936-12", [v("5.0 L8 Compresseur 160", "MB-M24-L8-5.0C", 400)], portes=2, places=2, reservoir=110,
   remarques="Roadster et cabriolets, remplacée par la 540 K ; compresseur enclenché pédale à fond ; " + IND)
mg(L, "230", "W143", "1", "1937-01", "1941-12", [v("2.2 55", "MB-M143-L6-2.2", 145)], portes=4, places=5, reservoir=45, remarques=IND)
mg(L, "230", "W153", "1", "1939-01", "1943-12", [v("2.2 55", "MB-M143-L6-2.2", 145)], portes=4, places=5, reservoir=50,
   remarques="Carrosserie moderne, empattement allongé ; " + IND)
mg(L, "260 D", "W138", "1", "1936-02", "1940-12", [v("2.6 D 45", "MB-OM138-L4-2.6D", 154)], portes=4, places=6, reservoir=40,
   remarques="Première voiture particulière Diesel de série ; nombreuses en taxi ; " + IND)
mg(L, "320", "W142", "1", "1937-01", "1942-12", [v("3.2 78", "MB-M142-L6-3.2", 196, fin="1938-12"), v("3.4 80", "MB-M142-L6-3.4", 210, "1938-01")],
   portes=4, places=5, reservoir=75, remarques=IND)
# ---------------------------------------------------------------- utilitaires
mg(L, "L 319", "L 319", "1", "1955-01", "1968-12", [v("D 1.8 D 43", "OM636-1.8", 101), v("1.9 65", "M121-1.9", 132, "1958-01")],
   portes=4, places=3, reservoir=60, remarques="Fourgon et minibus (O 319), cabine avancée ; " + UT)
mg(L, "T2", "T2", "1", "1967-01", "1986-12", [v("406 D 2.2 D 60", "OM615-2.2", 127, fin="1976-12"), v("407 D 2.4 D 65", "OM616-2.4", 137, "1974-01"),
   v("408 2.3 85", "M115-2.3", 165)], portes=4, places=3, reservoir=70, remarques="« Düsseldorfer Transporter » (L 406 à L 613) ; " + UT)
mg(L, "T1", "T1", "1", "1977-04", "1995-12",
   [v("207 D 2.4 D 65", "OM616-2.4", 137, fin="1988-12"), v("208 2.3 85", "M115-2.3", 165, fin="1988-12"), v("210 2.3 102", "M102-2.3", 182, "1988-01"),
    v("212 D 2.9 TD 122", "OM602-2.9T", 280, "1993-01")], portes=4, places=3, reservoir=70,
   remarques="« Bremer Transporter » (207 D à 410 D) ; " + UT)
mg(L, "MB 100", "MB 100", "1", "1988-01", "1996-12", [v("D 2.4 D 72", "OM616-2.4", 137)], portes=4, places=3, reservoir=70,
   remarques="Fourgon à traction avant (ex-DB L 206 / MB 180 de Vitoria), devancier du Vito ; " + UT)

for _d in L:  # boîtes réelles là où la règle générale se trompe
    if _d["variante"].startswith("212 D"):
        _d["boites"] = [("Mercedes-Benz", "BVM 5 rapports"), ("Mercedes-Benz", "BVA 4 rapports")]
    elif _d["modele"] == "MB 100":
        _d["boites"] = [("Mercedes-Benz", "BVM 4 rapports")]

MOT = Motorisations("Mercedes-Benz", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)
DETAIL = {"Mercedes-Benz": L}
MOTEURS = MOT.moteurs()
