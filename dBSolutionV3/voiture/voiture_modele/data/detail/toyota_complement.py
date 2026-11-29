"""Toyota (complément) : 2000GT, Sports 800, Crown, Corona, Century, Cressida, Starlet, Tercel, Carina II, Paseo et Picnic. Moteurs repris de toyota.py
(mêmes codes) ; moteurs anciens ajoutés. Puissances en ch, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .toyota import FAMILLES as FAMILLES_TOY

FAMILLES = {
    **{k: FAMILLES_TOY[k] for k in ("4E-FE", "3S-FE", "5M-GE", "4A-FE", "7M-GE")},
    "TOY-3M-2.0": f("ATM", "ESS", 2.0, "CHAINE", 6, 6600, 5000, "20W50", 5.0, 5000),
    "TOY-2U-0.8": f("ATM", "ESS", 0.8, "NC", 2, 5400, 3800, "20W50", 2.5, 5000, a="PLAT"),
    "TOY-M-2.0": f("ATM", "ESS", 2.0, "CHAINE", 6, 5600, 3600, "20W50", 4.5, 5000),
    "TOY-R-1.9": f("ATM", "ESS", 1.9, "CHAINE", 4, 5500, 3600, "20W50", 4.0, 5000),
    "TOY-1GZ-5.0": f("ATM", "ESS", 5.0, "CHAINE", 12, 5200, 4000, "5W30", 7.0, 10000, a="V"),
    "TOY-3V-4.0": f("ATM", "ESS", 4.0, "COURROIE", 8, 4800, 3600, "10W40", 5.5, 10000, a="V"),
    "TOY-2K-1.0": f("ATM", "ESS", 1.0, "CHAINE", 4, 5800, 3600, "10W40", 3.0, 5000),
    "TOY-3A-1.5": f("ATM", "ESS", 1.5, "COURROIE", 4, 5600, 3600, "10W40", 3.5, 10000),
    "TOY-5E-1.5": f("ATM", "ESS", 1.5, "COURROIE", 4, 6400, 4800, "10W40", 3.5, 10000),
}
mg = SaisieMoteurs(FAMILLES, "Toyota")
L = []
IND = "données indicatives"
mg(L, "2000GT", "MF10", "1", "1967-05", "1970-08", [("2.0 L6 150", "TOY-3M-2.0", 175)], portes=2, places=2, reservoir=60, remarques="Coupé de prestige (351 ex.), moteur Yamaha double arbre ; " + IND)
mg(L, "Sports 800", "UP15", "1", "1965-04", "1969-12", [("0.8 Flat-2 45", "TOY-2U-0.8", 67)], portes=2, places=2, reservoir=30, remarques="« Yota-Hachi », toit targa ; " + IND)
mg(L, "Crown", "S40-S150", "1", "1955-01", "2001-12", [("2.0 L6 105", "TOY-M-2.0", 160, {"fin": "1979-12"}), ("2.8 L6 170", "5M-GE", 236, {"debut": "1980-01", "fin": "1991-12"}),
   ("3.0 L6 204", "7M-GE", 254, {"debut": "1992-01"})], portes=4, places=5, reservoir=70, remarques="Berline de prestige, exportée en Europe jusqu'aux années 1980 ; " + IND)
mg(L, "Corona", "T20-T190", "1", "1957-07", "2001-12", [("1.9 90", "TOY-R-1.9", 145, {"fin": "1983-12"}), ("1.6 107", "4A-FE", 145, {"debut": "1984-01"})], portes=4, places=5, reservoir=60,
   remarques="Berline familiale (remplacée par la Carina E en Europe) ; " + IND)
mg(L, "Century", "G40 / G50", "1", "1967-11", None, [("4.0 V8 180", "TOY-3V-4.0", 280, {"fin": "1997-03"}), ("5.0 V12 280", "TOY-1GZ-5.0", 460, {"debut": "1997-04", "fin": "2017-12"})],
   portes=4, places=5, reservoir=95, remarques="Limousine d'apparat japonaise (V8 hybride depuis 2018 non saisi) ; " + IND)
mg(L, "Cressida", "X30-X80", "1", "1976-01", "1992-12", [("2.8 L6 170", "5M-GE", 236)], portes=4, places=5, reservoir=65, remarques="Mark II à l'export ; " + IND)
mg(L, "Starlet", "P60-P90", "1", "1978-01", "1999-12", [("1.0 47", "TOY-2K-1.0", 72, {"fin": "1984-12"}), ("1.3 75", "4E-FE", 110, {"debut": "1990-01"})], portes=3, places=4, reservoir=40, remarques="Citadine (remplacée par la Yaris) ; " + IND)
mg(L, "Tercel", "AL20-L50", "1", "1978-08", "1999-12", [("1.5 71", "TOY-3A-1.5", 115)], portes=3, places=5, reservoir=45, remarques="Dont Tercel 4WD break ; " + IND)
mg(L, "Carina II", "T150 / T170", "1", "1983-09", "1992-12", [("1.6 107", "4A-FE", 145), ("2.0 128", "3S-FE", 178, {"debut": "1987-01"})], portes=4, places=5, reservoir=60, remarques="Berline et break ; " + IND)
mg(L, "Paseo", "L40 / L50", "1", "1991-08", "1999-12", [("1.5 90", "TOY-5E-1.5", 125)], portes=2, places=4, reservoir=45, remarques="Coupé dérivé de la Tercel ; " + IND)
mg(L, "Picnic", "XM10", "1", "1996-05", "2001-12", [("2.0 129", "3S-FE", 178)], portes=5, places=6, reservoir=60, remarques="Monospace (Ipsum au Japon) ; " + IND)

MOT = Motorisations("Toyota", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Toyota": L}
MOTEURS = MOT.moteurs()
