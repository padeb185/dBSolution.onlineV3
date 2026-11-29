"""Lotus (complément) : Seven (1957-1973, reprise par Caterham), Eleven (1956-1958), Elite Type 14, Eclat et Excel (1975-1992), 340R (2000),
Europa S (2006-2010), 2-Eleven (2007-2011) et Exige Cup. Moteurs repris de lotus.py et ford.py (mêmes familles) ; Coventry Climax et Toyota ajoutés.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .lotus import FAMILLES as FAMILLES_LOTUS

FAMILLES = {
    **{k: FAMILLES_LOTUS[k] for k in ("LOTUS-TC-1.6", "LOTUS-907-2.0", "LOTUS-912-2.2", "LOTUS-920-2.0T", "2ZZ-GE-SC", "CLIMAX-FWE-1.2")},
    "LOTUS-KENT-1.6": f("ATM", "ESS", 1.6, "CHAINE", 4, 6000, 4000, "20W50", 3.8, 5000),
    "CLIMAX-FWA-1.1": f("ATM", "ESS", 1.1, "CHAINE", 4, 7000, 5000, "20W50", 4.0, 3000),
    "ROVER-K-1.8-340R": f("ATM", "ESS", 1.8, "COURROIE", 4, 7800, 5000, "10W40", 4.5, 10000),
}
mg = SaisieMoteurs(FAMILLES, "Lotus", lambda fam: "Coventry Climax" if fam.startswith("CLIMAX") else ("Toyota" if fam.startswith("2ZZ") else ("Rover" if fam.startswith("ROVER") else ("Ford" if "KENT" in fam else "Lotus"))))
L = []
IND = "données indicatives"
mg(L, "Seven", "Series 1-4", "1", "1957-10", "1973-12", [("1.1 Climax 75", "CLIMAX-FWA-1.1", 100, {"fin": "1960-12"}), ("1.6 Kent 84", "LOTUS-KENT-1.6", 130, {"debut": "1968-01"}),
   ("Twin Cam SS 1.6 126", "LOTUS-TC-1.6", 153, {"debut": "1968-01"})], portes=0, places=2, reservoir=36, remarques="Séries 1 à 4, puis production reprise par Caterham (1973) ; " + IND)
mg(L, "Eleven", "Eleven", "1", "1956-01", "1958-12", [("1.1 Climax 75", "CLIMAX-FWA-1.1", 100)], portes=0, places=2, reservoir=40, remarques="Barquette route et course (victoires de classe au Mans) ; " + IND)
mg(L, "Elite Type 14", "Type 14", "1", "1957-10", "1963-12", [("1.2 Climax 76", "CLIMAX-FWE-1.2", 102)], portes=2, places=2, reservoir=31, remarques="Première monocoque en polyester ; " + IND)
mg(L, "Eclat / Excel", "Type 76 / 89", "1", "1975-10", "1992-12", [("2.0 160", "LOTUS-907-2.0", 190, {"fin": "1980-12"}), ("2.2 162", "LOTUS-912-2.2", 217, {"debut": "1981-01"})],
   portes=2, places=4, reservoir=68, remarques="Coupé 2+2 (Eclat puis Excel) ; " + IND)
mg(L, "340R", "340R", "1", "2000-01", "2001-12", [("1.8 177", "ROVER-K-1.8-340R", 172)], portes=0, places=2, reservoir=36, remarques="Série limitée (340 ex.) sans portes ni pare-brise ; " + IND)
mg(L, "Europa S", "Type 121", "1", "2006-01", "2010-12", [("2.0 Turbo 200", "LOTUS-920-2.0T", 272)], portes=2, places=2, reservoir=43, remarques="Coupé GT sur base Elise ; " + IND)
mg(L, "2-Eleven", "2-Eleven", "1", "2007-01", "2011-12", [("1.8 Compresseur 255", "2ZZ-GE-SC", 242)], portes=0, places=2, reservoir=40, remarques="Barquette de piste (version homologuée route en option) ; " + IND)

MOT = Motorisations("Lotus", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Lotus": L}
MOTEURS = MOT.moteurs()
