"""Ford USA (voitures de course et séries spéciales) : générations, phases, motorisations et moteurs liés.
Torino Talladega (homologation aérodynamique NASCAR 1969), Mustang Boss 302 Trans-Am (titre 1970), voitures NASCAR Cup Series (Galaxie, Torino,
Thunderbird, Taurus, Fusion, Mustang) et Mustang Cobra Jet (dragster de série). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "FORD-428-7.0": f("ATM", "ESS", 7.0, "NC", 8, 5200, 3400, "10W40", 5.7, 5000, a="V"),
    "FORD-BOSS302-5.0-TA": f("ATM", "ESS", 5.0, "NC", 8, 7500, 5500, "20W50", 7.0, 500, a="V"),
    "FORD-NASCAR-5.86": f("ATM", "ESS", 5.86, "NC", 8, 9000, 7000, "10W40", 8.0, 500, a="V"),
    "FORD-CJ-5.2SC": f("TURBO", "ESS", 5.2, "CHAINE", 8, 7500, 5000, "5W50", 9.0, 500, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Ford")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Torino Talladega", "1969", "T", "1969-01", "1969-12", [("7.0 V8 340", "FORD-428-7.0", 597)], portes=2, places=5, reservoir=76,
   remarques="Homologation aérodynamique NASCAR (754 ex.), homologuée route ; marché nord-américain ; données indicatives")
mg(L, "Mustang Boss 302 Trans-Am", "1969", "C", "1969-01", "1970-12", [("5.0 V8 470", "FORD-BOSS302-5.0-TA", 440)], portes=2, places=1, reservoir=120, remarques="Titre Trans-Am 1970 (Parnelli Jones) ; " + COURSE)
mg(L, "NASCAR Cup", "Cup", "1", "1955-01", None, [("5.86 V8 750", "FORD-NASCAR-5.86", 700)], portes=2, places=1, reservoir=68,
   remarques="Voitures de Cup Series (Galaxie, Torino, Thunderbird, Taurus, Fusion, Mustang « Next Gen ») ; " + COURSE)
mg(L, "Mustang Cobra Jet", "S197 / S550", "D", "2008-01", None, [("5.2 V8 Compresseur 800", "FORD-CJ-5.2SC", 900)], portes=2, places=1, reservoir=60,
   remarques="Dragster de série NHRA (séries de 50 à 68 ex.), non homologuée route ; dont Cobra Jet 1400 électrique (non saisie) ; données indicatives")

MOT = Motorisations("Ford", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Ford USA": L}
MOTEURS = MOT.moteurs()
