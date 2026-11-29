"""Bugatti (voitures de course) : générations, phases, motorisations et moteurs liés.
Type 51 (Grand Prix), Type 59, Type 57 G « Tank » (Le Mans 1937 et 1939), Type 251 (F1 1956) et EB110 LM / SS (Le Mans 1994).
Le Type 35 et la Bolide sont dans bugatti.py. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .bugatti import FAMILLES as FAMILLES_BUG

FAMILLES = {
    "Bugatti-2.3-I8C": FAMILLES_BUG["Bugatti-2.3-I8C"], "Bugatti-3.3-I8C": FAMILLES_BUG["Bugatti-3.3-I8C"], "Bugatti-3.3-I8": FAMILLES_BUG["Bugatti-3.3-I8"],
    "BUGATTI-L8-2.5-F1": f("ATM", "ESS", 2.5, "CHAINE", 8, 8000, 6500, "SAE40", 9.0, 500),
    "EB110-3.5-V12-LM": f("TURBO", "ESS", 3.5, "CHAINE", 12, 8500, 4500, "10W60", 12.0, 500, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Bugatti")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Type 51", "Type 51", "1", "1931-01", "1935-12", [("2.3 L8 Compresseur 180", "Bugatti-2.3-I8C", 230)], portes=0, places=2, reservoir=100,
   remarques="Grand Prix à double arbre à cames, successeur du Type 35 B ; " + COURSE)
mg(L, "Type 59", "Type 59", "1", "1933-01", "1936-12", [("3.3 L8 Compresseur 250", "Bugatti-3.3-I8C", 360)], portes=0, places=2, reservoir=120, remarques="Grand Prix (roues à rayons à piano) ; " + COURSE)
mg(L, "Type 57 G Tank", "Type 57 G", "1", "1936-01", "1939-12", [("3.3 L8 170", "Bugatti-3.3-I8", 260, {"fin": "1937-12"}), ("57 C 3.3 L8 Compresseur 200", "Bugatti-3.3-I8C", 300, {"debut": "1939-01"})],
   portes=2, places=2, reservoir=120, remarques="Carrosserie enveloppante, victoires au Mans 1937 et 1939 ; " + COURSE)
mg(L, "Type 251", "Type 251", "1", "1955-01", "1956-12", [("2.5 L8 230", "BUGATTI-L8-2.5-F1", 250)], portes=0, places=1, reservoir=130,
   remarques="Monoplace F1 à moteur central transversal (GP de France 1956) ; " + F1)
mg(L, "EB110 LM", "EB110", "C", "1994-01", "1996-12", [("3.5 V12 Quadriturbo 600", "EB110-3.5-V12-LM", 640)], portes=2, places=1, reservoir=120,
   remarques="EB110 LM (Le Mans 1994) et SS Sport Compétition (IMSA, 1995-1996) ; " + COURSE)

MOT = Motorisations("Bugatti", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Bugatti": L}
MOTEURS = MOT.moteurs()
