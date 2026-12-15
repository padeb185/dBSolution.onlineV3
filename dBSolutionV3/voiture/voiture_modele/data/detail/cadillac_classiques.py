"""Cadillac (modèles de 1903 à 1991) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Runabout monocylindre, Model 30, premiers V8 (Type 51 à V-63, Series 314 à 355), V12 (Series 370), V16 (Series 452 et 90),
Series 60, 62 et 75, Sixty Special, DeVille, Calais, Eldorado, Eldorado Brougham, Seville, Cimarron, Fleetwood et Brougham.
Complète cadillac.py (modèles à partir de 1987 / 1992). Puissances brutes (SAE gross) jusqu'en 1971, nettes ensuite,
converties des hp en ch (× 1,014). V8 Oldsmobile (Seville 1976-1979, diesel, Brougham) et moteurs Chevrolet (Cimarron,
Brougham 1990) repris des fichiers de ces marques. Données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .cadillac import FAMILLES as FAMILLES_CAD
from .oldsmobile import FAMILLES as FAMILLES_OLDS
from .chevrolet import FAMILLES as FAMILLES_CHEV
from .chevrolet_complement import FAMILLES as FAMILLES_CHEV2
from .jeep import FAMILLES as FAMILLES_JEEP

E_, NC, C = "ESS", "NC", "CHAINE"


def ancien(l, n, rpm, nmrpm, q, a="V"):
    return f("ATM", E_, l, NC, n, rpm, nmrpm, "SAE30", q, 3000, a=a)


def ohv(l, rpm, nmrpm, q=4.7, h="10W30", km=5000):
    return f("ATM", E_, l, C, 8, rpm, nmrpm, h, q, km, a="V")


CADILLAC = {
    "CAD-1CYL-1.6": ancien(1.6, 1, 900, 600, 2.0, a="EN_LIGNE"),
    "CAD-L4-3.7": ancien(3.7, 4, 1600, 900, 4.5, a="EN_LIGNE"),
    "CAD-L4-4.7": ancien(4.7, 4, 1800, 1000, 5.0, a="EN_LIGNE"),
    "CAD-V8-5.1": ancien(5.1, 8, 2600, 1200, 7.0),
    "CAD-V8-5.6": ancien(5.6, 8, 3000, 1400, 7.0),
    "CAD-V8-5.8": ancien(5.8, 8, 3400, 1400, 7.0),
    "CAD-V12-6.0": ancien(6.0, 12, 3400, 1200, 8.0),
    "CAD-V16-7.4": ancien(7.4, 16, 3400, 1200, 9.5),
    "CAD-V16-7.1": ancien(7.1, 16, 3600, 1700, 9.5),
    "CAD-V8-5.3": ancien(5.3, 8, 3400, 1700, 6.5),
    "CAD-V8-5.7": ancien(5.7, 8, 3400, 1700, 7.0),
    "CAD-V8-5.4": ohv(5.4, 4400, 2400),
    "CAD-V8-6.0": ohv(6.0, 4800, 3100),
    "CAD-V8-6.4": ohv(6.4, 4800, 3100),
    "CAD-V8-7.0": ohv(7.0, 4600, 3000),
    "CAD-V8-7.7": ohv(7.7, 4400, 3000),
    "CAD-V8-8.2": ohv(8.2, 4400, 2400),
    "CAD-V8-7.0-425": ohv(7.0, 4000, 2000, h="10W40"),
    "CAD-V8-6.0-368": ohv(6.0, 3800, 1600, h="10W40"),
    **{k: FAMILLES_CAD[k] for k in ("CAD-HT-4.1", "CAD-HT-4.5", "CAD-HT-4.9")},
}
OLDS = {k: FAMILLES_OLDS[k] for k in ("OLDS-350-5.7", "OLDS-350D-5.7", "OLDS-307-5.0")}
CHEVROLET = {
    "SBC-5.7": FAMILLES_CHEV["SBC-5.7"], "CHV-I4-2.0": FAMILLES_CHEV2["CHV-I4-2.0"], "GM-2.8V6": FAMILLES_JEEP["GM-2.8V6"],
    "GM-I4-1.8": f("ATM", E_, 1.8, C, 4, 5100, 2800, "10W30", 3.8, 5000),
}
FAMILLES = {**CADILLAC, **OLDS, **CHEVROLET}


def motoriste(fam):
    return "Oldsmobile" if fam in OLDS else "Chevrolet" if fam in CHEVROLET else "Cadillac"


mg = SaisieMoteurs(FAMILLES, "Cadillac", motoriste)
L = []
IND = "marché nord-américain ; données indicatives"


def v(nom, fam, nm, debut=None, fin=None):
    sp = {k: x for k, x in (("debut", debut), ("fin", fin)) if x}
    return (nom, fam, nm, sp) if sp else (nom, fam, nm)


# ---------------------------------------------------------------- variantes réutilisées (mêmes noms = mêmes moteurs)
V331 = [v("5.4 V8 162", "CAD-V8-5.4", 422, fin="1951-12"), v("5.4 V8 193", "CAD-V8-5.4", 437, "1952-01", "1952-12"),
        v("5.4 V8 213", "CAD-V8-5.4", 447, "1953-01")]
V1954 = [v("5.4 V8 233", "CAD-V8-5.4", 454, fin="1954-12"), v("5.4 V8 254", "CAD-V8-5.4", 461, "1955-01", "1955-12"),
         v("6.0 V8 289", "CAD-V8-6.0", 542, "1956-01")]
V1957 = [v("6.0 V8 304", "CAD-V8-6.0", 542, fin="1957-12"), v("6.0 V8 314", "CAD-V8-6.0", 549, "1958-01")]
V1959 = [v("6.4 V8 330", "CAD-V8-6.4", 583, fin="1963-12"), v("7.0 V8 345", "CAD-V8-7.0", 651, "1964-01")]
V1965 = [v("7.0 V8 345", "CAD-V8-7.0", 651, fin="1967-12"), v("7.7 V8 380", "CAD-V8-7.7", 712, "1968-01")]
V1971 = [v("7.7 V8 350", "CAD-V8-7.7", 678, fin="1971-12"), v("7.7 V8 223", "CAD-V8-7.7", 495, "1972-01", "1974-12"),
         v("8.2 V8 193", "CAD-V8-8.2", 488, "1975-01")]
V1977 = [v("7.0 V8 183", "CAD-V8-7.0-425", 434, fin="1979-12"), v("6.0 V8 152", "CAD-V8-6.0-368", 359, "1980-01", "1980-12"),
         v("6.0 V8-6-4 142", "CAD-V8-6.0-368", 359, "1981-01", "1981-12"), v("4.1 V8 127", "CAD-HT-4.1", 258, "1982-01"),
         v("5.7 V8 Diesel 106", "OLDS-350D-5.7", 278, "1979-01", "1985-12")]
V_CBODY = [v("4.1 V8 127", "CAD-HT-4.1", 258, fin="1987-12"), v("4.5 V8 157", "CAD-HT-4.5", 325, "1988-01", "1990-12"),
           v("4.9 V8 203", "CAD-HT-4.9", 373, "1991-01")]
V_EK1986 = [v("4.1 V8 132", "CAD-HT-4.1", 271, fin="1987-12"), v("4.5 V8 157", "CAD-HT-4.5", 325, "1988-01", "1990-12"),
            v("4.9 V8 203", "CAD-HT-4.9", 373, "1991-01")]
B = dict(portes=4, places=6)

# ---------------------------------------------------------------- pionnières et avant-guerre
mg(L, "Runabout", "Single", "1", "1903-01", "1908-12", [v("1.6 Monocylindre 10", "CAD-1CYL-1.6", 75)], portes=0, places=2, reservoir=23,
   remarques="Models A, B, E, F, K, M (« Little Ninety-Eight ») ; transmission planétaire et chaîne ; " + IND)
mg(L, "Model 30", "Model 30", "1", "1909-01", "1914-12", [v("3.7 L4 30", "CAD-L4-3.7", 190, fin="1911-12"), v("4.7 L4 41", "CAD-L4-4.7", 250, "1912-01")],
   portes=4, places=5, reservoir=60, remarques="Démarreur et éclairage électriques Delco de série dès 1912 ; " + IND)
mg(L, "Type 51", "Type 51", "1", "1914-09", "1919-12", [v("5.1 V8 71", "CAD-V8-5.1", 244)], portes=4, places=5, reservoir=75,
   remarques="Types 51 à 57, premier V8 de grande série ; " + IND)
mg(L, "Type 59", "Type 59", "1", "1920-01", "1923-08", [v("5.1 V8 80", "CAD-V8-5.1", 260)], portes=4, places=5, reservoir=75, remarques="Types 59 et 61 ; " + IND)
mg(L, "V-63", "V-63", "1", "1923-09", "1925-12", [v("5.1 V8 84", "CAD-V8-5.1", 270)], portes=4, places=5, reservoir=75,
   remarques="V8 à vilebrequin à 90° équilibré, freins sur les quatre roues ; " + IND)
mg(L, "Series 314", "314", "1", "1926-01", "1927-12", [v("5.1 V8 88", "CAD-V8-5.1", 275)], portes=4, places=5, reservoir=75, remarques=IND)
mg(L, "Series 341", "341", "1", "1928-01", "1929-12", [v("5.6 V8 91", "CAD-V8-5.6", 290)], portes=4, places=5, reservoir=80,
   remarques="Boîte synchronisée Synchro-Mesh en 1929 ; " + IND)
mg(L, "Series 353", "353", "1", "1930-01", "1930-12", [v("5.8 V8 96", "CAD-V8-5.8", 300)], portes=4, places=5, reservoir=80, remarques=IND)
mg(L, "Series 355", "355", "1", "1931-01", "1935-12",
   [v("5.8 V8 96", "CAD-V8-5.8", 300, fin="1931-12"), v("5.8 V8 117", "CAD-V8-5.8", 330, "1932-01", "1933-12"), v("5.8 V8 132", "CAD-V8-5.8", 366, "1934-01")],
   portes=4, places=5, reservoir=100, remarques="Series 355-A à 355-D, dont Fleetwood ; " + IND)
mg(L, "Series 370", "370", "1", "1931-01", "1937-12",
   [v("6.0 V12 137", "CAD-V12-6.0", 386, fin="1932-12"), v("6.0 V12 152", "CAD-V12-6.0", 386, "1933-01")], portes=4, places=5, reservoir=110,
   remarques="V12 à soupapes en tête, Series 370-A à 370-D puis 80 / 85 (1936-1937) ; " + IND)
mg(L, "Series 452", "452", "1", "1930-01", "1937-12",
   [v("7.4 V16 167", "CAD-V16-7.4", 434, fin="1933-12"), v("7.4 V16 188", "CAD-V16-7.4", 450, "1934-01")], portes=4, places=5, reservoir=115,
   remarques="Premier V16 de série, Series 452-A à 452-D puis 60 / 90 ; carrosseries Fleetwood ; " + IND)
mg(L, "Series 90", "90", "1", "1938-01", "1940-12", [v("7.1 V16 188", "CAD-V16-7.1", 441)], portes=4, places=5, reservoir=100,
   remarques="V16 à 135° à soupapes latérales ; " + IND)
mg(L, "Series 60", "60", "1", "1936-01", "1938-12", [v("5.3 V8 127", "CAD-V8-5.3", 339)], portes=4, places=5, reservoir=80,
   remarques="Cadillac « abordable », dont Series 61 (1939) ; " + IND)
mg(L, "Series 62", "1940", "1", "1940-01", "1948-12",
   [v("5.7 V8 137", "CAD-V8-5.7", 366, fin="1940-12"), v("5.7 V8 152", "CAD-V8-5.7", 380, "1941-01")], **B, reservoir=76,
   remarques="Series 61, 62, 63 et 67 ; Hydra-Matic proposée dès 1941 ; ailerons arrière dès 1948 ; " + IND)
mg(L, "Sixty Special", "1938", "1", "1938-01", "1948-12",
   [v("5.7 V8 137", "CAD-V8-5.7", 366, fin="1940-12"), v("5.7 V8 152", "CAD-V8-5.7", 380, "1941-01")], **B, reservoir=76,
   remarques="Dessinée par Bill Mitchell ; " + IND)
mg(L, "Series 75", "1936", "1", "1936-01", "1949-12",
   [v("5.7 V8 137", "CAD-V8-5.7", 366, fin="1940-12"), v("5.7 V8 152", "CAD-V8-5.7", 380, "1941-01")], portes=4, places=8, reservoir=80,
   remarques="Series 70 / 75 Fleetwood, limousine ; V8 à soupapes latérales jusqu'en 1949 ; " + IND)

# ---------------------------------------------------------------- V8 à soupapes en tête (1949-1976)
mg(L, "Series 62", "1949", "1", "1949-01", "1953-12", V331, **B, reservoir=76, remarques="Nouveau V8 331 à soupapes en tête, dont Coupe de Ville (1949) ; " + IND)
mg(L, "Series 62", "1954", "1", "1954-01", "1956-12", V1954, **B, reservoir=76, remarques=IND)
mg(L, "Series 62", "1957", "1", "1957-01", "1958-12", V1957, **B, reservoir=79, remarques=IND)
mg(L, "Series 62", "1959", "1", "1959-01", "1960-12", V1959[:1], **B, reservoir=79, remarques="Ailerons de 1959 ; " + IND)
mg(L, "Series 62", "1961", "1", "1961-01", "1964-12", V1959, **B, reservoir=79, remarques="Remplacée par la Calais en 1965 ; " + IND)
mg(L, "Sixty Special", "1949", "1", "1949-01", "1953-12", V331, **B, reservoir=76, remarques=IND)
mg(L, "Sixty Special", "1954", "1", "1954-01", "1956-12", V1954, **B, reservoir=76, remarques=IND)
mg(L, "Sixty Special", "1957", "1", "1957-01", "1958-12", V1957, **B, reservoir=79, remarques=IND)
mg(L, "Sixty Special", "1959", "1", "1959-01", "1964-12", V1959, **B, reservoir=79, remarques=IND)
mg(L, "Sixty Special", "1965", "1", "1965-01", "1970-12", V1965, **B, reservoir=98, remarques="Fleetwood Sixty Special Brougham ; " + IND)
mg(L, "Sixty Special", "1971", "1", "1971-01", "1976-12", V1971, **B, reservoir=102, remarques="Fleetwood Sixty Special Brougham ; " + IND)
mg(L, "Series 75", "1950", "1", "1950-01", "1958-12", V331[:3] + V1954 + V1957, portes=4, places=8, reservoir=80, remarques="Fleetwood Series 75, limousine ; " + IND)
mg(L, "Series 75", "1959", "1", "1959-01", "1970-12", V1959[:1] + V1965, portes=4, places=8, reservoir=98, remarques="Fleetwood Series 75, limousine ; " + IND)
mg(L, "Series 75", "1971", "1", "1971-01", "1976-12", V1971, portes=4, places=8, reservoir=102, remarques="Fleetwood Seventy-Five, limousine ; " + IND)
mg(L, "Series 75", "1977", "1", "1977-01", "1984-12", V1977, portes=4, places=8, reservoir=93, remarques="Fleetwood Limousine ; " + IND)
mg(L, "DeVille", "1959", "1", "1959-01", "1964-12", V1959, **B, reservoir=79, remarques="Series 6300 (Coupe et Sedan de Ville) ; " + IND)
mg(L, "DeVille", "1965", "1", "1965-01", "1970-12", V1965, **B, reservoir=98, remarques="Coupe, Sedan et cabriolet de Ville ; " + IND)
mg(L, "DeVille", "1971", "1", "1971-01", "1976-12", V1971, **B, reservoir=102, remarques="Coupe et Sedan de Ville ; " + IND)
mg(L, "DeVille", "1977", "1", "1977-01", "1984-12", V1977, **B, reservoir=93,
   remarques="Propulsion réduite (B/C-body), dont Fleetwood Brougham ; V8-6-4 à désactivation de cylindres en 1981 ; " + IND)
mg(L, "DeVille", "C-body", "1", "1985-01", "1993-12", V_CBODY, **B, reservoir=68, remarques="Traction avant, V8 transversal ; " + IND)
mg(L, "Calais", "1965", "1", "1965-01", "1970-12", V1965, **B, reservoir=98, remarques="Remplace la Series 62 ; " + IND)
mg(L, "Calais", "1971", "1", "1971-01", "1976-12", V1971, **B, reservoir=102, remarques=IND)
mg(L, "Fleetwood", "C-body", "1", "1985-01", "1992-12", V_CBODY, **B, reservoir=68, remarques="Fleetwood et Sixty Special à traction avant ; " + IND)
mg(L, "Brougham", "D-body 1987", "1", "1987-01", "1992-12",
   [v("5.0 V8 142", "OLDS-307-5.0", 346, fin="1990-12"), v("5.7 V8 177", "SBC-5.7", 393, "1990-01")], **B, reservoir=94,
   remarques="Dernière grande propulsion, ex-Fleetwood Brougham ; " + IND)

# ---------------------------------------------------------------- Eldorado et Seville
mg(L, "Eldorado", "1953", "1", "1953-01", "1958-12",
   [v("5.4 V8 213", "CAD-V8-5.4", 447, fin="1953-12"), v("5.4 V8 233", "CAD-V8-5.4", 454, "1954-01", "1954-12"), v("5.4 V8 274", "CAD-V8-5.4", 468, "1955-01", "1955-12"),
    v("6.0 V8 309", "CAD-V8-6.0", 542, "1956-01", "1956-12"), v("6.0 V8 330", "CAD-V8-6.0", 542, "1957-01", "1957-12"), v("6.0 V8 340", "CAD-V8-6.0", 549, "1958-01")],
   portes=2, places=5, reservoir=76, remarques="Cabriolet, puis Biarritz (cabriolet) et Seville (coupé) dès 1956 ; " + IND)
mg(L, "Eldorado Brougham", "1957", "1", "1957-01", "1960-12",
   [v("6.0 V8 330", "CAD-V8-6.0", 542, fin="1957-12"), v("6.0 V8 340", "CAD-V8-6.0", 549, "1958-01", "1958-12"), v("6.4 V8 350", "CAD-V8-6.4", 590, "1959-01")],
   portes=4, places=6, reservoir=79, remarques="Berline sans montant central, suspension pneumatique ; carrossée par Pininfarina en 1959-1960 ; " + IND)
mg(L, "Eldorado", "1959", "1", "1959-01", "1966-12",
   [v("6.4 V8 350", "CAD-V8-6.4", 590, fin="1960-12"), v("6.4 V8 330", "CAD-V8-6.4", 583, "1961-01", "1963-12"), v("7.0 V8 345", "CAD-V8-7.0", 651, "1964-01")],
   portes=2, places=5, reservoir=79, remarques="Biarritz et Seville, puis cabriolet Fleetwood Eldorado ; " + IND)
mg(L, "Eldorado", "E-body 1967", "1", "1967-01", "1970-12",
   [v("7.0 V8 345", "CAD-V8-7.0", 651, fin="1967-12"), v("7.7 V8 380", "CAD-V8-7.7", 712, "1968-01", "1969-12"), v("8.2 V8 406", "CAD-V8-8.2", 746, "1970-01")],
   portes=2, places=5, reservoir=91, remarques="Coupé à traction avant ; " + IND)
mg(L, "Eldorado", "E-body 1971", "1", "1971-01", "1978-12",
   [v("8.2 V8 370", "CAD-V8-8.2", 678, fin="1971-12"), v("8.2 V8 238", "CAD-V8-8.2", 520, "1972-01", "1974-12"), v("8.2 V8 193", "CAD-V8-8.2", 488, "1975-01", "1976-12"),
    v("7.0 V8 183", "CAD-V8-7.0-425", 434, "1977-01")], portes=2, places=5, reservoir=102, remarques="Coupé et cabriolet (jusqu'en 1976) ; " + IND)
mg(L, "Eldorado", "E-body 1979", "1", "1979-01", "1985-12",
   [v("5.7 V8 172", "OLDS-350-5.7", 373, fin="1979-12"), v("6.0 V8 152", "CAD-V8-6.0-368", 359, "1980-01", "1980-12"),
    v("6.0 V8-6-4 142", "CAD-V8-6.0-368", 359, "1981-01", "1981-12"), v("4.1 V8 127", "CAD-HT-4.1", 258, "1982-01"),
    v("5.7 V8 Diesel 106", "OLDS-350D-5.7", 278, "1979-01")], portes=2, places=5, reservoir=72, remarques="Coupé et cabriolet Biarritz (1984-1985) ; " + IND)
mg(L, "Eldorado", "E-body 1986", "1", "1986-01", "1991-12", V_EK1986, portes=2, places=5, reservoir=70, remarques=IND)
mg(L, "Seville", "K-body 1975", "1", "1975-05", "1979-12",
   [v("5.7 V8 183", "OLDS-350-5.7", 373), v("5.7 V8 Diesel 122", "OLDS-350D-5.7", 298, "1978-01")], portes=4, places=5, reservoir=79,
   remarques="Propulsion, injection électronique ; " + IND)
mg(L, "Seville", "K-body 1980", "1", "1980-01", "1985-12",
   [v("6.0 V8 152", "CAD-V8-6.0-368", 359, fin="1980-12"), v("6.0 V8-6-4 142", "CAD-V8-6.0-368", 359, "1981-01", "1981-12"),
    v("4.1 V8 127", "CAD-HT-4.1", 258, "1982-01"), v("5.7 V8 Diesel 106", "OLDS-350D-5.7", 278)], portes=4, places=5, reservoir=72,
   remarques="Traction avant, arrière « bustleback » ; " + IND)
mg(L, "Seville", "K-body 1986", "1", "1986-01", "1991-12", V_EK1986, portes=4, places=5, reservoir=70, remarques="Dont STS (1988) ; " + IND)
mg(L, "Cimarron", "J-body", "1", "1981-09", "1988-12",
   [v("1.8 I4 89", "GM-I4-1.8", 133, fin="1982-12"), v("2.0 I4 89", "CHV-I4-2.0", 149, "1983-01"), v("2.8 V6 127", "GM-2.8V6", 217, "1985-01")],
   portes=4, places=5, reservoir=51, remarques="Compacte dérivée de la Chevrolet Cavalier ; " + IND)

MOT = Motorisations("Cadillac", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Cadillac": L}
MOTEURS = MOT.moteurs()
