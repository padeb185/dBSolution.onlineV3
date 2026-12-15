"""Chevrolet (modèles anciens jusqu'en 1990, non repris dans chevrolet.py et chevrolet_complement.py) : générations, phases,
motorisations (marché nord-américain) et moteurs liés.
Classic Six, Royal Mail, 490, Series FB, Superior, Capitol / National, International, Confederate, Master, Master Deluxe,
Special Deluxe, Styleline, Impala, Bel Air (1958-1975), Biscayne, Chevy II / Nova, Camaro (1967-1992), Malibu (1978-1983),
pick-up 3100 et C/K, Blazer K5, Suburban, Sprint, Spectrum et Nova (NUMMI).
Puissances brutes (SAE gross) jusqu'en 1971, nettes ensuite, converties des hp en ch (× 1,014). Moteurs GM repris des fichiers
chevrolet.py, chevrolet_complement.py, oldsmobile.py, buick.py, jeep.py, avanti.py et geo.py (mêmes codes). Données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .chevrolet import FAMILLES as F_CHEV
from .chevrolet_complement import FAMILLES as F_CHEV2
from .oldsmobile import FAMILLES as F_OLDS
from .buick import FAMILLES as F_BUICK
from .jeep import FAMILLES as F_JEEP
from .avanti import FAMILLES as F_AVANTI
from .geo import FAMILLES as F_GEO, SUZUKI, TOYOTA, ISUZU

E_, D, NC, C = "ESS", "DSL", "NC", "CHAINE"


def ancien(l, n, rpm, nmrpm, q, a="EN_LIGNE"):
    return f("ATM", E_, l, NC, n, rpm, nmrpm, "SAE30", q, 3000, a=a)


def v8(l, rpm, nmrpm, q=4.7, h="10W30"):
    return f("ATM", E_, l, C, 8, rpm, nmrpm, h, q, 5000, a="V")


CHEVROLET = {
    "CHV-L6-4.9": ancien(4.9, 6, 1700, 900, 6.0),
    "CHV-L4-2.8": ancien(2.8, 4, 2000, 1000, 3.8),
    "CHV-L4-3.7": ancien(3.7, 4, 1900, 1000, 4.5),
    "CHV-I6-3.2": ancien(3.2, 6, 2600, 1000, 4.7),
    "CHV-I6-3.4": ancien(3.4, 6, 3300, 1200, 4.7),
    "CHV-I6-3.5": ancien(3.5, 6, 3400, 1200, 4.7),
    "CHV-I6-4.8": f("ATM", E_, 4.8, C, 6, 4000, 1600, "10W30", 4.7, 5000),
    "CHV-I4-2.5": f("ATM", E_, 2.5, C, 4, 4000, 2400, "10W30", 3.8, 5000),
    "CHV-I6-3.2-194": f("ATM", E_, 3.2, C, 6, 4400, 2400, "10W30", 3.8, 5000),
    "CHV-W-5.7": v8(5.7, 4800, 2800),
    "CHV-W-6.7": v8(6.7, 5800, 3600),
    "CHV-SBC-5.0-302": v8(5.0, 5800, 4200),
    "CHV-SBC-4.4": v8(4.4, 3800, 2400, h="10W40"),
    "CHV-V6-3.3": f("ATM", E_, 3.3, C, 6, 3800, 2000, "10W40", 3.8, 5000, a="V"),
    "CHV-V6-3.8": f("ATM", E_, 3.8, C, 6, 4000, 2000, "10W40", 3.8, 5000, a="V"),
    "CHV-DSL-6.2": f("ATM", D, 6.2, C, 8, 3600, 2000, "15W40", 6.6, 5000, a="V"),
    "CHV-DSL-6.5TD": f("TURBO", D, 6.5, C, 8, 3400, 1700, "15W40", 6.6, 5000, a="V"),
    **{k: F_CHEV[k] for k in ("STOVEBOLT-3.9", "CHEVY-I6-4.1", "SBC-4.3", "SBC-4.6", "SBC-5.4", "SBC-5.7", "BBC-7.0", "BBC-7.4")},
    **{k: F_CHEV2[k] for k in ("CHV-I6-3.8", "CHV-BBC-6.5", "SBC-5.0", "IRON-DUKE-2.5", "GM-2.8V6", "VORTEC-4.3")},
    "GM-3.1": F_BUICK["GM-3.1"], "SBC-6.6": F_AVANTI["SBC-6.6"],
}
OLDS = {"OLDS-350D-5.7": F_OLDS["OLDS-350D-5.7"]}
GEO = {k: F_GEO[k] for k in ("SUZUKI-G10-1.0", "ISUZU-4XC1-1.5", "TOYOTA-4A-1.6")}
FAMILLES = {**CHEVROLET, **OLDS, **GEO}


def motoriste(fam):
    if fam in OLDS:
        return "Oldsmobile"
    if fam in SUZUKI:
        return "Suzuki"
    if fam in TOYOTA:
        return "Toyota"
    if fam in ISUZU:
        return "Isuzu"
    return "Chevrolet"


mg = SaisieMoteurs(FAMILLES, "Chevrolet", motoriste)
L = []
IND = "marché nord-américain ; données indicatives"


def v(nom, fam, nm, debut=None, fin=None):
    sp = {k: x for k, x in (("debut", debut), ("fin", fin)) if x}
    return (nom, fam, nm, sp) if sp else (nom, fam, nm)


def a(debut=None, fin=None):
    """Bornes de dates pour une variante de la table ci-dessous."""
    return debut, fin


# ---------------------------------------------------------------- moteurs (nom de variante → famille, couple)
M = {
    "3.5 I6 86": ("CHV-I6-3.5", 230), "3.5 I6 91": ("CHV-I6-3.5", 237), "3.9 I6 Powerglide 106": ("STOVEBOLT-3.9", 264),
    "3.9 I6 114": ("STOVEBOLT-3.9", 271), "3.9 I6 125": ("STOVEBOLT-3.9", 285), "3.9 I6 137": ("STOVEBOLT-3.9", 293),
    "3.9 I6 147": ("STOVEBOLT-3.9", 290), "3.8 I6 142": ("CHV-I6-3.8", 298), "4.1 I6 157": ("CHEVY-I6-4.1", 319),
    "4.1 I6 147": ("CHEVY-I6-4.1", 312), "4.1 I6 106": ("CHEVY-I6-4.1", 251), "4.1 I6 112": ("CHEVY-I6-4.1", 264),
    "4.8 I6 172": ("CHV-I6-4.8", 373), "4.8 I6 117": ("CHV-I6-4.8", 292), "2.5 I4 91": ("CHV-I4-2.5", 207), "3.2 I6 122": ("CHV-I6-3.2-194", 240),
    "4.3 V8 147": ("SBC-4.3", 325), "4.6 V8 162": ("SBC-4.6", 366), "4.6 V8 172": ("SBC-4.6", 373), "4.6 V8 188": ("SBC-4.6", 373),
    "4.6 V8 198": ("SBC-4.6", 386), "4.6 V8 233": ("SBC-4.6", 407),
    "5.7 V8 W 254": ("CHV-W-5.7", 481), "5.7 V8 W 284": ("CHV-W-5.7", 481), "5.7 V8 W 319": ("CHV-W-5.7", 495), "5.7 V8 W 340": ("CHV-W-5.7", 495),
    "6.7 V8 W 365": ("CHV-W-6.7", 556), "6.7 V8 W 385": ("CHV-W-6.7", 569), "6.7 V8 W 431": ("CHV-W-6.7", 576),
    "5.4 V8 213": ("SBC-5.4", 434), "5.4 V8 223": ("SBC-5.4", 434), "5.4 V8 254": ("SBC-5.4", 475), "5.4 V8 279": ("SBC-5.4", 481),
    "5.4 V8 304": ("SBC-5.4", 488), "5.4 V8 355": ("SBC-5.4", 488),
    "5.0 V8 203": ("SBC-5.0", 407), "5.0 V8 147": ("SBC-5.0", 325), "5.0 V8 162": ("SBC-5.0", 339), "5.0 V8 177": ("SBC-5.0", 366),
    "5.0 V8 Z28 294": ("CHV-SBC-5.0-302", 393), "5.0 V8 Z28 193": ("SBC-5.0", 325), "5.0 V8 TPI 218": ("SBC-5.0", 400),
    "5.7 V8 253": ("SBC-5.7", 468), "5.7 V8 SS 299": ("SBC-5.7", 515), "5.7 V8 Z28 365": ("SBC-5.7", 515), "5.7 V8 248": ("SBC-5.7", 468),
    "5.7 V8 167": ("SBC-5.7", 373), "5.7 V8 147": ("SBC-5.7", 339), "5.7 V8 162": ("SBC-5.7", 366), "5.7 V8 172": ("SBC-5.7", 366),
    "5.7 V8 Z28 188": ("SBC-5.7", 380), "5.7 V8 TPI 228": ("SBC-5.7", 447), "5.7 V8 213": ("SBC-5.7", 407),
    "6.6 V8 177": ("SBC-6.6", 400), "4.4 V8 122": ("CHV-SBC-4.4", 291),
    "6.5 V8 330": ("CHV-BBC-6.5", 515), "6.5 V8 SS 330": ("CHV-BBC-6.5", 556), "6.5 V8 SS 380": ("CHV-BBC-6.5", 563), "6.5 V8 SS 355": ("CHV-BBC-6.5", 563),
    "7.0 V8 395": ("BBC-7.0", 624), "7.4 V8 350": ("BBC-7.4", 634), "7.4 V8 218": ("BBC-7.4", 481), "7.4 V8 233": ("BBC-7.4", 522),
    "3.3 V6 96": ("CHV-V6-3.3", 217), "3.8 V6 112": ("CHV-V6-3.8", 258), "4.3 V6 132": ("VORTEC-4.3", 285), "4.3 V6 157": ("VORTEC-4.3", 312),
    "4.3 V6 162": ("VORTEC-4.3", 319), "2.5 I4 Iron Duke 91": ("IRON-DUKE-2.5", 180), "2.8 V6 103": ("GM-2.8V6", 198), "2.8 V6 137": ("GM-2.8V6", 217),
    "3.1 V6 142": ("GM-3.1", 244), "6.2 V8 Diesel 132": ("CHV-DSL-6.2", 325), "6.2 V8 Diesel 145": ("CHV-DSL-6.2", 349),
    "6.5 V8 Turbo Diesel 192": ("CHV-DSL-6.5TD", 515), "5.7 V8 Diesel 106": ("OLDS-350D-5.7", 278),
}


def w(nom, debut=None, fin=None):
    fam, nm = M[nom]
    return v(nom, fam, nm, debut, fin)


# ---------------------------------------------------------------- avant-guerre
mg(L, "Classic Six", "Series C", "1", "1911-11", "1914-12", [v("4.9 L6 41", "CHV-L6-4.9", 230)], portes=4, places=5, reservoir=60,
   remarques="Première Chevrolet, dessinée par Louis Chevrolet ; " + IND)
mg(L, "Royal Mail", "Series H", "1", "1914-01", "1916-12", [v("2.8 L4 24", "CHV-L4-2.8", 130)], portes=2, places=2, reservoir=45,
   remarques="Series H : Royal Mail (roadster) et Baby Grand (torpédo) ; " + IND)
mg(L, "490", "490", "1", "1915-06", "1922-12", [v("2.8 L4 26", "CHV-L4-2.8", 135)], portes=4, places=5, reservoir=45,
   remarques="Concurrente de la Ford T ; " + IND)
mg(L, "Series FB", "FB", "1", "1918-01", "1922-12", [v("3.7 L4 38", "CHV-L4-3.7", 180)], portes=4, places=5, reservoir=55, remarques="Series FA et FB ; " + IND)
mg(L, "Superior", "Superior", "1", "1923-01", "1926-12", [v("2.8 L4 26", "CHV-L4-2.8", 135)], portes=4, places=5, reservoir=45, remarques=IND)
mg(L, "Capitol / National", "AA-AB", "1", "1927-01", "1928-12", [v("2.8 L4 26", "CHV-L4-2.8", 135, fin="1927-12"), v("2.8 L4 36", "CHV-L4-2.8", 150, "1928-01")],
   portes=4, places=5, reservoir=45, remarques="Series AA Capitol (1927) et AB National (1928), freins sur les quatre roues en 1928 ; " + IND)
mg(L, "International", "AC-AE", "1", "1929-01", "1931-12", [v("3.2 I6 47", "CHV-I6-3.2", 170, fin="1930-12"), v("3.2 I6 51", "CHV-I6-3.2", 176, "1931-01")],
   portes=4, places=5, reservoir=50, remarques="Series AC International, AD Universal et AE Independence, premier six cylindres « Stovebolt » ; " + IND)
mg(L, "Confederate", "BA", "1", "1932-01", "1932-12", [v("3.2 I6 61", "CHV-I6-3.2", 190)], portes=4, places=5, reservoir=50, remarques="Series BA ; " + IND)
mg(L, "Master", "1933", "1", "1933-01", "1936-12", [v("3.4 I6 66", "CHV-I6-3.4", 197, fin="1933-12"), v("3.4 I6 81", "CHV-I6-3.4", 210, "1934-01")],
   portes=4, places=5, reservoir=53, remarques="Master Eagle (1933), Master et Master Deluxe ; " + IND)
mg(L, "Master Deluxe", "1937", "1", "1937-01", "1940-12", [w("3.5 I6 86")], portes=4, places=5, reservoir=53,
   remarques="Master et Master Deluxe, puis Special Deluxe (1940) ; " + IND)
mg(L, "Special Deluxe", "1941", "1", "1941-01", "1948-12", [w("3.5 I6 91")], portes=4, places=5, reservoir=60,
   remarques="Special Deluxe, Fleetline, Stylemaster et Fleetmaster ; " + IND)
mg(L, "Styleline", "1949", "1", "1949-01", "1952-12", [w("3.5 I6 91"), w("3.9 I6 Powerglide 106", "1950-01")], portes=4, places=6, reservoir=61,
   remarques="Styleline et Fleetline, Powerglide proposée dès 1950 ; " + IND)

# ---------------------------------------------------------------- pleine taille (Impala, Bel Air, Biscayne)
P1958 = [w("3.9 I6 147"), w("4.6 V8 188"), w("4.6 V8 233"), w("5.7 V8 W 254"), w("5.7 V8 W 284"), w("5.7 V8 W 319")]
P1959 = [w("3.9 I6 137"), w("4.6 V8 172"), w("4.6 V8 188"), w("4.6 V8 233"), w("5.7 V8 W 254"), w("5.7 V8 W 284"), w("5.7 V8 W 340")]
P1961 = [w("3.9 I6 137", fin="1962-12"), w("3.8 I6 142", "1963-01"), w("4.6 V8 172", fin="1961-12"), w("4.6 V8 198", "1962-01"),
         w("5.4 V8 254", "1962-01"), w("5.4 V8 304", "1962-01"), w("5.7 V8 W 254", fin="1961-12"), w("6.7 V8 W 365", fin="1962-12"),
         w("6.7 V8 W 431", "1963-01")]
P1965 = [w("3.8 I6 142", fin="1965-12"), w("4.1 I6 157", "1966-01"), w("4.6 V8 198", fin="1967-12"), w("5.0 V8 203", "1968-01"),
         w("5.4 V8 254", fin="1968-12"), w("5.7 V8 253", "1969-01"), w("6.5 V8 330", fin="1969-12"), w("7.0 V8 395", "1966-01", "1969-12"),
         w("7.4 V8 350", "1970-01")]
P1971 = [w("4.1 I6 147", fin="1972-12"), w("5.7 V8 248", fin="1971-12"), w("5.7 V8 167", "1972-01", "1973-12"), w("5.7 V8 147", "1974-01"),
         w("6.6 V8 177", "1972-01"), w("7.4 V8 218", fin="1976-12")]
P1977 = [w("4.1 I6 112", fin="1979-12"), w("3.8 V6 112", "1980-01", "1984-12"), w("4.3 V6 132", "1985-01"), w("4.4 V8 122", "1980-01", "1982-12"),
         w("5.0 V8 147"), w("5.7 V8 172", fin="1979-12"), w("5.7 V8 Diesel 106", "1980-01")]
GRANDE = dict(portes=4, places=6)
mg(L, "Impala", "1958", "1", "1958-01", "1958-12", P1958, **GRANDE, reservoir=76, remarques="Haut de gamme Bel Air Impala, V8 « W » 348 ; " + IND)
mg(L, "Impala", "1959", "1", "1959-01", "1960-12", P1959, **GRANDE, reservoir=76, remarques="Ailes « papillon » de 1959 ; " + IND)
mg(L, "Impala", "1961", "1", "1961-01", "1964-12", P1961, **GRANDE, reservoir=76, remarques="Impala SS dès 1961, V8 409 ; " + IND)
mg(L, "Impala", "1965", "1", "1965-01", "1970-12", P1965, **GRANDE, reservoir=91, remarques="Record de ventes en 1965, dont Impala SS ; " + IND)
mg(L, "Impala", "B-body 1971", "1", "1971-01", "1976-12", P1971, **GRANDE, reservoir=98, remarques=IND)
mg(L, "Impala", "B-body 1977", "1", "1977-01", "1985-12", P1977, **GRANDE, reservoir=79, remarques="Pleine taille réduite ; " + IND)
mg(L, "Bel Air", "1958", "1", "1958-01", "1958-12", P1958[:4], **GRANDE, reservoir=76, remarques=IND)
mg(L, "Bel Air", "1959", "1", "1959-01", "1960-12", P1959[:5], **GRANDE, reservoir=76, remarques=IND)
mg(L, "Bel Air", "1961", "1", "1961-01", "1964-12", P1961[:6], **GRANDE, reservoir=76, remarques=IND)
mg(L, "Bel Air", "1965", "1", "1965-01", "1970-12", P1965[:6], **GRANDE, reservoir=91, remarques=IND)
mg(L, "Bel Air", "B-body 1971", "1", "1971-01", "1975-12", P1971[:5], **GRANDE, reservoir=98, remarques="Dernières Bel Air aux États-Unis en 1975 ; " + IND)
mg(L, "Biscayne", "1958", "1", "1958-01", "1958-12", P1958[:3], **GRANDE, reservoir=76, remarques="Entrée de gamme pleine taille, Delray ; " + IND)
mg(L, "Biscayne", "1959", "1", "1959-01", "1960-12", P1959[:4], **GRANDE, reservoir=76, remarques=IND)
mg(L, "Biscayne", "1961", "1", "1961-01", "1964-12", P1961[:6], **GRANDE, reservoir=76, remarques=IND)
mg(L, "Biscayne", "1965", "1", "1965-01", "1970-12", P1965[:6], **GRANDE, reservoir=91, remarques=IND)
mg(L, "Biscayne", "B-body 1971", "1", "1971-01", "1972-12", P1971[:3], **GRANDE, reservoir=98, remarques=IND)

# ---------------------------------------------------------------- Chevy II / Nova, Camaro, Malibu
C2 = [w("2.5 I4 91"), w("3.2 I6 122"), w("3.8 I6 142", "1964-01"), w("4.6 V8 198", "1964-01")]
mg(L, "Chevy II", "1962", "1", "1961-09", "1965-12", C2 + [w("5.4 V8 304", "1965-01")], portes=4, places=5, reservoir=61,
   remarques="Chevy II et Nova, Nova SS dès 1963 ; " + IND)
mg(L, "Chevy II", "1966", "1", "1966-01", "1967-12", C2 + [w("5.4 V8 279"), w("5.4 V8 355", "1966-01", "1966-12")], portes=4, places=5, reservoir=61,
   remarques="Chevy II Nova et Nova SS (327 L79) ; " + IND)
mg(L, "Nova", "X-body 1975", "1", "1975-01", "1979-12", [w("4.1 I6 106"), w("5.0 V8 147", "1977-01"), w("5.7 V8 147", fin="1976-12"), w("5.7 V8 172", "1977-01")],
   portes=4, places=5, reservoir=79, remarques="Nova, Nova Custom et Concours ; " + IND)
mg(L, "Nova", "E80", "1", "1984-09", "1988-12", [v("1.6 75", "TOYOTA-4A-1.6", 116)], portes=4, places=5, reservoir=50,
   remarques="Toyota Sprinter (AE82) assemblée par NUMMI ; " + IND)
mg(L, "Camaro", "F-body 1967", "1", "1966-09", "1969-12",
   [w("3.8 I6 142"), w("4.1 I6 157"), w("5.4 V8 213"), w("5.4 V8 279"), w("5.0 V8 203", "1969-01"), w("5.0 V8 Z28 294"), w("5.7 V8 SS 299"),
    w("6.5 V8 SS 330"), w("6.5 V8 SS 380")], portes=2, places=4, reservoir=68, remarques="Coupé et cabriolet, RS, SS et Z/28 ; " + IND)
mg(L, "Camaro", "F-body 1970", "1", "1970-02", "1981-12",
   [w("4.1 I6 157", fin="1972-12"), w("4.1 I6 106", "1973-01", "1979-12"), w("3.8 V6 112", "1980-01"), w("4.4 V8 122", "1979-01"),
    w("5.0 V8 203", fin="1973-12"), w("5.7 V8 253", fin="1971-12"), w("5.7 V8 Z28 365", fin="1972-12"), w("5.7 V8 147", "1973-01"),
    w("5.7 V8 Z28 188", "1977-01"), w("6.5 V8 SS 355", fin="1972-12")], portes=2, places=4, reservoir=79,
   remarques="Berlinetta, Rally Sport, SS et Z28 (absente en 1975-1976) ; " + IND)
mg(L, "Camaro", "F-body 1982", "1", "1982-01", "1992-12",
   [w("2.5 I4 Iron Duke 91", fin="1986-12"), w("2.8 V6 103", fin="1984-12"), w("2.8 V6 137", "1985-01", "1989-12"), w("3.1 V6 142", "1990-01"),
    w("5.0 V8 147"), w("5.0 V8 Z28 193", "1983-01", "1987-12"), w("5.0 V8 TPI 218", "1985-01"), w("5.7 V8 TPI 228", "1987-01")],
   portes=2, places=4, reservoir=60, remarques="Sport Coupe, Berlinetta, Z28, IROC-Z et RS ; " + IND)
mg(L, "Malibu", "G-body 1978", "1", "1977-09", "1983-12",
   [w("3.3 V6 96", fin="1979-12"), w("3.8 V6 112", "1980-01"), w("4.4 V8 122", fin="1982-12"), w("5.0 V8 147"), w("5.7 V8 Diesel 106", "1982-01")],
   portes=4, places=5, reservoir=68, remarques="Malibu Classic, berline, coupé et break (plateforme A, G-body dès 1982) ; " + IND)

# ---------------------------------------------------------------- pick-up, Blazer, Suburban
CK60 = [w("3.9 I6 137", fin="1962-12"), w("3.8 I6 142", "1963-01"), w("4.6 V8 162")]
CK67 = [w("4.1 I6 157"), w("4.8 I6 172"), w("5.0 V8 203", "1968-01"), w("5.4 V8 223", fin="1968-12"), w("5.7 V8 253", "1969-01")]
CK73 = [w("4.1 I6 106", fin="1984-12"), w("4.8 I6 117"), w("4.3 V6 157", "1985-01"), w("5.0 V8 147", "1976-01"), w("5.7 V8 162"),
        w("6.6 V8 177", "1975-01", "1980-12"), w("7.4 V8 233"), w("6.2 V8 Diesel 132", "1982-01")]
PU = dict(portes=2, places=3)
mg(L, "3100", "Advance Design", "1", "1947-06", "1955-03", [w("3.5 I6 91", fin="1953-12"), w("3.9 I6 114", "1954-01")], **PU, reservoir=68,
   remarques="Pick-up 3100 (½ t), 3600 et 3800 ; " + IND)
mg(L, "3100", "Task Force", "1", "1955-03", "1959-12", [w("3.9 I6 125"), w("4.3 V8 147", fin="1957-12"), w("4.6 V8 162", "1958-01")], **PU, reservoir=68,
   remarques="Task Force, dont Cameo Carrier et Apache (1958-1959) ; " + IND)
mg(L, "C/K", "C/K 1960", "1", "1959-09", "1966-12", CK60, **PU, reservoir=68, remarques="C10 / K10 (4x4), suspension avant indépendante ; " + IND)
mg(L, "C/K", "C/K 1967", "1", "1966-09", "1972-12", CK67, **PU, reservoir=76, remarques="« Action Line », C10 / K10, Cheyenne ; " + IND)
mg(L, "C/K", "C/K 1973", "1", "1972-09", "1987-12", CK73, **PU, reservoir=95, remarques="« Square Body », C10 / K10, Silverado, Scottsdale ; " + IND)
mg(L, "C/K", "GMT400", "1", "1987-09", "1998-12",
   [w("4.3 V6 162"), w("5.0 V8 177"), w("5.7 V8 213"), w("7.4 V8 233"), w("6.2 V8 Diesel 145", fin="1993-12"), w("6.5 V8 Turbo Diesel 192", "1994-01")],
   **PU, reservoir=95, remarques="C1500 / K1500, devenu Silverado en 1999 ; " + IND)
mg(L, "Blazer", "K5 1969", "1", "1968-09", "1972-12", CK67[:3] + CK67[4:], portes=2, places=5, reservoir=91, remarques="K5 Blazer, toit amovible ; " + IND)
mg(L, "Blazer", "K5 1973", "1", "1972-09", "1991-12",
   [w("4.1 I6 106", fin="1984-12"), w("5.0 V8 162", "1981-01"), w("5.7 V8 162"), w("6.6 V8 177", "1975-01", "1980-12"), w("6.2 V8 Diesel 132", "1982-01")],
   portes=2, places=5, reservoir=117, remarques="K5 Blazer « Square Body » ; " + IND)
mg(L, "Suburban", "1960", "1", "1959-09", "1966-12", CK60, portes=3, places=8, reservoir=76, remarques="Suburban Carryall ; " + IND)
mg(L, "Suburban", "1967", "1", "1966-09", "1972-12", CK67, portes=4, places=9, reservoir=79, remarques=IND)
mg(L, "Suburban", "1973", "1", "1972-09", "1991-12", CK73, portes=4, places=9, reservoir=151, remarques="Quatre portes et hayon ou portes de grange ; " + IND)

# ---------------------------------------------------------------- petites importées
mg(L, "Sprint", "SA", "1", "1984-09", "1988-12", [v("1.0 49", "SUZUKI-G10-1.0", 77)], portes=3, places=4, reservoir=35,
   remarques="Suzuki Cultus (Swift) importée, puis Geo Metro ; " + IND)
mg(L, "Spectrum", "R", "1", "1984-09", "1988-12", [v("1.5 71", "ISUZU-4XC1-1.5", 118)], portes=4, places=5, reservoir=42,
   remarques="Isuzu I-Mark (Gemini) importée, puis Geo Spectrum ; " + IND)

MOT = Motorisations("Chevrolet", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Chevrolet": L}
MOTEURS = MOT.moteurs()
