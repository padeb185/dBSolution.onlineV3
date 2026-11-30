"""Lancia (rallye, complément) : 037 Rally Groupe B, Delta S4 Groupe B et prototype ECV Groupe S. Les versions route d'homologation et la Stratos sont dans lancia.py ; la Fulvia HF et la Delta Integrale Groupe A dans lancia_course.py.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (voitures de rallye non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "R-LANCIA-037-2.0C": f("TURBO", "ESS", 2.0, "COURROIE", 4, 8000, 5000, "10W60", 5.0, 500, a="EN_LIGNE"),
    "R-LANCIA-ECV-1.8TT": f("TURBO", "ESS", 1.8, "COURROIE", 4, 8000, 5500, "10W60", 5.0, 500, a="EN_LIGNE"),
    "R-LANCIA-S4-1.8TC": f("TURBO", "ESS", 1.8, "COURROIE", 4, 8000, 5000, "10W60", 5.0, 500, a="EN_LIGNE"),
}
MOTORISTES = {"R-LANCIA-037-2.0C": "Abarth", "R-LANCIA-ECV-1.8TT": "Abarth", "R-LANCIA-S4-1.8TC": "Abarth"}
mg = SaisieMoteurs(FAMILLES, "Lancia", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "037 Rally", "Groupe B", "1", "1982-04", "1985-12", [("Evo 1 2.0 Volumex 265", "R-LANCIA-037-2.0C", 300, {'fin': '1983-06'}), ("Evo 1 2.0 Volumex 310", "R-LANCIA-037-2.0C", 320, {'debut': '1983-01', 'fin': '1983-12'}), ("Evo 2 2.1 Volumex 325", "R-LANCIA-037-2.0C", 335, {'debut': '1984-01'})], portes=2, places=2, reservoir=70, remarques="Groupe B propulsion à compresseur volumétrique, titre constructeurs 1983 (Röhrl, Alén) face à l'Audi quattro ; " + RALLYE)
mg(L, "Delta S4", "Groupe B", "1", "1985-11", "1986-12", [("1.8 Turbo-Compresseur 480", "R-LANCIA-S4-1.8TC", 490)], portes=3, places=2, reservoir=70, remarques="Moteur central à turbo et compresseur, quatre roues motrices ; victoire au RAC 1985 (Toivonen) ; fin du Groupe B après l'accident de Corse 1986 ; " + RALLYE)
mg(L, "ECV", "Groupe S", "1", "1986-01", "1988-12", [("1.8 Triflux Biturbo 600", "R-LANCIA-ECV-1.8TT", 540)], portes=3, places=2, reservoir=70, remarques="Prototype Groupe S en fibre de carbone (ECV et ECV2), jamais engagé après l'abandon du Groupe S ; " + RALLYE)

MOT = Motorisations("Lancia", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Lancia": L}
MOTEURS = MOT.moteurs()
