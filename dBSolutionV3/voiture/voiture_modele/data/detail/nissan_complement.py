"""Nissan (complément, dont modèles vendus sous la marque Datsun) : Fairlady Z / Datsun 240Z-260Z-280Z (S30), 280ZX (S130), 300ZX Z31, Skyline (C10 GT-R,
R32, R33, R34 dont GT-R), Sunny / Datsun 1200 (B110, B310, N14 dont GTI-R), Bluebird (510, T12), Maxima QX, Serena, Figaro, Cube, Titan et Armada.
Moteurs repris de nissan.py (mêmes codes) ; moteurs L, S20, FJ20, RB, VG, A, VQ et VK ajoutés. Puissances en ch, données anciennes indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .nissan import FAMILLES as FAMILLES_NISSAN

FAMILLES = {
    **{k: FAMILLES_NISSAN[k] for k in ("SR20DET", "GA16DE", "HR16DE", "CD20", "MA10")},
    "L16": f("ATM", "ESS", 1.6, "CHAINE", 4, 5600, 3600, "10W40", 4.0, 5000),
    "L24": f("ATM", "ESS", 2.4, "CHAINE", 6, 5600, 4400, "10W40", 4.5, 5000),
    "L26": f("ATM", "ESS", 2.6, "CHAINE", 6, 5600, 4400, "10W40", 4.5, 5000),
    "L28": f("ATM", "ESS", 2.8, "CHAINE", 6, 5600, 4400, "10W40", 4.5, 5000),
    "L28ET": f("TURBO", "ESS", 2.8, "CHAINE", 6, 5600, 2800, "10W40", 4.5, 5000),
    "S20": f("ATM", "ESS", 2.0, "CHAINE", 6, 7000, 5600, "20W50", 5.0, 5000),
    "FJ20ET": f("TURBO", "ESS", 2.0, "CHAINE", 4, 6400, 4400, "10W40", 4.0, 5000),
    "VG30E": f("ATM", "ESS", 3.0, "COURROIE", 6, 5200, 4000, "10W40", 4.5, 10000, a="V"),
    "VG30ET": f("TURBO", "ESS", 3.0, "COURROIE", 6, 5200, 3600, "10W40", 4.5, 10000, a="V"),
    "RB20DET": f("TURBO", "ESS", 2.0, "COURROIE", 6, 6400, 3200, "10W40", 4.5, 10000),
    "RB25DET": f("TURBO", "ESS", 2.5, "COURROIE", 6, 6400, 4000, "10W40", 4.5, 10000),
    "RB26DETT": f("TURBO", "ESS", 2.6, "COURROIE", 6, 6800, 4400, "10W40", 4.7, 10000),
    "A12": f("ATM", "ESS", 1.2, "CHAINE", 4, 6000, 3600, "10W40", 3.0, 5000),
    "A14": f("ATM", "ESS", 1.4, "CHAINE", 4, 6000, 3600, "10W40", 3.0, 5000),
    "CA18DE": f("ATM", "ESS", 1.8, "COURROIE", 4, 6400, 5200, "10W40", 3.5, 10000),
    "VQ20DE": f("ATM", "ESS", 2.0, "CHAINE", 6, 6400, 4000, "5W30", 4.5, 15000, a="V"),
    "VQ30DE": f("ATM", "ESS", 3.0, "CHAINE", 6, 6400, 4000, "5W30", 4.5, 15000, a="V"),
    "MA10ET": f("TURBO", "ESS", 1.0, "CHAINE", 4, 6000, 4400, "10W40", 3.0, 5000),
    "VK56DE": f("ATM", "ESS", 5.6, "CHAINE", 8, 5600, 3600, "5W30", 6.5, 10000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Nissan")
L = []
IND = "données indicatives"
NA = "marché nord-américain ; données indicatives"
mg(L, "Fairlady Z", "S30", "1", "1969-10", "1978-12", [("240Z 2.4 L6 151", "L24", 198), ("260Z 2.6 L6 162", "L26", 206, {"debut": "1974-01"}), ("280Z 2.8 L6 172", "L28", 220, {"debut": "1975-01"})],
   portes=3, places=2, reservoir=60, remarques="Vendue sous la marque Datsun (240Z, 260Z, 280Z) ; " + IND)
mg(L, "280ZX", "S130", "1", "1978-09", "1983-08", [("2.8 L6 142", "L28", 210), ("Turbo 2.8 L6 Turbo 182", "L28ET", 275, {"debut": "1981-01"})], portes=3, places=4, reservoir=80, remarques="Datsun 280ZX, dont targa ; " + IND)
mg(L, "300ZX", "Z31", "1", "1983-09", "1989-12", [("3.0 V6 170", "VG30E", 237), ("Turbo 3.0 V6 Turbo 228", "VG30ET", 330)], portes=3, places=4, reservoir=72, remarques="Fairlady Z Z31 ; " + IND)
mg(L, "Skyline", "C10", "1", "1968-08", "1972-09", [("GT-R 2.0 L6 160", "S20", 177)], portes=2, places=4, reservoir=55, remarques="« Hakosuka », Skyline 2000 GT-R (KPGC10) ; " + IND)
mg(L, "Skyline", "R30", "1", "1981-08", "1985-08", [("RS 2.0 150", "FJ20ET", 181), ("RS Turbo 2.0 Turbo 190", "FJ20ET", 225, {"debut": "1983-02"})], portes=2, places=4, reservoir=65, remarques="Skyline RS / RS-X ; " + IND)
mg(L, "Skyline", "R32", "1", "1989-05", "1994-11", [("GTS-t 2.0 L6 Turbo 215", "RB20DET", 265), ("GT-R 2.6 L6 Biturbo 280", "RB26DETT", 353)], portes=2, places=4, reservoir=72,
   remarques="Skyline GT-R R32 « Godzilla » (ATTESA E-TS) ; " + IND)
mg(L, "Skyline", "R33", "1", "1993-08", "1998-12", [("GTS25t 2.5 L6 Turbo 250", "RB25DET", 294), ("GT-R 2.6 L6 Biturbo 280", "RB26DETT", 368, {"debut": "1995-01"})], portes=2, places=4, reservoir=72,
   remarques="GT-R R33 (dont série officielle au Royaume-Uni) ; " + IND)
mg(L, "Skyline", "R34", "1", "1998-05", "2002-08", [("GT-t 2.5 L6 Turbo 280", "RB25DET", 343), ("GT-R 2.6 L6 Biturbo 280", "RB26DETT", 392)], portes=2, places=4, reservoir=65,
   remarques="GT-R R34 (dont V-Spec, M-Spec, Nür), puis Skyline V35 vendue comme Infiniti G ; " + IND)
mg(L, "Sunny", "B110", "1", "1970-01", "1973-12", [("1.2 69", "A12", 95)], portes=2, places=5, reservoir=40, remarques="Datsun 1200 / 120Y ; " + IND)
mg(L, "Sunny", "B310", "1", "1977-11", "1982-12", [("1.4 64", "A14", 104)], portes=4, places=5, reservoir=45, remarques="Datsun Sunny 140Y ; " + IND)
mg(L, "Sunny", "N14", "1", "1990-09", "1995-12", [("1.6 90", "GA16DE", 135), ("GTI-R 2.0 Turbo 220", "SR20DET", 267, {"fin": "1994-12"})], portes=5, places=5, reservoir=50,
   remarques="Sunny GTI-R (homologation Groupe A, Pulsar au Japon) ; " + IND)
mg(L, "Bluebird", "510", "1", "1967-08", "1973-12", [("1.6 96", "L16", 135)], portes=4, places=5, reservoir=46, remarques="Datsun 510 / 1600 (victoire au Safari 1970) ; " + IND)
mg(L, "Bluebird", "T12", "1", "1985-10", "1990-12", [("1.8 Turbo 135", "CA18DE", 191)], portes=5, places=5, reservoir=60, remarques="Bluebird européenne (Sunderland) ; " + IND)
mg(L, "Maxima QX", "A32 / A33", "1", "1995-03", "2003-12", [("2.0 V6 140", "VQ20DE", 178), ("3.0 V6 193", "VQ30DE", 265)], portes=4, places=5, reservoir=70, remarques="Berline européenne ; " + IND)
mg(L, "Serena", "C23", "1", "1992-01", "2001-12", [("1.6 97", "GA16DE", 135), ("2.0 D 75", "CD20", 132)], portes=5, places=8, reservoir=65, remarques="Monospace (Vanette en utilitaire) ; " + IND)
mg(L, "Figaro", "FK10", "1", "1991-02", "1992-12", [("1.0 Turbo 76", "MA10ET", 106)], portes=2, places=4, reservoir=40, remarques="Pike car rétro (20 000 ex., marché japonais) ; " + IND)
mg(L, "Cube", "Z12", "1", "2008-11", "2010-12", [("1.6 110", "HR16DE", 153)], portes=5, places=5, reservoir=50, remarques="Monospace urbain asymétrique ; " + IND)
mg(L, "Titan", "A60 / A61", "1", "2003-11", "2024-12", [("5.6 V8 309", "VK56DE", 515, {"fin": "2015-12"}), ("5.6 V8 395", "VK56DE", 534, {"debut": "2016-01"})], portes=4, places=5, reservoir=106,
   remarques="Grand pick-up ; " + NA)
mg(L, "Armada", "TA60 / Y62", "1", "2003-11", None, [("5.6 V8 309", "VK56DE", 515, {"fin": "2016-06"}), ("5.6 V8 395", "VK56DE", 534, {"debut": "2016-07", "fin": "2024-12"})], portes=5, places=8, reservoir=106,
   remarques="Grand SUV (Patrol Y62 à partir de 2017) ; " + NA)

MOT = Motorisations("Nissan", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Nissan": L}
MOTEURS = MOT.moteurs()
