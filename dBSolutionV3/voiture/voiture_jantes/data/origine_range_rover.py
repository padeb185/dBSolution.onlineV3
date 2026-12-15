"""
Jantes d'origine — Range Rover (lot 1 : Evoque L538 / L551, Velar L560, Range Rover Sport L320).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / land-rover », modèles Range Rover), une page par
génération : fixation (entraxe, alésage, filetage, écrous) et montes marquées « OEM ».
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/land-rover/"
P = "Range Rover"
F108 = Fixation(5, "108", "63.4", "M14 x 1,5", "ECROUS", 133)
F120 = Fixation(5, "120", "72.6", "M14 x 1,5", "ECROUS", None)

JANTES = [
    G(P, "Range Rover Evoque", "L538", F108, exclure=r"^P250", source=K + "range-rover-evoque/2785/l538-2011-2015/5572",
      remarques="Restylage 2015 : " + K + "range-rover-evoque/2785/l538-2015-2019/5573. P250 (2017) absent de la source.",
      tailles=[
          T("7Jx17 ET45", "225/65 R17 106V"),
          T("7Jx18 ET45", "225/65 R18 102T", variantes=r"^eD4"),
      ]),
    G(P, "Range Rover Evoque", "L551", F108, source=K + "range-rover-evoque/2785/l551-2018-2023/5574", tailles=[
        T("7Jx17 ET45", "235/65 R17 108V", variantes=r"^(D150|D200|P200)"),
        T("8Jx18 ET45", "235/60 R18 107V", variantes=r"^(D200|P200|P250|P300e)"),
        T("8Jx20 ET40", "235/50 ZR20 104W", variantes=r"^P200"),
        T("8Jx20 ET45", "235/50 ZR20 104W", variantes=r"^(P250|P300e)"),
    ]),
    G(P, "Range Rover Velar", "L560", F108, phase="1", libelle="phase 1",
      source=K + "range-rover-velar/2788/l560-2017-2023/5583", tailles=[
          T("7.5Jx18 ET45", "235/65 R18 110V", variantes=r"^(D180|D240)"),
          T("8.5Jx19 ET45", "255/55 ZR19 111W", variantes=r"^(D180|D240|D300|P250|P300)"),
          T("8.5Jx20 ET45", "255/50 ZR20 109W", variantes=r"^(D240|D300|P250|P300|P380)"),
          T("8.5Jx21 ET45", "265/45 ZR21 104W", variantes=r"^(P300|P380|SVAutobiography)"),
      ]),
    G(P, "Range Rover Velar", "L560", F108, phase="2", libelle="phase 2",
      source=K + "range-rover-velar/2788/l560-2017-2023/5583",
      remarques="Versions MHEV / PHEV 2020 relevées sur la même page 2017-2023.", tailles=[
          T("7.5Jx18 ET45", "235/65 R18 110V", variantes=r"^D200"),
          T("8.5Jx19 ET45", "255/55 ZR19 111W"),
          T("8.5Jx20 ET45", "255/50 ZR20 109W"),
          T("8.5Jx21 ET45", "265/45 ZR21 104W", variantes=r"^P400"),
      ]),
    G(P, "Range Rover Sport", "L320", F120, annees=(2005, 2008), source=K + "range-rover-sport/2787/l320-2005-2009/5578",
      tailles=[
          T("7Jx17 ET53", "235/65 R17 108H", variantes=r"^(2\.7|3\.6)"),
          T("8Jx18 ET53", "255/55 R18 109V", variantes=r"^(2\.7|3\.6|4\.4)"),
          T("9Jx19 ET53", "255/50 ZR19 107Y", variantes=r"^(4\.2|4\.4)"),
          T("9.5Jx20 ET53", "275/40 ZR20 106Y", variantes=r"^4\.2"),
      ]),
]

# Lot 2 : Range Rover Sport L320 restylé, L494, L461 ; Range Rover L322 (2002-2005)
F120_140 = Fixation(5, "120", "72.6", "M14 x 1,5", "ECROUS", 140)

JANTES += [
    G(P, "Range Rover Sport", "L320", F120, annees=(2009, None), libelle="phase 2", variantes=r"^(3\.0 SDV6|5\.0)",
      source=K + "range-rover-sport/2787/l320-2009-2013/5579", remarques="3.0 TDV6 211 ch absent de la source.", tailles=[
          T("9Jx19 ET53", "255/50 ZR19 107Y"),
      ]),
    G(P, "Range Rover Sport", "L494", F120_140, source=K + "range-rover-sport/2787/l494-2013-2017/5580",
      remarques="Restylage 2017 : " + K + "range-rover-sport/2787/l494-2017-2022/5581.", tailles=[
          T("7.5Jx19 ET44.5", "235/65 R19 109V", variantes=r"^(2\.0|3\.0|4\.4|5\.0|D300|P400 )"),
          T("8.5Jx20 ET47", "255/55 R20 110V", variantes=r"^(D300|P400)"),
          T("9.5Jx21 ET49", "275/45 ZR21 110Y", variantes=r"^(SVR|4\.4|D300|P400)"),
      ]),
    G(P, "Range Rover Sport", "L461", Fixation(5, "120", "72.6", "M14 x 1,5", "VIS", 150),
      source=K + "range-rover-sport/2787/l461-2022-now/5582", tailles=[
          T("8.5Jx20 ET43.5", "275/55 ZR20 113Y", variantes=r"^(D250|D300)"),
          T("8.5Jx21 ET43.5", "275/50 ZR21 113Y", variantes=r"^(D|P)"),
          T("9.5Jx22 ET42.5", "285/45 ZR22 114Y", variantes=r"^(D250|D350|P)"),
          T("9.5Jx22 ET43.5", "285/45 ZR22 114Y", variantes=r"^D300"),
          T("9.5Jx23 ET42.5", "285/40 ZR23 111Y", variantes=r"^(P530|SV)"),
      ]),
    G(P, "Range Rover", "L322", F120_140, phase="1", libelle="phase 1",
      source=K + "range-rover/2784/l322-2002-2005/5566", tailles=[
          T("7.5Jx18 ET53", "255/60 R18 112H (3.0 Td6 : aussi 235/65 R18 110H)"),
      ]),
]

# Lot 3 : Range Rover L322 restylé, L405, L460
JANTES += [
    G(P, "Range Rover", "L322", F120_140, phase="2", libelle="phase 2", source=K + "range-rover/2784/l322-2005-2009/5567",
      remarques="Versions 2009+ (5.0, 4.4 TDV8) : " + K + "range-rover/2784/l322-2009-2012/5568.", tailles=[
          T("7.5Jx18 ET53", "255/60 R18 112H", variantes=r"^(3\.6|4\.4)"),
          T("8Jx18 ET57", "255/60 R18 112V", variantes=r"^(3\.6|4\.4|5\.0 V8 375)"),
          T("8Jx19 ET57", "255/55 R19 111V", variantes=r"^(4\.2|5\.0)"),
          T("8.5Jx20 ET57", "255/50 ZR20 109Y", variantes=r"^(4\.2|5\.0 V8 SC)"),
      ]),
    G(P, "Range Rover", "L405", Fixation(5, "120", "72.6", "M14 x 1,5", "ECROUS", 133),
      source=K + "range-rover/2784/l405-2012-2017/5569",
      remarques="Restylage 2017 : " + K + "range-rover/2784/l405-2017-2021/5570.", tailles=[
          T("7.5Jx19 ET44.5", "235/65 R19 109V", variantes=r"^(3\.0 TDV6|3\.0 V6 SC|D350)"),
          T("8.5Jx20 ET47", "255/55 ZR20 110W", variantes=r"^(3\.0 SDV6|4\.4|5\.0 V8 SC 525|P400e|D350)"),
          T("9Jx21 ET47", "255/50 ZR21 109W", variantes=r"^5\.0 V8 SC 525"),
          T("9.5Jx21 ET49", "275/45 ZR21 110W", variantes=r"^(5\.0|SVAutobiography|D350)"),
          T("9.5Jx22 ET49", "275/40 ZR22 108Y", variantes=r"^(5\.0 V8 SC 525|D350)"),
      ]),
    G(P, "Range Rover", "L460", Fixation(5, "120", "72.6", "M14 x 1,5", "VIS", 150), exclure=r"^Electric",
      source=K + "range-rover/2784/l460-2021-now/5571", remarques="Electric EV550 absent de la source.", tailles=[
          T("8Jx20 ET39.5", "255/60 ZR20 113Y"),
          T("8.5Jx20 ET43.5", "275/55 ZR20 113Y"),
          T("8.5Jx21 ET43.5", "275/50 ZR21 113Y"),
          T("9.5Jx22 ET42.5", "285/45 ZR22 114Y"),
      ]),
]

# Lot 4 : Range Rover Classic et P38A
JANTES += [
    G(P, "Range Rover", "Classic", Fixation(5, "165.1", "114.3", "M16 x 1,5", "ECROUS", 130),
      source=K + "range-rover/2784/classic-1970-1996/5564",
      remarques="Mêmes montes OEM pour toutes les motorisations listées par la source (200Tdi / 300Tdi : 2.5 diesel).", tailles=[
          T("6Jx16 ET33", "205 SR16"),
          T("7Jx16 ET33", "235/70 SR16"),
      ]),
    G(P, "Range Rover", "P38A", Fixation(5, "120", "70.1", "M14 x 1,5", "ECROUS", 108),
      source=K + "range-rover/2784/p38a-1994-2002/5565", tailles=[
          T("7Jx16 ET57", "235/70 R16 105S", variantes=r"^(2\.5|4\.0)"),
          T("8Jx16 ET57", "255/65 R16 109H"),
          T("8Jx18 ET57", "255/55 R18 105H", variantes=r"^4\.6"),
      ]),
]
