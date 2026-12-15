"""Renault (modèles anciens absents de renault.py, renault_classiques.py et renault_ancetres.py) : générations, phases,
motorisations (marché français) et moteurs liés.
Types B à E (1899-1903), KJ, KZ, Monaquatre, Vivaquatre, Vivastella, Viva Grand Sport, Prairie, Domaine / Manoir, Goélette,
Renault 3, Renault 7 (Siete), Trafic (1re génération) et Master (1re génération).
Moteurs Billancourt, Cléon, A-Type, J6R et J8S repris de renault_classiques.py ; moteurs d'avant-guerre et Étendard repris de
renault_ancetres.py ; diesel Sofim repris de talbot.py ; quelques moteurs ajoutés. Puissances en ch. Données indicatives, à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from . import renault_classiques as rc
from . import renault_ancetres as ra
from . import talbot as tb

E_ = "ESS"


def anc(l, n, rpm, nmrpm, q, a="EN_LIGNE"):
    return f("ATM", E_, l, "NC", n, rpm, nmrpm, "SAE30", q, 3000, a=a)


AJOUTS = {
    "RENAULT-DEDION-0.45": anc(0.45, 1, 1800, 1200, 1.0),
    "RENAULT-1.3": anc(1.3, 4, 3200, 1800, 3.0),
    "RENAULT-L6-4.1": anc(4.1, 6, 3400, 1800, 7.0),
    "BILL-0.6": f("ATM", E_, 0.6, "CHAINE", 4, 4700, 2500, "20W50", 2.5, 5000),
    "CLEON-1.0": f("ATM", E_, 1.0, "CHAINE", 4, 5500, 3000, "15W40", 3.0, 7500),
}
FAMILLES = {
    **AJOUTS,
    **{k: rc.FAMILLES[k] for k in ("BILL-0.75", "BILL-0.85", "CLEON-1.3", "CLEON-1.4", "A-TYPE", "F2N", "J6R", "J7T", "J8S")},
    **{k: ra.FAMILLES[k] for k in ("RENAULT-NN-0.95", "RENAULT-2.1", "RENAULT-L6-3.2", "RENAULT-85-2.4", "RENAULT-668-2.0", "RENAULT-ETENDARD-2.1")},
    "SOFIM-2.5D": tb.FAMILLES["SOFIM-2.5D"],
}


def motoriste(fam):
    return "Sofim" if fam == "SOFIM-2.5D" else "Renault"


mg = SaisieMoteurs(FAMILLES, "Renault", motoriste)
L = []
IND = "données indicatives (modèle ancien), à vérifier"


def v(nom, fam, nm, debut=None, fin=None):
    sp = {k: x for k, x in (("debut", debut), ("fin", fin)) if x}
    return (nom, fam, nm, sp) if sp else (nom, fam, nm)


B = dict(portes=4, places=4)

# ---------------------------------------------------------------- avant-guerre
mg(L, "Voiturette Types B à E", "Type B", "1", "1900-01", "1903-12", [v("0.45 4", "RENAULT-DEDION-0.45", 12)], portes=0, places=2, reservoir=12,
   remarques="Types B, C, D et E, monocylindre De Dion-Bouton, prise directe brevetée ; " + IND)
mg(L, "KJ", "KJ", "1", "1922-10", "1924-12", [v("0.95 13", "RENAULT-NN-0.95", 40)], portes=2, places=3, reservoir=25,
   remarques="6 CV, prédécesseur de la NN ; " + IND)
mg(L, "KZ", "KZ", "1", "1923-01", "1931-12", [v("2.1 35", "RENAULT-2.1", 100)], **B, reservoir=50, remarques="10 CV, dont taxis ; " + IND)
mg(L, "Monaquatre", "Monaquatre", "1", "1931-10", "1936-12", [v("1.3 24", "RENAULT-1.3", 60)], **B, reservoir=35, remarques=IND)
mg(L, "Vivaquatre", "Vivaquatre", "1", "1932-01", "1939-12", [v("2.1 35", "RENAULT-2.1", 100)], **B, reservoir=50, remarques="Dont taxis parisiens ; " + IND)
mg(L, "Vivastella", "Vivastella", "1", "1929-01", "1939-12", [v("3.2 L6 55", "RENAULT-L6-3.2", 160)], portes=4, places=5, reservoir=60, remarques=IND)
mg(L, "Viva Grand Sport", "Viva Grand Sport", "1", "1934-09", "1939-12", [v("4.1 L6 85", "RENAULT-L6-4.1", 230)], portes=4, places=5, reservoir=70,
   remarques="Berline, coupé et cabriolet aérodynamiques ; " + IND)

# ---------------------------------------------------------------- après-guerre
mg(L, "Prairie", "R2090", "P", "1950-06", "1955-12", [v("2.4 48", "RENAULT-85-2.4", 140)], portes=5, places=8, reservoir=55,
   remarques="Break tôlé dérivé de la Colorale ; " + IND)
mg(L, "Domaine", "R2101", "1", "1956-01", "1960-12", [v("Étendard 2.1 70", "RENAULT-ETENDARD-2.1", 150)], portes=5, places=8, reservoir=60,
   remarques="Break dérivé de la Frégate, dont Manoir (boîte Transfluide) ; " + IND)
mg(L, "Goélette", "R2060", "1", "1950-01", "1965-12", [v("2.0 50", "RENAULT-668-2.0", 125), v("Étendard 2.1 58", "RENAULT-ETENDARD-2.1", 140, "1956-01")],
   portes=3, places=3, reservoir=60, remarques="Utilitaire 1 t à 1,4 t ; " + IND)
mg(L, "3", "R1121", "1", "1961-08", "1962-12", [v("603 23", "BILL-0.6", 39)], portes=5, places=4, reservoir=26,
   remarques="Version d'entrée de gamme de la Renault 4 ; " + IND)
mg(L, "7", "R1228", "1", "1974-10", "1984-12", [v("1.0 46", "CLEON-1.0", 70), v("1.3 63", "CLEON-1.3", 96)], portes=4, places=5, reservoir=38,
   remarques="Siete, berline tricorps dérivée de la Renault 5, produite en Espagne (FASA) ; " + IND)
mg(L, "Trafic", "T1", "1", "1980-09", "1989-12",
   [v("1.4 48", "CLEON-1.4", 90), v("1.6 65", "A-TYPE", 115), v("2.0 81", "J6R", 155, "1984-01"),
    v("2.1 D 59", "J8S", 125), v("2.5 D 75", "SOFIM-2.5D", 150, "1982-01")], portes=4, places=3, reservoir=75,
   remarques="Fourgon et minibus, 1re génération (TXW / TXX) ; " + IND)
mg(L, "Trafic", "T1", "2", "1989-10", "2000-12",
   [v("1.7 73", "F2N", 130), v("2.0 81", "J6R", 155), v("2.2 102", "J7T", 175, "1992-01"), v("2.1 D 59", "J8S", 125), v("2.5 D 75", "SOFIM-2.5D", 150)],
   portes=4, places=3, reservoir=75, remarques="Restylage 1989 ; " + IND)
mg(L, "Master", "T35", "1", "1980-09", "1997-12",
   [v("2.0 81", "J6R", 155), v("2.1 D 59", "J8S", 125), v("2.5 D 75", "SOFIM-2.5D", 150)], portes=4, places=3, reservoir=80,
   remarques="Fourgon et châssis-cabine, 1re génération ; " + IND)

MOT = Motorisations("Renault", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Renault": L}
MOTEURS = MOT.moteurs()
