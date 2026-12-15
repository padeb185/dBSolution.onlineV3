"""
Jantes d'origine — Lamborghini (Murciélago, Gallardo, Huracán, Urus).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / lamborghini »), une page par génération : fixation
(entraxe, alésage, filetage, vis) et montes avant / arrière marquées « OEM ». Couple absent de la source.
Non repris : Aventador (fixations différentes à l'avant, 5x112, et à l'arrière, 5x120, non représentables par une seule
fixation) ; Revuelto (largeur et déport de jante absents de la source) ; Diablo, Countach, modèles anciens et séries
limitées (pages non consultées) ; Urus SE.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/lamborghini/"
P = "Lamborghini"
F5_112 = Fixation(5, "112", "57.1", "M14 x 1,5", "VIS", None)

JANTES = [
    G(P, "Murciélago", "Murciélago", Fixation(5, "120.65", "72.6", "M14 x 1,5", "VIS", None), source=K + "murcielago/2755/2001-2006/5518",
      remarques="Monte identique sur la page du restylage 2006 (2006-2010/5519).", tailles=[
          T("8.5Jx18 ET58", "245/35 ZR18 88Y", jante_ar="13Jx18 ET15", pneu_ar="335/30 ZR18 102Y"),
      ]),
    G(P, "Gallardo", "Gallardo", F5_112, source=K + "gallardo/2753/2003-2008/5514",
      remarques="Monte identique sur la page du restylage 2008 (2008-2014/5515).", tailles=[
          T("8.5Jx19 ET42", "235/35 ZR19 91Y", jante_ar="11Jx19 ET55", pneu_ar="295/30 ZR19 100Y"),
      ]),
    G(P, "Huracán", "LB724", F5_112, phase="1", libelle="phase 1", source=K + "huracan/2754/2014-2019/5516",
      remarques="Alésage arrière 66.5 mm selon la source.", tailles=[
          T("8.5Jx19 ET42", "245/35 ZR19 93W", jante_ar="11Jx19 ET40", pneu_ar="305/35 ZR19 102W"),
          T("8.5Jx20 ET42", "245/30 ZR20 90Y", jante_ar="11Jx20 ET40", pneu_ar="305/30 ZR20 103Y", variantes=r"(610|640)$"),
      ]),
    G(P, "Huracán", "LB724", F5_112, phase="2", libelle="phase 2", source=K + "huracan/2754/2019-now/5517",
      remarques="Alésage arrière 66.5 mm selon la source. STO, Tecnica et Sterrato absents de la page source.", tailles=[
          T("8.5Jx19 ET42", "245/35 ZR19 93W", jante_ar="11Jx19 ET40", pneu_ar="305/35 ZR19 102W", variantes=r"^EVO"),
          T("8.5Jx20 ET42", "245/30 ZR20 90Y", jante_ar="11Jx20 ET40", pneu_ar="305/30 ZR20 103Y", variantes=r"^EVO 5\.2 V10 640"),
      ]),
    G(P, "Urus", "Urus", Fixation(5, "130", "71.5", "M14 x 1,5", "VIS", None), phase="1", libelle="phase 1",
      source=K + "urus/2758/2018-now/5522", tailles=[
          T("9.5Jx21 ET28", "285/45 ZR21 113Y", jante_ar="10.5Jx21 ET18", pneu_ar="315/40 ZR21 115Y"),
      ]),
    G(P, "Urus", "Urus", Fixation(5, "130", "71.5", "M14 x 1,5", "VIS", None), phase="2", libelle="phase 2",
      source=K + "urus/2758/2018-now/5522", tailles=[
          T("9.5Jx21 ET28", "285/45 ZR21 113Y", jante_ar="10.5Jx21 ET18", pneu_ar="315/40 ZR21 115Y", variantes=r"^S "),
          T("10Jx22 ET20", "285/40 ZR22 110Y", jante_ar="11.5Jx22 ET14", pneu_ar="325/35 ZR22 114Y", variantes=r"^Performante"),
      ]),
]
