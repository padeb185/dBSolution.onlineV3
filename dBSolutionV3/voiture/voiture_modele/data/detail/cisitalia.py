"""Cisitalia (Piero Dusio, Turin, 1946-1965) : D46, 360 Grand Prix (Porsche) et coupé 202.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-FIAT-1.1": f("ATM", "ESS", 1.1, "NC", 4, 6000, 4500, "20W50", 3.5, 500, a="EN_LIGNE"),
    "F1-PORSCHE-360-1.5C": f("TURBO", "ESS", 1.5, "NC", 12, 10500, 8000, "SAE40", 9.0, 500, a="PLAT"),
}
MOTORISTES = {"F1-FIAT-1.1": "Fiat", "F1-PORSCHE-360-1.5C": "Porsche"}
mg = SaisieMoteurs(FAMILLES, "Cisitalia", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "D46", "D46", "1", "1946-01", "1949-12", [("1.1 L4 Fiat 60", "F1-FIAT-1.1", 72)], portes=0, places=1, reservoir=40, remarques="Monoplace monotype à moteur Fiat (Nuvolari, Taruffi), voiture de course ; " + COURSE)
mg(L, "360 Grand Prix", "Type 360", "1", "1949-01", "1953-12", [("1.5 Flat-12 compresseur 385", "F1-PORSCHE-360-1.5C", 289)], portes=0, places=1, reservoir=150, remarques="Étude Porsche Type 360 à quatre roues motrices, jamais engagée en championnat ; " + F1)
mg(L, "202", "202", "1", "1947-01", "1952-12", [("1.1 L4 Fiat 55", "F1-FIAT-1.1", 66)], portes=2, places=2, reservoir=55, remarques="Coupé Pinin Farina, exposé au MoMA de New York ; homologué route ; données indicatives")

MOT = Motorisations("Cisitalia", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Cisitalia": L}
MOTEURS = MOT.moteurs()
