"""Italiennes anciennes manquantes (1908-1993) : Autobianchi (Bianchina, Primula, A111, A112), Iso (Isetta, Rivolta IR 300, Grifo,
Fidia, Lele), Bizzarrini (5300 GT Strada), Lancia d'avant 1940 (Alpha, Beta 15/20 HP, Gamma 20 HP, Theta, Kappa, Trikappa, Artena,
Astura) et Trevi, Ferrari 208 et Mondial, Maserati Quattroporte II et III.
Moteurs Fiat repris de fiat.py et fiat_classiques.py, V8 Chevrolet de chevrolet_classiques.py, V8 Ford 351 de de_tomaso.py,
moteurs Ferrari de ferrari.py, moteurs Maserati de maserati.py, double arbre Lancia de lancia.py.
Puissances en ch (hp × 1,014 pour les V8 américains, puissance brute). Couples, réservoirs et freins indicatifs, à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from . import fiat as fi
from . import fiat_classiques as fc
from . import chevrolet_classiques as cc
from . import de_tomaso as dt
from . import ferrari as fe
from . import maserati as ma
from . import lancia as la

E_ = "ESS"


def a(l, n, rpm, nmrpm, q, km=3000, d="NC", **kw):
    return f("ATM", E_, l, d, n, rpm, nmrpm, "SAE30", q, km, **kw)


def v(nom, fam, nm, debut=None, fin=None):
    sp = {k: x for k, x in (("debut", debut), ("fin", fin)) if x}
    return (nom, fam, nm, sp) if sp else (nom, fam, nm)


IND = "modèle ancien : couple, réservoir et freins indicatifs, à vérifier"

# ================================================================ Autobianchi
FAB = {
    "F2-0.5": fi.FAMILLES["F2-0.5"], "F100-0.9": fi.FAMILLES["F100-0.9"], "F100-1.05": fi.FAMILLES["F100-1.05"],
    "F100-0.98": f("ATM", E_, 0.98, "CHAINE", 4, 6600, 4200, "20W50", 3.5, 5000),
    "FIAT-103-L4-1.2": fc.FAMILLES["FIAT-103-L4-1.2"], "FIAT-124A-L4-1.4": fc.FAMILLES["FIAT-124A-L4-1.4"],
}
mab = SaisieMoteurs(FAB, "Fiat")
LAB = []
mab(LAB, "Bianchina", "110B", "1", "1957-09", "1969-12",
    [v("0.5 15", "F2-0.5", 26, fin="1959-12"), v("0.5 17", "F2-0.5", 30, "1959-09"), v("Special 0.5 21", "F2-0.5", 33, "1960-01", "1965-12")],
    portes=2, places=4, reservoir=22, remarques="Base Fiat 500 : Trasformabile, Berlina, Cabriolet, Panoramica (break) ; " + IND)
mab(LAB, "Primula", "Primula", "1", "1964-10", "1970-12",
    [v("1.2 59", "FIAT-103-L4-1.2", 86, fin="1968-12"), v("65 C 1.2 65", "FIAT-103-L4-1.2", 90, "1968-01"),
     v("Coupé S 1.4 75", "FIAT-124A-L4-1.4", 110, "1968-01")], portes=3, places=5, reservoir=40,
    remarques="Traction avant à moteur transversal, banc d'essai du schéma Giacosa ; " + IND)
mab(LAB, "A111", "A111", "1", "1969-03", "1972-12", [v("1.4 70", "FIAT-124A-L4-1.4", 108)], portes=4, places=5, reservoir=45, remarques=IND)
mab(LAB, "A112", "A112", "1", "1969-11", "1986-12",
    [v("0.9 44", "F100-0.9", 62, fin="1977-12"), v("Elegant 0.97 48", "F100-0.98", 68, "1977-01"),
     v("Abarth 1.0 58", "F100-0.98", 72, "1971-01", "1975-12"), v("Abarth 1.05 70", "F100-1.05", 86, "1975-01")],
    portes=3, places=4, reservoir=30, remarques="Sept séries, environ 1,25 million d'ex. ; " + IND)

# ================================================================ Iso et Bizzarrini
FIS = {
    "ISO-2T-0.24": f("ATM", E_, 0.24, "NC", 2, 4750, 3000, "SAE30", 1.0, 2000),
    "SBC-5.4": cc.FAMILLES["SBC-5.4"], "BBC-7.0": cc.FAMILLES["BBC-7.0"], "FORD-351C-5.8": dt.FAMILLES["FORD-351C-5.8"],
}


def mot_iso(fam):
    if fam.startswith(("SBC", "BBC")):
        return cc.motoriste(fam)
    return "Ford" if fam.startswith("FORD") else "Iso"


mis = SaisieMoteurs(FIS, "Iso", mot_iso)
LIS = []
mis(LIS, "Isetta", "Isetta", "1", "1953-11", "1956-12", [v("0.24 9", "ISO-2T-0.24", 12)], portes=2, places=2, reservoir=13,
    remarques="Bicylindre deux temps à pistons jumelés 236 cm³, porte frontale unique (choix 1 porte absent) ; licence BMW / VELAM ; " + IND)
mis(LIS, "Rivolta IR 300", "IR 300", "1", "1962-09", "1970-12", [v("5.4 V8 304", "SBC-5.4", 488), v("5.4 V8 345", "SBC-5.4", 466)],
    portes=2, places=4, reservoir=95, remarques="Coupé 2+2 Bertone (Giugiaro), V8 Chevrolet 327 ; " + IND)
mis(LIS, "Grifo", "Grifo", "1", "1965-01", "1974-12",
    [v("5.4 V8 304", "SBC-5.4", 488, fin="1972-12"), v("5.4 V8 355", "SBC-5.4", 488, fin="1972-12"), v("7 Litri 7.0 V8 441", "BBC-7.0", 624, "1968-01", "1972-12"),
     v("5.8 V8 330", "FORD-351C-5.8", 515, "1972-06")], portes=2, places=2, reservoir=100,
    remarques="GT Bertone ; V8 Ford 351 Cleveland à partir de 1972 ; " + IND)
mis(LIS, "Fidia", "Fidia", "1", "1967-09", "1975-12", [v("5.4 V8 304", "SBC-5.4", 488, fin="1972-12"), v("5.8 V8 330", "FORD-351C-5.8", 515, "1972-06")],
    portes=4, places=5, reservoir=100, remarques="Berline Ghia, « les quatre places les plus rapides du monde » ; " + IND)
mis(LIS, "Lele", "Lele", "1", "1969-11", "1974-12", [v("5.4 V8 304", "SBC-5.4", 488, fin="1972-12"), v("5.8 V8 330", "FORD-351C-5.8", 515, "1972-06")],
    portes=2, places=4, reservoir=95, remarques="Coupé 2+2 Bertone (Gandini) ; " + IND)
mbz = SaisieMoteurs(FIS, "Bizzarrini", mot_iso)
LBZ = []
mbz(LBZ, "5300 GT Strada", "5300 GT", "1", "1965-01", "1969-12", [v("5.4 V8 370", "SBC-5.4", 488)], portes=2, places=2, reservoir=130,
    remarques="Dérivée de l'Iso Grifo A3/C, V8 Chevrolet 327 ; environ 130 ex. ; " + IND)

# ================================================================ Lancia
FLA = {
    "LANCIA-L4-2.5": a(2.5, 4, 1800, 1200, 6.0, 2000), "LANCIA-L4-3.1": a(3.1, 4, 1800, 1200, 6.0, 2000),
    "LANCIA-L4-3.5": a(3.5, 4, 1500, 1000, 7.0, 2000), "LANCIA-L4-4.9": a(4.9, 4, 2200, 1400, 8.0, 2000),
    "LANCIA-V8-4.6": a(4.6, 8, 2500, 1500, 9.0, 3000, a="V"), "LANCIA-V4-1.9": a(1.9, 4, 4000, 2500, 4.5, a="V"),
    "LANCIA-V8-2.6": a(2.6, 8, 4000, 2500, 7.0, a="V"), "LANCIA-V8-3.0": a(3.0, 8, 4000, 2500, 7.0, a="V"),
    "FTC-1.6": la.FAMILLES["FTC-1.6"], "FTC-2.0": la.FAMILLES["FTC-2.0"], "FTC-2.0SC": la.FAMILLES["FTC-2.0SC"],
}
mla = SaisieMoteurs(FLA, "Lancia", la.motoriste)
LLA = []
mla(LLA, "Alpha", "Alpha", "1", "1908-01", "1909-12", [v("2.5 28", "LANCIA-L4-2.5", 110)], portes=4, places=4, reservoir=60,
    remarques="Tipo 51 « 12 HP », première Lancia, quatre cylindres 2 543 cm³ ; Dialfa six cylindres non saisie ; " + IND)
mla(LLA, "Beta 15/20 HP", "Beta 1909", "1", "1909-01", "1910-12", [v("3.1 34", "LANCIA-L4-3.1", 140)], portes=4, places=4, reservoir=60, remarques=IND)
mla(LLA, "Gamma 20 HP", "Gamma 1910", "1", "1910-01", "1911-12", [v("3.5 40", "LANCIA-L4-3.5", 170)], portes=4, places=4, reservoir=70, remarques=IND)
mla(LLA, "Theta", "Theta", "1", "1913-01", "1918-12", [v("4.9 70", "LANCIA-L4-4.9", 260)], portes=4, places=5, reservoir=80,
    remarques="Première voiture européenne à équipement électrique complet de série ; " + IND)
mla(LLA, "Kappa", "Kappa", "1", "1919-01", "1922-12", [v("4.9 70", "LANCIA-L4-4.9", 260), v("Dikappa 4.9 87", "LANCIA-L4-4.9", 280, "1921-01")],
    portes=4, places=5, reservoir=80, remarques="Dikappa à soupapes en tête ; " + IND)
mla(LLA, "Trikappa", "Trikappa", "1", "1922-01", "1925-12", [v("4.6 V8 98", "LANCIA-V8-4.6", 290)], portes=4, places=5, reservoir=90,
    remarques="V8 à 14° à arbre à cames en tête ; " + IND)
mla(LLA, "Artena", "Artena", "1", "1931-01", "1936-12", [v("1.9 V4 55", "LANCIA-V4-1.9", 120)], portes=4, places=5, reservoir=50, remarques=IND)
mla(LLA, "Astura", "Astura", "1", "1931-10", "1939-12", [v("2.6 V8 72", "LANCIA-V8-2.6", 160, fin="1932-12"), v("3.0 V8 82", "LANCIA-V8-3.0", 180, "1933-01")],
    portes=4, places=5, reservoir=75, remarques="V8 à 19°, nombreuses carrosseries spéciales (Pinin Farina, Castagna) ; " + IND)
mla(LLA, "Trevi", "828 T", "1", "1980-09", "1984-12",
    [v("1.6 100", "FTC-1.6", 132), v("2.0 115", "FTC-2.0", 172, fin="1981-12"), v("2.0 i.e. 122", "FTC-2.0", 172, "1981-01"),
     v("VX 2.0 Volumex 135", "FTC-2.0SC", 206, "1982-10")], portes=4, places=5, reservoir=50, remarques="Tricorps dérivé de la Beta ; " + IND)

# ================================================================ Ferrari
FFE = {"FERRARI-V8-2.0": f("ATM", E_, 2.0, "COURROIE", 8, 6800, 4600, "20W50", 10.0, 5000, a="V"),
       "V8T-2.0": fe.FAMILLES["V8T-2.0"], "V8-3.0": fe.FAMILLES["V8-3.0"], "V8-3.2": fe.FAMILLES["V8-3.2"], "V8-3.4": fe.FAMILLES["V8-3.4"]}
mfe = SaisieMoteurs(FFE, "Ferrari")
LFE = []
mfe(LFE, "208", "F106", "208", "1980-01", "1985-12", [v("GTB 155", "FERRARI-V8-2.0", 177, fin="1981-12"), v("GTS 155", "FERRARI-V8-2.0", 177, fin="1981-12"),
    v("GTB Turbo 220", "V8T-2.0", 245, "1982-01"), v("GTS Turbo 220", "V8T-2.0", 245, "1983-01")], portes=2, places=2, reservoir=74,
    remarques="Version 2 litres de la 308 pour le marché italien (fiscalité) ; " + IND)
mfe(LFE, "Mondial", "Mondial", "1", "1980-03", "1993-12",
    [v("8 214", "V8-3.0", 243, fin="1982-09"), v("Quattrovalvole 240", "V8-3.0", 260, "1982-10", "1985-09"), v("3.2 270", "V8-3.2", 304, "1985-09", "1989-04"),
     v("t 300", "V8-3.4", 323, "1989-03")], portes=2, places=4, reservoir=87,
    remarques="Coupé 2+2 Pininfarina à moteur central, Cabriolet dès 1983 ; t à moteur longitudinal et boîte transversale ; " + IND)

# ================================================================ Maserati
FMA = {k: ma.FAMILLES[k] for k in ("MASERATI-C114-3.0", "MASERATI-V8-4.2", "MASERATI-V8-4.9")}
mma = SaisieMoteurs(FMA, "Maserati", ma.motoriste)
LMA = []
mma(LMA, "Quattroporte II", "AM123", "1", "1974-10", "1978-12", [v("3.0 V6 213", "MASERATI-C114-3.0", 255)], portes=4, places=5, reservoir=90,
    remarques="Traction avant sur base Citroën SM, environ 13 ex. ; " + IND)
mma(LMA, "Quattroporte III", "AM330", "1", "1979-01", "1990-12",
    [v("4.2 V8 255", "MASERATI-V8-4.2", 350), v("4.9 V8 280", "MASERATI-V8-4.9", 400, fin="1986-12"), v("Royale 4.9 V8 300", "MASERATI-V8-4.9", 410, "1986-01")],
    portes=4, places=5, reservoir=100, remarques="Berline Giugiaro (Italdesign) ; boîte automatique Chrysler proposée ; " + IND)

for _d in LMA:
    if _d["variante"].startswith("Royale"):
        _d["boites"] = [("Maserati", "BVM 5 rapports"), ("Maserati", "BVA 3 rapports")]  # ZF 5 rapports ou Chrysler TorqueFlite

DETAIL = {"Autobianchi": LAB, "Iso": LIS, "Bizzarrini": LBZ, "Lancia": LLA, "Ferrari": LFE, "Maserati": LMA}
MOTEURS = {}
for mot, fam, lst, nom in ((mab, FAB, LAB, "Fiat"), (mis, FIS, LIS, "Iso"), (mbz, FIS, LBZ, "Bizzarrini"), (mla, FLA, LLA, "Lancia"),
                           (mfe, FFE, LFE, "Ferrari"), (mma, FMA, LMA, "Maserati")):
    M = Motorisations(nom, fam, mot.table, mot.eres, prefixes=())
    M.lier(lst)
    for k, x in M.moteurs().items():
        deja = {m["code_moteur"] for m in MOTEURS.get(k, [])}
        MOTEURS.setdefault(k, []).extend(m for m in x if m["code_moteur"] not in deja)
