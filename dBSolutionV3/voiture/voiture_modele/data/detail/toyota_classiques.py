"""Toyota anciennes absentes de toyota.py et toyota_complement.py (1966-1997) : Corolla E10 à E90, Celica A20 à T160,
Carina A10 à A60, Camry V10 / V20, Starlet KP40, Hilux N30 à N80.
Moteurs 4A-GE / 4A-FE / 3S / 2C / 2L repris de toyota.py, 2K / 3A de toyota_complement.py, 22R de toyota_usa.py ;
moteurs K, T, R, A, S, E et C anciens ajoutés. Puissances DIN européennes en ch ; couples, réservoirs et freins indicatifs.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from . import toyota as ty
from . import toyota_complement as tc
from . import toyota_usa as tu

E_, D = "ESS", "DSL"
C, B = "CHAINE", "COURROIE"


def a(l, rpm, nmrpm, q, d=C, c=E_, km=10000):
    return f("ATM", c, l, d, 4, rpm, nmrpm, "15W40", q, km)


def v(nom, fam, nm, debut=None, fin=None):
    sp = {k: x for k, x in (("debut", debut), ("fin", fin)) if x}
    return (nom, fam, nm, sp) if sp else (nom, fam, nm)


FAMILLES = {
    "TOY-K-1.1": a(1.1, 6000, 3800, 3.0), "TOY-3K-1.2": a(1.2, 6000, 3800, 3.0), "TOY-4K-1.3": a(1.3, 5600, 3600, 3.2),
    "TOY-T-1.4": a(1.4, 6000, 3800, 3.5), "TOY-2T-1.6": a(1.6, 5600, 3800, 3.5), "TOY-2TG-1.6": a(1.6, 6400, 5200, 3.8),
    "TOY-18R-2.0": a(2.0, 5500, 3600, 4.0), "TOY-18RG-2.0": a(2.0, 6000, 4800, 4.2), "TOY-12R-1.6": a(1.6, 5400, 3000, 4.0),
    "TOY-2A-1.3": a(1.3, 6000, 3600, 3.2, B), "TOY-4AC-1.6": a(1.6, 5600, 3600, 3.3, B),
    "TOY-1S-1.8": a(1.8, 5200, 3400, 3.8, B), "TOY-2S-2.0": a(2.0, 5200, 3400, 3.8, B), "TOY-2E-1.3": a(1.3, 6000, 3800, 3.2, B),
    "TOY-1C-1.8D": a(1.8, 4700, 2800, 4.2, B, D), "TOY-L-2.2D": a(2.2, 4200, 2400, 5.0, B, D),
    "TOY-2VZ-2.5": f("ATM", E_, 2.5, B, 6, 5800, 4600, "10W40", 4.0, 15000, a="V"),
    "TOY-2K-1.0": tc.FAMILLES["TOY-2K-1.0"], "TOY-3A-1.5": tc.FAMILLES["TOY-3A-1.5"],
    **{k: ty.FAMILLES[k] for k in ("4A-GE", "4A-FE", "3S-FE", "3S-GE", "3S-GTE", "2C", "2L")},
    "22R-E": tu.FAMILLES["22R-E"],
}
mg = SaisieMoteurs(FAMILLES, "Toyota")
L = []
IND = "versions européennes ; couple, réservoir et freins indicatifs, à vérifier"

# ---------------------------------------------------------------- Corolla
mg(L, "Corolla", "E10", "1", "1966-11", "1970-05", [v("1.1 60", "TOY-K-1.1", 85)], portes=2, places=5, reservoir=38,
   remarques="Première Corolla, moteur K ; " + IND)
mg(L, "Corolla", "E20", "1", "1970-05", "1974-04",
   [v("1.2 68", "TOY-3K-1.2", 95), v("1.4 86", "TOY-T-1.4", 117), v("Levin 1.6 115", "TOY-2TG-1.6", 142, "1972-03")],
   portes=2, places=5, reservoir=45, remarques="Levin / Sprinter Trueno à double arbre 2T-G ; " + IND)
mg(L, "Corolla", "E30 / E50", "1", "1974-04", "1979-03",
   [v("1.2 55", "TOY-3K-1.2", 87), v("1.6 75", "TOY-2T-1.6", 118), v("Levin 1.6 110", "TOY-2TG-1.6", 142)],
   portes=4, places=5, reservoir=50, remarques=IND)
mg(L, "Corolla", "E70", "1", "1979-03", "1987-12",
   [v("1.3 65", "TOY-4K-1.3", 98), v("1.6 75", "TOY-2T-1.6", 118, fin="1983-05"), v("Levin 1.6 115", "TOY-2TG-1.6", 142, fin="1983-05")],
   portes=4, places=5, reservoir=50, remarques="Break (Liftback / Wagon) jusqu'en 1987 ; " + IND)
mg(L, "Corolla", "E80", "1", "1983-05", "1987-05",
   [v("1.3 75", "TOY-2A-1.3", 105), v("1.6 84", "TOY-4AC-1.6", 130), v("GT 1.6 16V 124", "4A-GE", 142), v("1.8 D 58", "TOY-1C-1.8D", 113)],
   portes=5, places=5, reservoir=50, remarques="Traction avant (sauf coupé AE86 à propulsion) ; " + IND)
mg(L, "Corolla", "E90", "1", "1987-05", "1992-06",
   [v("1.3 75", "TOY-2E-1.3", 103), v("1.6 94", "4A-FE", 135, "1989-01"), v("GTi 1.6 16V 124", "4A-GE", 142), v("1.8 D 64", "TOY-1C-1.8D", 115)],
   portes=5, places=5, reservoir=50, remarques="Versions 4WD (break) ; " + IND)
# ---------------------------------------------------------------- Celica
mg(L, "Celica", "A20", "1", "1970-12", "1977-08",
   [v("1.6 86", "TOY-2T-1.6", 120), v("GT 1.6 115", "TOY-2TG-1.6", 142), v("2.0 105", "TOY-18R-2.0", 160, "1972-08")],
   portes=2, places=4, reservoir=50, remarques="Coupé et Liftback (A30) ; " + IND)
mg(L, "Celica", "A40", "1", "1977-08", "1981-07", [v("1.6 86", "TOY-2T-1.6", 120), v("2.0 90", "TOY-18R-2.0", 147), v("GT 2.0 118", "TOY-18RG-2.0", 162)],
   portes=2, places=4, reservoir=61, remarques="Coupé et Liftback ; Celica Supra (A40) dans la gamme Supra ; " + IND)
mg(L, "Celica", "A60", "1", "1981-07", "1985-08", [v("1.6 86", "TOY-2T-1.6", 120), v("2.0 105", "TOY-2S-2.0", 160), v("GT 2.0 130", "TOY-18RG-2.0", 167)],
   portes=2, places=4, reservoir=61, remarques="Coupé, Liftback et cabriolet ; " + IND)
mg(L, "Celica", "T160", "1", "1985-08", "1989-08",
   [v("1.6 GT 16V 124", "4A-GE", 142), v("2.0 GT 16V 150", "3S-GE", 180), v("GT-Four 2.0 Turbo 185", "3S-GTE", 240, "1987-10")],
   portes=3, places=4, reservoir=60, remarques="Première Celica à traction avant ; GT-Four à transmission intégrale ; " + IND)
# ---------------------------------------------------------------- Carina, Camry, Starlet
mg(L, "Carina", "A10", "1", "1970-12", "1977-08", [v("1.4 86", "TOY-T-1.4", 117), v("1.6 88", "TOY-2T-1.6", 130)],
   portes=4, places=5, reservoir=50, remarques=IND)
mg(L, "Carina", "A40", "1", "1977-08", "1981-09", [v("1.6 75", "TOY-2T-1.6", 118), v("1.6 GT 115", "TOY-2TG-1.6", 142)],
   portes=4, places=5, reservoir=50, remarques=IND)
mg(L, "Carina", "A60", "1", "1981-09", "1984-12", [v("1.6 75", "TOY-2T-1.6", 118), v("1.8 D 58", "TOY-1C-1.8D", 113, "1982-01")],
   portes=4, places=5, reservoir=60, remarques="Remplacée par la Carina II (T150) ; " + IND)
mg(L, "Camry", "V10", "1", "1982-03", "1986-08", [v("1.8 90", "TOY-1S-1.8", 145), v("2.0 105", "TOY-2S-2.0", 160, "1983-08"), v("2.0 D 73", "2C", 128, "1984-01")],
   portes=4, places=5, reservoir=55, remarques="Première Camry à traction avant ; " + IND)
mg(L, "Camry", "V20", "1", "1986-08", "1991-06", [v("2.0 121", "3S-FE", 170), v("2.5 V6 160", "TOY-2VZ-2.5", 211, "1988-01")],
   portes=4, places=5, reservoir=60, remarques="Versions All-Trac (4WD) ; " + IND)
mg(L, "Starlet", "KP40", "1", "1973-04", "1978-02", [v("1.0 47", "TOY-2K-1.0", 69), v("1.2 64", "TOY-3K-1.2", 92)],
   portes=2, places=4, reservoir=38, remarques="Publica Starlet ; " + IND)
# ---------------------------------------------------------------- Hilux
mg(L, "Hilux", "N30 / N40", "1", "1978-09", "1983-08", [v("1.6 80", "TOY-12R-1.6", 125), v("2.2 D 62", "TOY-L-2.2D", 128)],
   portes=2, places=3, reservoir=60, remarques="Premier Hilux 4 × 4 (1979) ; " + IND)
mg(L, "Hilux", "N50 / N60", "1", "1983-08", "1988-08", [v("2.4 102", "22R-E", 184), v("2.4 D 83", "2L", 165)], portes=2, places=3, reservoir=65, remarques=IND)
mg(L, "Hilux", "N80", "1", "1988-08", "1997-08", [v("2.4 113", "22R-E", 186), v("2.4 D 83", "2L", 165)], portes=2, places=3, reservoir=65, remarques=IND)

MOT = Motorisations("Toyota", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)
DETAIL = {"Toyota": L}
MOTEURS = MOT.moteurs()
