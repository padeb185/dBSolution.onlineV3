"""Maserati (voitures de course) : Tipo 26, 8CTF (Indianapolis 1939-1940), 4CL / 4CLT, A6GCS, 250F (titre de Fangio 1957), 300S, 450S,
Tipo 61 « Birdcage », MC12 GT1 (titres FIA GT 2005-2010), GT2 et Tipo Folgore (Formule E). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f

FAMILLES = {
    "MAS-L8-1.5C": f("TURBO", "ESS", 1.5, "CHAINE", 8, 6000, 4500, "SAE40", 8.0, 500),
    "MAS-L8-3.0C": f("TURBO", "ESS", 3.0, "CHAINE", 8, 6300, 4500, "SAE40", 10.0, 500),
    "MAS-L4-1.5C": f("TURBO", "ESS", 1.5, "CHAINE", 4, 7500, 5500, "SAE40", 7.0, 500),
    "MAS-L6-2.0": f("ATM", "ESS", 2.0, "CHAINE", 6, 7300, 5500, "SAE40", 7.0, 500),
    "MAS-L6-2.5": f("ATM", "ESS", 2.5, "CHAINE", 6, 8000, 6000, "SAE40", 8.0, 500),
    "MAS-L6-3.0": f("ATM", "ESS", 3.0, "CHAINE", 6, 7000, 5500, "SAE40", 8.0, 500),
    "MAS-V8-4.5": f("ATM", "ESS", 4.5, "CHAINE", 8, 7000, 5000, "SAE40", 12.0, 500, a="V"),
    "MAS-L4-2.9": f("ATM", "ESS", 2.9, "CHAINE", 4, 6800, 5000, "SAE40", 8.0, 500),
    "MAS-V12-6.0-MC12": f("ATM", "ESS", 6.0, "CHAINE", 12, 7500, 5500, "10W60", 15.0, 500, a="V"),
    "MAS-NETTUNO-3.0-GT2": f("TURBO", "ESS", 3.0, "CHAINE", 6, 7500, 3500, "5W40", 7.0, 1000, a="V"),
    "MAS-FE-EV": electrique(),
}
mg = SaisieMoteurs(FAMILLES, "Maserati")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Tipo 26", "Tipo 26", "1", "1926-01", "1932-12", [("1.5 L8 Compresseur 120", "MAS-L8-1.5C", 150)], portes=0, places=2, reservoir=100, remarques="Première Maserati (Targa Florio 1926) ; " + COURSE)
mg(L, "8CTF", "8CTF", "1", "1938-01", "1940-12", [("3.0 L8 Compresseur 365", "MAS-L8-3.0C", 400)], portes=0, places=1, reservoir=150, remarques="Victoires aux 500 Miles d'Indianapolis 1939 et 1940 (Wilbur Shaw) ; " + COURSE)
mg(L, "4CL / 4CLT", "4CL", "1", "1939-01", "1950-12", [("1.5 L4 Compresseur 260", "MAS-L4-1.5C", 230)], portes=0, places=1, reservoir=150, remarques="Grand Prix voiturettes puis F1 (4CLT/48 « San Remo ») ; " + F1)
mg(L, "A6GCS", "A6GCS", "1", "1947-01", "1955-12", [("2.0 L6 170", "MAS-L6-2.0", 200)], portes=0, places=2, reservoir=100, remarques="Barquette sport 2 litres ; " + COURSE)
mg(L, "250F", "250F", "1", "1954-01", "1958-12", [("2.5 L6 270", "MAS-L6-2.5", 270)], portes=0, places=1, reservoir=200, remarques="Titre de Juan Manuel Fangio 1957 ; " + F1)
mg(L, "300S", "300S", "1", "1955-01", "1958-12", [("3.0 L6 260", "MAS-L6-3.0", 300)], portes=0, places=2, reservoir=150, remarques="Sport-prototype ; " + COURSE)
mg(L, "450S", "450S", "1", "1956-01", "1958-12", [("4.5 V8 400", "MAS-V8-4.5", 500)], portes=0, places=2, reservoir=150, remarques="Sebring 1957, vice-titre mondial des marques ; " + COURSE)
mg(L, "Tipo 61 Birdcage", "Tipo 61", "1", "1959-01", "1961-12", [("2.9 L4 250", "MAS-L4-2.9", 290)], portes=0, places=2, reservoir=120, remarques="Châssis treillis « cage à oiseaux », Nürburgring 1000 km 1960-1961 ; " + COURSE)
mg(L, "MC12 GT1", "MC12", "C", "2004-01", "2010-12", [("6.0 V12 600", "MAS-V12-6.0-MC12", 650)], portes=2, places=1, reservoir=120, remarques="Titres FIA GT (2005-2010), Spa 24 h (2005-2008) ; " + COURSE)
mg(L, "GT2", "MC20", "C", "2023-01", None, [("3.0 V6 Biturbo 630", "MAS-NETTUNO-3.0-GT2", 730)], portes=2, places=1, reservoir=110, remarques="GT2 (Fanatec GT2 European Series), dont GT2 Stradale de route ; " + COURSE)
mg(L, "Tipo Folgore", "Formule E", "1", "2023-01", "2025-12", [("Électrique 476", "MAS-FE-EV", 400, {"batterie": 51})], portes=0, places=1, reservoir=0, batterie=51,
   remarques="Maserati MSG Racing (Gen3), monoplace de Formule E, non homologuée route ; données indicatives")

MOT = Motorisations("Maserati", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Maserati": L}
MOTEURS = MOT.moteurs()
