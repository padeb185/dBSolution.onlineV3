"""
Jantes d'origine — Abarth (Grande Punto / Punto Evo, 500 / 595 / 695, 124 Spider).

Sources :
  • base wheel-size.com consultée via koleso.ee (pages Fiat : Grande Punto 199, Punto Evo 199, 595 et 695 312
    Facelift, 500 312 Facelift, 124 Spider 348) : fixation et couples jante / pneu « OEM » des versions Abarth ;
  • fiche technique Abarth 595 de 2016 (Stellantis Media) : 16" 195/45 sur la 595, 17" 205/40 sur Turismo et
    Competizione ;
  • dossier de presse Abarth 500 « esseesse » (2008) : jantes 7 x 17 ET 35, pneus 205/40 ZR17.
Non repris : modèles anciens (595/695 Nuova 500, 850/1000 TC, 124 et 131 Rally, Ritmo, préparations),
  695 Biposto (pas de source), 500e (pneu 205/40 R18 sans jante) et 600e (pneu 225/40 R20 sans jante).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/fiat/"
P = "Abarth"
FT_595_2016 = "https://www.media.stellantis.com/uploads/em/2016/ABARTH/Schde_tecniche/160607_Abarth_595_Technical-Specs_ENG.pdf"
ESSEESSE_2008 = "https://media.autoblog.it/e/ess/esseesse.pdf"

F_312 = Fixation(4, "98", "58.1", "M12 x 1,25", "VIS", None)
F_199 = Fixation(4, "100", "56.6", "M12 x 1,5", "VIS", None)
F_348 = Fixation(4, "100", "54.1", "M12 x 1,5", "ECROUS", None)

JANTES = [
    # ------------------------------------------------------------------ Grande Punto / Punto Evo
    G(P, "Grande Punto", "199", F_199, phase="1", source=K + "grande-punto/1426/199-2005-2012/2636",
      remarques="Versions Abarth 1.4 T-Jet 114 kW et SS 132 kW de la source.", tailles=[
          T("7Jx17 ET39", "215/45 ZR17 91W", variantes=r"155|esseesse"),
          T("7.5Jx18 ET35", "225/40 ZR18 92Y", variantes=r"esseesse"),
      ]),
    G(P, "Grande Punto", "199", F_199, phase="2", libelle="Punto Evo", source=K + "punto-evo/1404/199-2009-2015/2602",
      remarques="Versions Abarth 121 kW et Abarth SS 132 kW de la source.", tailles=[
          T("7Jx17 ET39", "215/45 ZR17 91W"),
      ]),
    G(P, "Grande Punto", "199", F_199, phase="3", libelle="Punto (2012-2014)",
      source=K + "punto-evo/1404/199-2009-2015/2602",
      remarques="Page source Punto Evo 2009-2015 (versions Abarth 121 et 132 kW).", tailles=[
          T("7Jx17 ET39", "215/45 ZR17 91W"),
      ]),
    # ------------------------------------------------------------------ 500 / 595 / 695 (312)
    G(P, "500 / 595 / 695", "312", F_312, phase="1", source=K + "500/1379/312-2015-now/2552",
      remarques="16\" : version Abarth 118 kW de la page Fiat 500 312 Facelift. 17\" esseesse : dossier de presse "
                "Abarth 2008 (" + ESSEESSE_2008 + "). 595 Turismo / Competizione et 695 : 17\" 205/40 d'après la fiche "
                "technique 595 2016 (" + FT_595_2016 + "), jante 7J x 17 ET38 des pages 595 / 695 — À vérifier "
                "pour la phase 1. 695 Biposto non repris.",
      tailles=[
          T("6.5Jx16 ET35", "195/45 R16 84V", variantes=r"^500C? 1(35|40)$|^595 140$"),
          T("7Jx17 ET35", "205/40 ZR17", variantes=r"esseesse"),
          T("7Jx17 ET38", "205/40 ZR17 84W", variantes=r"^595 (Turismo|Competizione)|^695 (Tributo|Edizione)"),
      ]),
    G(P, "500 / 595 / 695", "312", F_312, phase="2", libelle="phase 2", source=K + "595/1383/312-2016-now/2559",
      remarques="17\" : pages koleso 595 (123 kW) et 695 (" + K + "695/1386/312-2023-now/2563, 132 kW). 16\" de la 595 de "
                "base : fiche technique Abarth 595 2016 (" + FT_595_2016 + "), jante 6.5J x 16 ET35 de la version Abarth "
                "de la page Fiat 500 312 Facelift (" + K + "500/1379/312-2015-now/2552).",
      tailles=[
          T("6.5Jx16 ET35", "195/45 R16 84V", variantes=r"^595 1[46]5$"),
          T("7Jx17 ET38", "205/40 ZR17 84W", variantes=r"^595 (Turismo|Pista|Competizione|Esseesse)|^695"),
      ]),
    # ------------------------------------------------------------------ 124 Spider
    G(P, "124 Spider", "348", F_348, source=K + "124-spider/1414/348-2015-2020/2620",
      remarques="Version Abarth 1.4 MultiAir 125 kW de la page Fiat 124 Spider.", tailles=[
          T("7Jx17 ET45", "205/45 ZR17 84W ; 205/45 R17 84H"),
      ]),
]
