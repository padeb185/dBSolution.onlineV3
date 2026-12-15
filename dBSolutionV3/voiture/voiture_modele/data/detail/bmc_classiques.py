"""Austin, Morris et Austin-Healey d'après-guerre (1947-1994), absents de austin.py et morris.py.
Austin : A40 Devon / Somerset / Cambridge, A30 / A35, A50 / A55 Cambridge, A55 Mk II / A60, A40 Farina, A90 Atlantic,
A90 / A95 / A105 Westminster, A99 / A110, 1100 / 1300 (ADO16), 1800 / 2200 (ADO17), Maxi, Allegro, Princess, Ambassador,
Metro, Maestro, Montego, taxi FX4. Morris : Minor (MM, Series II, 1000), Oxford (MO, Series II à VI), Isis, 1100 / 1300,
1800 / 2200, Marina, Ital. Austin-Healey : 100, 100-6, 3000, Sprite.
Moteurs BMC A / B / C / E repris de innocenti.py, mg.py et vanden_plas.py, O et S de rover.py ; autres moteurs ajoutés.
Puissances en ch (bhp × 1,014). Couples, réservoirs et freins indicatifs, à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from . import innocenti as inn
from . import mg as mgm
from . import vanden_plas as vp
from . import rover as ro
from . import morris as mo

E_, D = "ESS", "DSL"
C, B = "CHAINE", "COURROIE"


def v(nom, fam, nm, debut=None, fin=None):
    sp = {k: x for k, x in (("debut", debut), ("fin", fin)) if x}
    return (nom, fam, nm, sp) if sp else (nom, fam, nm)


FAMILLES = {
    "AUSTIN-OHV-1.2": f("ATM", E_, 1.2, C, 4, 4300, 2200, "SAE30", 4.0, 3000),
    "AUSTIN-L4-2.7": f("ATM", E_, 2.7, C, 4, 4000, 2000, "SAE30", 6.0, 3000),
    "MORRIS-L4-0.9": mo.FAMILLES["MORRIS-L4-0.9"],
    "MORRIS-SV-1.5": f("ATM", E_, 1.5, "NC", 4, 4200, 2200, "SAE30", 4.0, 3000),
    "BMC-A-0.8": f("ATM", E_, 0.8, C, 4, 4800, 2200, "20W50", 3.4, 5000),
    **{k: inn.FAMILLES[k] for k in ("BMC-A-0.95", "BMC-A-1.0", "BMC-A-1.1", "BMC-A-1.3", "BMC-E-1.5")},
    "BMC-B-1.2": f("ATM", E_, 1.2, C, 4, 4500, 2400, "20W50", 4.5, 5000),
    **{k: mgm.FAMILLES[k] for k in ("BMC-B-1.5", "BMC-B-1.6", "BMC-B-1.8")},
    "BMC-B-1.5D": f("ATM", D, 1.5, C, 4, 4000, 2000, "20W50", 5.0, 5000),
    "BMC-B-2.2D": f("ATM", D, 2.2, C, 4, 3500, 2000, "20W50", 5.5, 5000),
    "BMC-C-2.6": f("ATM", E_, 2.6, C, 6, 4500, 2500, "20W50", 6.5, 5000),
    "BMC-C-2.9": vp.FAMILLES["BMC-C-2.9"],
    "BMC-E-1.75": f("ATM", E_, 1.75, C, 4, 5500, 3000, "20W50", 5.0, 5000),
    "BMC-E6-2.2": f("ATM", E_, 2.2, C, 6, 5250, 3500, "20W50", 6.0, 5000),
    "BL-O-1.7": f("ATM", E_, 1.7, B, 4, 5200, 3500, "20W50", 4.5, 10000),
    "BL-O-2.0": ro.FAMILLES["BL-O-2.0"], "BL-S-1.6": ro.FAMILLES["BL-S-1.6"],
    "PERKINS-PRIMA-2.0D": f("ATM", D, 2.0, B, 4, 4500, 2500, "15W40", 5.0, 10000),
    "PERKINS-PRIMA-2.0TD": f("TURBO", D, 2.0, B, 4, 4500, 2500, "15W40", 5.0, 10000),
}


def motoriste(fam):
    if fam.startswith("BMC"):
        return "BMC"
    if fam.startswith("BL-"):
        return ro.motoriste(fam)
    if fam.startswith("PERKINS"):
        return "Perkins"
    return "Morris" if fam.startswith("MORRIS") else "Austin"


IND = "couple, réservoir et freins indicatifs, à vérifier"
ADO16 = [v("1100 1.1 48", "BMC-A-1.1", 81), v("1300 1.3 58", "BMC-A-1.3", 94, "1967-10"), v("1300 GT 1.3 70", "BMC-A-1.3", 99, "1969-10")]
ADO17 = [v("1800 1.8 80", "BMC-B-1.8", 136, fin="1968-12"), v("1800 Mk II 1.8 86", "BMC-B-1.8", 137, "1968-05"),
         v("2200 2.2 L6 110", "BMC-E6-2.2", 168, "1972-03")]

# ================================================================ Austin
ma = SaisieMoteurs(FAMILLES, "Austin", motoriste)
LA = []
ma(LA, "A40 Devon / Dorset", "A40", "1", "1947-10", "1952-12", [v("1.2 40", "AUSTIN-OHV-1.2", 79)], portes=4, places=4, reservoir=36,
   remarques="Première Austin d'après-guerre, moteur culbuté 1 200 cm³ ; " + IND)
ma(LA, "A40 Somerset", "A40 Somerset", "1", "1952-02", "1954-10", [v("1.2 42", "AUSTIN-OHV-1.2", 79)], portes=4, places=4, reservoir=36, remarques=IND)
ma(LA, "A90 Atlantic", "A90", "1", "1948-09", "1952-12", [v("2.7 89", "AUSTIN-L4-2.7", 190)], portes=2, places=4, reservoir=55,
   remarques="Cabriolet et coupé destinés au marché américain ; " + IND)
ma(LA, "A30 / A35", "AS3", "1", "1951-10", "1968-12", [v("A30 0.8 28", "BMC-A-0.8", 54, fin="1956-09"), v("A35 0.95 35", "BMC-A-0.95", 68, "1956-10")],
   portes=4, places=4, reservoir=29, remarques="Première application du moteur série A ; A35 Van jusqu'en 1968 ; " + IND)
ma(LA, "Cambridge", "A40 / A50 / A55", "1", "1954-09", "1959-01",
   [v("A40 1.2 43", "BMC-B-1.2", 80, fin="1957-12"), v("A50 1.5 51", "BMC-B-1.5", 106, fin="1957-12"), v("A55 1.5 52", "BMC-B-1.5", 110, "1957-01")],
   portes=4, places=5, reservoir=45, remarques="Monocoque, moteurs série B ; " + IND)
ma(LA, "Cambridge", "A55 Mk II / A60", "1", "1959-01", "1969-12",
   [v("A55 Mk II 1.5 53", "BMC-B-1.5", 112, fin="1961-09"), v("A60 1.6 62", "BMC-B-1.6", 122, "1961-10"), v("A60 1.5 D 40", "BMC-B-1.5D", 87, "1962-01")],
   portes=4, places=5, reservoir=45, remarques="Carrosserie Farina, jumelle des Morris Oxford V / VI ; " + IND)
ma(LA, "A40 Farina", "ADO8", "1", "1958-09", "1967-11", [v("0.95 35", "BMC-A-0.95", 68, fin="1962-09"), v("1.1 49", "BMC-A-1.1", 81, "1962-10")],
   portes=2, places=4, reservoir=29, remarques="Berline à hayon (Countryman) dessinée par Pininfarina ; " + IND)
ma(LA, "Westminster", "A90 / A95 / A105", "1", "1954-10", "1959-06",
   [v("A90 2.6 L6 86", "BMC-C-2.6", 176, fin="1956-09"), v("A95 2.6 L6 93", "BMC-C-2.6", 183, "1956-10"), v("A105 2.6 L6 103", "BMC-C-2.6", 190, "1956-10")],
   portes=4, places=5, reservoir=55, remarques=IND)
ma(LA, "Westminster", "A99 / A110", "1", "1959-07", "1968-12", [v("A99 2.9 L6 104", "BMC-C-2.9", 216, fin="1961-09"), v("A110 2.9 L6 122", "BMC-C-2.9", 221, "1961-10")],
   portes=4, places=5, reservoir=73, remarques="Carrosserie Farina ; " + IND)
ma(LA, "FX4", "FX4", "1", "1958-11", "1982-12", [v("2.2 D 56", "BMC-B-2.2D", 120)], portes=4, places=6, reservoir=45,
   remarques="Taxi londonien (Carbodies) ; moteurs Land Rover puis Nissan après 1982 non saisis ; " + IND)
ma(LA, "1100 / 1300", "ADO16", "1", "1963-09", "1974-06", ADO16, portes=4, places=5, reservoir=36,
   remarques="Suspension Hydrolastic ; voiture la plus vendue au Royaume-Uni de 1963 à 1971 ; " + IND)
ma(LA, "1800 / 2200", "ADO17", "1", "1964-10", "1975-03", ADO17, portes=4, places=5, reservoir=48, remarques="« Landcrab », Hydrolastic ; " + IND)
ma(LA, "Maxi", "ADO14", "1", "1969-04", "1981-07", [v("1.5 75", "BMC-E-1.5", 113), v("1750 1.75 77", "BMC-E-1.75", 135, "1970-10"),
   v("1750 HL 1.75 92", "BMC-E-1.75", 142, "1972-06")], portes=5, places=5, reservoir=48, remarques="Première britannique à hayon, boîte 5 rapports ; " + IND)
ma(LA, "Allegro", "ADO67", "1", "1973-05", "1982-03",
   [v("1.0 45", "BMC-A-1.0", 70), v("1.3 60", "BMC-A-1.3", 94), v("1.5 70", "BMC-E-1.5", 105), v("1.75 76", "BMC-E-1.75", 130),
    v("HL 1.75 92", "BMC-E-1.75", 142)], portes=4, places=5, reservoir=48, remarques="Suspension Hydragas ; Vanden Plas 1500 en version luxe ; " + IND)
ma(LA, "Princess", "ADO71", "1", "1975-03", "1982-03",
   [v("1800 1.8 83", "BMC-B-1.8", 138, fin="1978-06"), v("2200 2.2 L6 111", "BMC-E6-2.2", 168), v("1700 1.7 88", "BL-O-1.7", 130, "1978-07"),
    v("2000 2.0 94", "BL-O-2.0", 159, "1978-07")], portes=4, places=5, reservoir=73,
   remarques="Vendue sous les noms Austin, Morris, Wolseley (18-22) puis marque Princess ; " + IND)
ma(LA, "Ambassador", "ADO71 A", "1", "1982-03", "1984-03", [v("1.7 84", "BL-O-1.7", 128), v("2.0 93", "BL-O-2.0", 154), v("HL 2.0 101", "BL-O-2.0", 161)],
   portes=5, places=5, reservoir=73, remarques="Princess à hayon ; " + IND)
ma(LA, "Metro", "ADO88", "1", "1980-10", "1990-12", [v("1.0 45", "BMC-A-1.0", 72), v("1.3 64", "BMC-A-1.3", 98)], portes=3, places=4, reservoir=30,
   remarques="Moteurs série A-Plus, Hydragas ; MG Metro dans la marque MG ; " + IND)
ma(LA, "Maestro", "LM10", "1", "1983-03", "1994-12",
   [v("1.3 65", "BMC-A-1.3", 100), v("1.6 82", "BL-S-1.6", 125), v("2.0 D 60", "PERKINS-PRIMA-2.0D", 120, "1986-01")], portes=5, places=5, reservoir=50,
   remarques="Versions MG dans la marque MG ; " + IND)
ma(LA, "Montego", "LM11", "1", "1984-04", "1994-12",
   [v("1.3 69", "BMC-A-1.3", 100), v("1.6 87", "BL-S-1.6", 130), v("2.0 103", "BL-O-2.0", 165), v("2.0 TD 82", "PERKINS-PRIMA-2.0TD", 157, "1988-01")],
   portes=4, places=5, reservoir=50, remarques="Berline et break (Estate 7 places) ; " + IND)

for _d in LA:  # boîtes réelles là où la règle générale se trompe
    if _d["modele"] == "Maxi":
        _d["boites"] = [("Austin", "BVM 5 rapports")]
    elif _d["modele"] == "Metro":
        _d["boites"] = [("Austin", "BVM 4 rapports"), ("Austin", "BVA 4 rapports")]
    elif _d["modele"] == "Ambassador":
        _d["boites"] = [("Austin", "BVM 4 rapports"), ("Austin", "BVA 3 rapports")]

# ================================================================ Morris
mm = SaisieMoteurs(FAMILLES, "Morris", motoriste)
LM = []
mm(LM, "Minor", "MM", "1", "1948-10", "1953-02", [v("0.9 28", "MORRIS-L4-0.9", 53)], portes=2, places=4, reservoir=23,
   remarques="Dessinée par Alec Issigonis, moteur à soupapes latérales de la Morris Eight ; " + IND)
mm(LM, "Minor", "Series II", "1", "1952-07", "1956-09", [v("0.8 30", "BMC-A-0.8", 54)], portes=2, places=4, reservoir=23, remarques="Moteur Austin série A ; " + IND)
mm(LM, "Minor", "1000", "1", "1956-10", "1971-11", [v("0.95 37", "BMC-A-0.95", 68, fin="1962-09"), v("1.1 49", "BMC-A-1.1", 81, "1962-10")],
   portes=2, places=4, reservoir=29, remarques="Pare-brise d'une pièce ; Traveller (break bois) et fourgonnette ; " + IND)
mm(LM, "Oxford", "MO", "1", "1948-10", "1954-12", [v("1.5 41", "MORRIS-SV-1.5", 95)], portes=4, places=5, reservoir=41, remarques=IND)
mm(LM, "Oxford", "Series II-IV", "1", "1954-05", "1960-04", [v("1.5 51", "BMC-B-1.5", 106, fin="1957-12"), v("Series IV 1.5 56", "BMC-B-1.5", 110, "1957-10")],
   portes=4, places=5, reservoir=45, remarques="Base de la Hindustan Ambassador ; " + IND)
mm(LM, "Oxford", "Series V-VI", "1", "1959-03", "1971-04",
   [v("1.5 53", "BMC-B-1.5", 112, fin="1961-09"), v("1.6 62", "BMC-B-1.6", 122, "1961-10"), v("1.5 D 40", "BMC-B-1.5D", 87, "1962-01")],
   portes=4, places=5, reservoir=45, remarques="Carrosserie Farina, jumelle de l'Austin A60 ; " + IND)
mm(LM, "Isis", "Isis", "1", "1955-07", "1958-12", [v("2.6 L6 87", "BMC-C-2.6", 176, fin="1956-12"), v("Series II 2.6 L6 92", "BMC-C-2.6", 183, "1956-10")],
   portes=4, places=6, reservoir=45, remarques=IND)
mm(LM, "1100 / 1300", "ADO16", "1", "1962-08", "1974-06", ADO16, portes=4, places=5, reservoir=36, remarques="Première ADO16, Hydrolastic ; " + IND)
mm(LM, "1800 / 2200", "ADO17", "1", "1966-03", "1975-03", ADO17, portes=4, places=5, reservoir=48, remarques=IND)
mm(LM, "Marina", "ADO28", "1", "1971-04", "1980-08",
   [v("1.3 61", "BMC-A-1.3", 94), v("1.8 83", "BMC-B-1.8", 135, fin="1978-08"), v("TC 1.8 96", "BMC-B-1.8", 143, fin="1978-08"), v("1.7 79", "BL-O-1.7", 128, "1978-09")],
   portes=4, places=5, reservoir=52, remarques="Berline, coupé et break ; " + IND)
mm(LM, "Ital", "ADO28 I", "1", "1980-07", "1984-12", [v("1.3 62", "BMC-A-1.3", 94), v("1.7 78", "BL-O-1.7", 128), v("2.0 91", "BL-O-2.0", 154, "1981-01")],
   portes=4, places=5, reservoir=52, remarques="Marina retouchée par Italdesign ; 2.0 à boîte automatique ; " + IND)
for _d in LM:
    if _d["modele"] == "Ital" and _d["variante"].startswith("2.0"):
        _d["boites"] = [("Morris", "BVA 3 rapports")]

# ================================================================ Austin-Healey
mh = SaisieMoteurs(FAMILLES, "Austin-Healey", motoriste)
LH = []
mh(LH, "100", "BN1 / BN2", "1", "1953-05", "1956-07", [v("2.7 91", "AUSTIN-L4-2.7", 195), v("100M 2.7 112", "AUSTIN-L4-2.7", 195, "1955-01")],
   portes=2, places=2, reservoir=55, remarques="Moteur de l'Austin A90, surmultipliée ; " + IND)
mh(LH, "100-6", "BN4 / BN6", "1", "1956-09", "1959-03", [v("2.6 L6 103", "BMC-C-2.6", 193, fin="1957-09"), v("2.6 L6 119", "BMC-C-2.6", 203, "1957-10")],
   portes=2, places=4, reservoir=55, remarques=IND)
mh(LH, "3000", "BN7 / BT7 / BJ7 / BJ8", "1", "1959-03", "1968-03",
   [v("Mk I 2.9 L6 126", "BMC-C-2.9", 226, fin="1961-04"), v("Mk II 2.9 L6 134", "BMC-C-2.9", 227, "1961-05", "1963-12"),
    v("Mk III 2.9 L6 152", "BMC-C-2.9", 235, "1964-02")], portes=2, places=4, reservoir=55, remarques="« Big Healey » ; " + IND)
mh(LH, "Sprite", "AN5", "1", "1958-05", "1961-05", [v("0.95 43", "BMC-A-0.95", 71)], portes=2, places=2, reservoir=27, remarques="« Frogeye » ; " + IND)
mh(LH, "Sprite", "Mk II-IV", "1", "1961-05", "1971-07",
   [v("0.95 47", "BMC-A-0.95", 72, fin="1962-10"), v("1.1 57", "BMC-A-1.1", 84, "1962-10", "1964-03"), v("Mk III 1.1 60", "BMC-A-1.1", 88, "1964-03", "1966-10"),
    v("Mk IV 1.3 66", "BMC-A-1.3", 98, "1966-10")], portes=2, places=2, reservoir=27, remarques="Jumelle de la MG Midget ; Austin Sprite en 1971 ; " + IND)

for _d in LH:
    if _d["modele"] == "3000":
        _d["boites"] = [("Austin-Healey", "BVM 4 rapports")]  # avec surmultipliée Laycock en option

DETAIL = {"Austin": LA, "Morris": LM, "Austin-Healey": LH}
MOTEURS = {}
for _m, _l, _n in ((ma, LA, "Austin"), (mm, LM, "Morris"), (mh, LH, "Austin-Healey")):
    _M = Motorisations(_n, FAMILLES, _m.table, _m.eres, prefixes=())
    _M.lier(_l)
    for _k, _x in _M.moteurs().items():
        _deja = {m["code_moteur"] for m in MOTEURS.get(_k, [])}
        MOTEURS.setdefault(_k, []).extend(m for m in _x if m["code_moteur"] not in _deja)
