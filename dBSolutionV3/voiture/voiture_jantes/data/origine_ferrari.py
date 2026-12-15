"""
Jantes d'origine — Ferrari (lot 1 : 458, 488, F8, California).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / ferrari »), une page par modèle / génération :
fixation (entraxe, alésage, filetage, vis) et montes avant / arrière marquées « OEM ».
Les versions de course et les modèles anciens sans données OEM ne sont pas repris.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/ferrari/"
P = "Ferrari"
F5 = Fixation(5, "114.3", "67.1", "M14 x 1,5", "VIS", None)
F5_120 = Fixation(5, "114.3", "67.1", "M14 x 1,5", "VIS", 120)

JANTES = [
    G(P, "458", "F142", F5, variantes=r"^(Italia|Spider)", source=K + "458-italia/1346/2009-2015/2517",
      remarques="Données de la 458 Italia ; Spider : même monte (À vérifier).", tailles=[
          T("8.5Jx20 ET46", "235/35 ZR20 92Y", jante_ar="10.5Jx20 ET58", pneu_ar="295/35 ZR20 101Y"),
      ]),
    G(P, "488", "F142M", F5, variantes=r"^(GTB|Spider) ", source=K + "488-gtb/1350/2015-2020/2521",
      remarques="Données de la 488 GTB ; Spider : même monte (À vérifier). Pneus alternatifs OEM : 245/35 ZR20 95Y av., "
                "305/30 ZR20 103Y ar.", tailles=[
          T("9Jx20 ET44", "235/35 ZR20 92W", jante_ar="11Jx20 ET38", pneu_ar="285/35 ZR20 104W"),
      ]),
    G(P, "F8", "F142MFL", F5_120, source=K + "f8-tributo/1373/2019-2022/2544",
      remarques="Données de la F8 Tributo ; Spider : même monte (À vérifier).", tailles=[
          T("9Jx20 ET44.7", "245/35 R20", jante_ar="11Jx20 ET38.5", pneu_ar="305/30 R20"),
      ]),
    G(P, "California", "F149", F5, source=K + "california/1361/2008-2014/2532", tailles=[
        T("8Jx19 ET44", "245/40 ZR19 94Y", jante_ar="10Jx19 ET52", pneu_ar="285/40 ZR19 103Y"),
    ]),
]

# ---------------------------------------------------------------------- lot 2
JANTES += [
    G(P, "SF90", "F173", F5, source=K + "sf90-stradale/1336/2019-now/2506",
      remarques="Données de la SF90 Stradale ; Spider : même monte (À vérifier).", tailles=[
          T("9.5Jx20 ET43.3", "255/35 R20", jante_ar="11.5Jx20 ET35.9", pneu_ar="315/30 R20"),
      ]),
    G(P, "296", "F171", F5, variantes=r"^(GTB|GTS) ", source=K + "296-gtb/1324/2022-now/2494",
      remarques="Données de la 296 GTB ; GTS : même monte (À vérifier).", tailles=[
          T("9Jx20 ET44.7", "245/35 ZR20 91Y", jante_ar="11Jx20 ET38.5", pneu_ar="305/35 ZR20 104Y"),
      ]),
    G(P, "812", "F152M", F5, variantes=r"^(Superfast|GTS) ", source=K + "812-superfast/1327/2017-2023/2497",
      remarques="Données de la 812 Superfast ; GTS : même monte (À vérifier).", tailles=[
          T("10Jx20 ET48", "275/35 ZR20 102Y", jante_ar="11.5Jx20 ET57", pneu_ar="315/35 ZR20 110Y"),
      ]),
    G(P, "F12", "F152", F5, variantes=r"^F12berlinetta", source=K + "f12-berlinetta/1364/2012-2017/2535", tailles=[
        T("9.5Jx20 ET48.4", "255/35 ZR20 97Y", jante_ar="11.5Jx20 ET71.6", pneu_ar="315/35 ZR20 110Y"),
    ]),
    G(P, "FF", "F151", F5, source=K + "ff/1374/2011-2017/2545", tailles=[
        T("8.5Jx20 ET46.5", "245/35 ZR20 95Y", jante_ar="10.5Jx20 ET53.4", pneu_ar="295/35 ZR20 105Y"),
    ]),
    G(P, "GTC4Lusso", "F151M", F5, source=K + "gtc4lusso/1375/2016-2020/2546",
      remarques="Même monte pour le V12 et le V8 T selon la source.", tailles=[
          T("8.5Jx20 ET46", "245/35 ZR20 95Y", jante_ar="10.5Jx20 ET44", pneu_ar="295/35 ZR20 105Y"),
      ]),
    G(P, "599", "F141", F5, variantes=r"^GTB Fiorano", source=K + "599-gtb-fiorano/1359/2006-2012/2530", tailles=[
        T("8Jx19 ET43.5", "245/40 ZR19 98Y", jante_ar="11Jx20 ET63.8", pneu_ar="305/35 ZR20 104Y"),
    ]),
    G(P, "612 Scaglietti", "F137", F5, source=K + "612-scaglietti/1360/2004-2011/2531", tailles=[
        T("8Jx18 ET43", "245/45 R18 101Z", jante_ar="10Jx19 ET51", pneu_ar="285/40 R19 103Z"),
    ]),
    G(P, "360", "F131", Fixation(5, "108", "67.1", "M14 x 1,5", "VIS", None), variantes=r"^(Modena|Spider) ",
      source=K + "360-modena/1343/1999-2005/2513",
      remarques="Données de la 360 Modena ; Spider : même monte (À vérifier).", tailles=[
          T("7.5Jx18 ET28", "215/45 R18 89Z", jante_ar="10Jx18 ET30", pneu_ar="275/40 R18 99Z"),
      ]),
]

# ---------------------------------------------------------------------- lot 3
F5_108 = Fixation(5, "108", "67.1", "M14 x 1,5", "VIS", None)
JANTES += [
    G(P, "California", "F149M", F5, source=K + "california-t/1362/2014-2017/2533", tailles=[
        T("8Jx19 ET44", "245/40 ZR19 94Y", jante_ar="10Jx19 ET52", pneu_ar="285/40 ZR19 103Y"),
    ]),
    G(P, "F430", "F131 EVO", F5_108, variantes=r"^(F430|Spider) ", source=K + "f430/1369/2004-2009/2540",
      remarques="Données de la F430 ; Spider : même monte (À vérifier).", tailles=[
          T("7.5Jx19 ET31", "225/35 R19 84Z", jante_ar="10Jx19 ET39", pneu_ar="285/35 R19 99Z"),
      ]),
    G(P, "550", "F133", F5_108, variantes=r"^Maranello", source=K + "550-maranello/1356/1996-2002/2527", tailles=[
        T("8.5Jx18 ET42", "255/40 R18 99Z", jante_ar="10.5Jx18 ET30", pneu_ar="295/35 R18 99Z"),
    ]),
    G(P, "575M", "F133", F5_108, variantes=r"^575M Maranello", source=K + "575m-maranello/1357/2002-2006/2528", tailles=[
        T("8Jx19 ET42", "225/35 R19 89Z", jante_ar="10Jx19 ET30", pneu_ar="285/35 R19 99Z"),
    ]),
    G(P, "456", "F116", F5_108, variantes=r"^456 GT", source=K + "456/1345/456-1993-1997/2515",
      remarques="456M GT : " + K + "456/1345/456m-1998-2004/2516.", tailles=[
          T("8.5Jx17 ET50", "255/45 ZR17 98Y", jante_ar="10Jx17 ET25", pneu_ar="285/40 R17"),
      ]),
]

# ---------------------------------------------------------------------- lot 4
JANTES += [
    G(P, "456", "F116", F5_108, variantes=r"^456M", source=K + "456/1345/456m-1998-2004/2516", tailles=[
        T("8.5Jx17 ET50", "255/45 ZR17 98Y", jante_ar="10Jx17 ET25", pneu_ar="285/40 R17"),
    ]),
    G(P, "458", "F142", F5, variantes=r"^Speciale", source=K + "458-speciale/1347/2013-2016/2518",
      remarques="Données de la 458 Speciale ; Speciale A : même monte (À vérifier).", tailles=[
          T("9Jx20 ET46", "245/35 ZR20 91Y", jante_ar="11Jx20 ET58", pneu_ar="305/30 ZR20 103Y"),
      ]),
    G(P, "488", "F142M", F5, variantes=r"^Pista", source=K + "488-pista/1351/2018-2020/2522",
      remarques="Données de la 488 Pista ; Pista Spider : même monte (À vérifier).", tailles=[
          T("9Jx20 ET44", "245/35 ZR20 95Y", jante_ar="11Jx20 ET38", pneu_ar="305/30 ZR20 103Y"),
      ]),
    G(P, "F355", "F129", F5_108, source=K + "f355-berlinetta/1366/1994-1999/2537",
      remarques="Données de la F355 Berlinetta ; GTS et Spider : même monte (À vérifier).", tailles=[
          T("7.5Jx18 ET46", "225/40 R18 88Z", jante_ar="10Jx18 ET77", pneu_ar="265/40 R18 99Z"),
      ]),
    G(P, "Testarossa", "F110", F5_108, variantes=r"^512 TR", source=K + "512-tr/1354/1992-1994/2525", tailles=[
        T("8Jx18 ET36", "235/40 R18", jante_ar="10.5Jx18 ET60", pneu_ar="295/35 R18"),
    ]),
]
