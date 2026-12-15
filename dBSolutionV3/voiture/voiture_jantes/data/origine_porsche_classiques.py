"""
Jantes d'origine — Porsche, compléments : 356 C, 911 « F » (901), 912, 914/6, 924 / 924 Carrera GT, 968, 959,
Carrera GT, Cayenne Electric (PPE).

Sources (documents constructeur) :
- Certificats Porsche « Approved Tires, Wheels and Spacers » publiés à la NHTSA : 911 / 912 / 930 1965-1989
  (MC-10199881), 914/6 (MC-10199880), 924 (MC-10199879), 968 (MC-10199868), Carrera GT (MC-10203066 / MC-11009879) :
  tailles de jante, déport (RO) et couple de serrage (130 Nm pour les modèles anciens).
- 356 C : jante Porsche 901.361.013.03 « 4 1/2 J x 15 H2 ET 42 » (catalogue de pièces) ; même jante et même pneu
  (165 R15) que la 911 1965-1967 du certificat MC-10199881.
- 959 : jantes Porsche 959.361.033 (8J x 17) et 959.361.035 (9J x 17), pneus 235/45 VR17 et 255/40 VR17 ; déport non
  publié ; fixation par écrou central.
- Cayenne Electric / Turbo Electric : fiches techniques Porsche MY 2026 (newsroom) : 9J x 20 ET14 / 11.5J x 20 ET39 et
  9.5J x 21 ET16 / 11.5J x 21 ET39.
Remarques :
- 911 1969-1973 : le certificat autorise pour toutes les versions la monte 6J x 15 RO 36 (185/70 R15) ; reprise pour
  les E / S ; T en 5.5J x 15 RO 42 (165 R15). Carrera RS 2.7 : 6J x 15 RO 36 avant / 7J x 15 RO 23,3 arrière.
- 924 de base : 6J x 14 RO 20 (185/70 HR14) en 4x108 ; 924 Carrera GT : 7J x 15 RO 23,3 (215/60 R15) en 5x130.
Non repris : 356 Pré-A / A / B et Speedster / Roadster / Convertible D (fixation 5x205, aucune source constructeur
consultée), 550, 912 E, 914/4 (absente du certificat), 924 Turbo (monte et fixation variables selon l'année) et 924 S (aucune source constructeur),
Cayenne S Electric (jantes 20" S Aero sans dimensions publiées), 911 GT1 et tous les modèles de course (jantes de compétition).
"""
from ._outils import Fixation, G, T

P = "Porsche"
NH = "https://static.nhtsa.gov/odi/tsbs/"
C911 = NH + "2021/MC-10199881-0001.pdf"
F_ANC = Fixation(5, "130", "71.6", "M14 x 1,5", "ECROUS", 130)
F_968 = Fixation(5, "130", "71.6", "M14 x 1,5", "VIS", 130)
CENTRAL = Fixation(1, "", "", "", "ECROU_CENTRAL", None)

JANTES = [
    # ------------------------------------------------------------------ 356 C, 911 F, 912, 914/6
    G(P, "356", "356 C", F_ANC, source="https://www.eurospares.co.uk/Porsche/356/1960_(356B_356C)/PartDiagrams/601-005/WHEELS",
      remarques="Jante Porsche 901.361.013.03 ; pneu 165 R15 selon le certificat 911 / 912 (même jante).", tailles=[
          T("4.5Jx15 ET42", "165 R15"),
      ]),
    G(P, "911", "901", F_ANC, phase="1", source=C911, remarques="Certificat : 4.5J ou 5.5J x 15 RO 42 avec 165 VR15.", tailles=[
        T("4.5Jx15 ET42", "165 VR15"),
    ]),
    G(P, "911", "901", F_ANC, annees=(1969, None), exclure=r"Carrera RS", source=C911, tailles=[
        T("5.5Jx15 ET42", "165 VR15", variantes=r"^911 T"),
        T("6Jx15 ET36", "185/70 VR15", variantes=r"^911 [ES]"),
    ]),
    G(P, "911", "901", F_ANC, phase="3", variantes=r"Carrera RS", source=C911, tailles=[
        T("6Jx15 ET36", "185/70 VR15", jante_ar="7Jx15 ET23.3", pneu_ar="215/60 VR15"),
    ]),
    G(P, "912", "912", F_ANC, source=C911, tailles=[T("4.5Jx15 ET42", "165 VR15")]),
    G(P, "914", "914", F_ANC, variantes=r"^914/6", source=NH + "2021/MC-10199880-0001.pdf", tailles=[
        T("5.5Jx15 ET42", "165 VR15"),
    ]),
    # ------------------------------------------------------------------ 924, 968
    G(P, "924", "924", Fixation(4, "108", "57.1", "M14 x 1,5", "VIS", 130), variantes=r"^924 2\.0",
      source=NH + "2021/MC-10199879-0001.pdf", tailles=[T("6Jx14 ET20", "185/70 HR14")]),
    G(P, "924", "924", F_ANC, variantes=r"Carrera GT", source=NH + "2021/MC-10199879-0001.pdf", tailles=[
        T("7Jx15 ET23.3", "215/60 VR15"),
    ]),
    G(P, "968", "968", F_968, exclure=r"Club Sport", source=NH + "2021/MC-10199868-0001.pdf", tailles=[
        T("7Jx16 ET55", "205/55 ZR16", jante_ar="8Jx16 ET52", pneu_ar="225/50 ZR16"),
    ]),
    G(P, "968", "968", F_968, variantes=r"Club Sport", source=NH + "2021/MC-10199868-0001.pdf", tailles=[
        T("7.5Jx17 ET65", "225/45 ZR17", jante_ar="9Jx17 ET55", pneu_ar="255/40 ZR17"),
    ]),
    # ------------------------------------------------------------------ 959, Carrera GT
    G(P, "959", "959", CENTRAL, phase="1",
      source="https://eurospares.co.uk/Porsche/959/959_(1987)/PartDiagrams/601-000/WHEELS_-_TYRE_-_TIRE_PRESSURE_CONTROL_SYSTEM",
      remarques="Jantes magnésium à rayons creux, déport non publié.", tailles=[
          T("8Jx17", "235/45 VR17", jante_ar="9Jx17", pneu_ar="255/40 VR17"),
      ]),
    G(P, "Carrera GT", "980", CENTRAL, source=NH + "2024/MC-11009879-0001.pdf", tailles=[
        T("9.5Jx19 ET6", "265/35 ZR19 94Y", jante_ar="12.5Jx20 ET30", pneu_ar="335/30 ZR20 104Y"),
    ]),
    # ------------------------------------------------------------------ Cayenne Electric
    G(P, "Cayenne", "PPE", Fixation(5, "130", "71.6", "M14 x 1,5", "VIS", None), variantes=r"^Cayenne Electric",
      source="https://newsroom.porsche.com/dam/jcr:074bd34d-1087-4360-9031-89e9e054858b/cayenne-electric-td-en.pdf",
      remarques="Fixation reprise des Cayenne thermiques (non indiquée dans la fiche technique).", tailles=[
          T("9Jx20 ET14", "255/55 R20", jante_ar="11.5Jx20 ET39", pneu_ar="305/45 R20"),
      ]),
    G(P, "Cayenne", "PPE", Fixation(5, "130", "71.6", "M14 x 1,5", "VIS", None), variantes=r"^Cayenne Turbo Electric",
      source="https://newsroom.porsche.com/dam/jcr:31c63413-bec4-46dd-b69c-1f78199b6b81/cayenne-turbo-electric-td-en.pdf.PDF",
      remarques="Fixation reprise des Cayenne thermiques (non indiquée dans la fiche technique).", tailles=[
          T("9.5Jx21 ET16", "275/45 R21", jante_ar="11.5Jx21 ET39", pneu_ar="315/40 R21"),
      ]),
]
