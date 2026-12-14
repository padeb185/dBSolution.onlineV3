"""
Jantes d'origine — Ford USA, lot 2 : F-150 (PN96 à P702), F-150 Lightning, Expedition (UN93 à U553), Excursion, Flex.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / ford »), pages du marché nord-américain
(« USA+ »). Fixation et montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
Versions HD (fixation 7x150) non reprises : CarsCosts ne les distingue pas.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/ford/"
F = "Ford USA"
F1, EX = K + "f-150/1474/", K + "expedition/1471/"
UNF = '1/2" - 20 UNF'


def c6(filetage="M14 x 1,5", couple=204):
    return Fixation(6, "135", "87.1", filetage, "ECROUS", couple)


def c5(filetage, couple=204):
    return Fixation(5, "135", "87.1", filetage, "ECROUS", couple)


PNEUS_17 = "245/70 R17 110T ; 265/70 R17 115T"

JANTES = [
    # ------------------------------------------------------------------ F-150
    G(F, "F-150", "PN96", c5("M12 x 1,75"), variantes=r"4\.2 V6 208|5\.4 V8 238", source=F1 + "pn-96-1997-2004/2758",
      remarques="4.6 V8 : la source donne deux filetages (M12 x 1,75 et M14 x 2,0), non repris.", tailles=[
          T("7Jx16 ET14", "235/70 R16 ; 255/70 R16", kw=(153, 175)),
      ]),
    G(F, "F-150", "PN96", c5("M14 x 2,0"), variantes=r"5\.4 V8 264", source=F1 + "pn-96-1997-2004/2758", tailles=[
        T("7Jx16 ET14", "235/70 R16 ; 255/70 R16", kw=(194,)),
    ]),
    G(F, "F-150", "P221", c6("M14 x 2,0"), source=F1 + "p221-2004-2008/2759", tailles=[
        T("7.5Jx17 ET44", "235/75 R17 ; 235/70 R17 ; 255/65 R17 ; 255/70 R17", kw=(151, 172, 185)),
        T("7.5Jx18 ET44", "265/60 R18 ; 275/65 R18", kw=(224,)),
    ]),
    G(F, "F-150", "P415", c6("M14 x 2,0"), source=F1 + "p415-2009-2014/2760", tailles=[
        T("7.5Jx17 ET44", "255/70 R17 112S", kw=(218, 225, 268, 272)),
        T("7.5Jx18 ET44", "265/60 R18 114S", kw=(231, 238)),
        T("8.5Jx17 ET34", "LT315/70 R17 121/118S", variantes=r"Raptor"),
    ]),
    G(F, "F-150", "P552", c6(), annees=(None, 2017), source=F1 + "p552-2015-2017/2761",
      remarques="3.5 EcoBoost 380 : la source indique 272 kW (365 hp) sur cette période.", tailles=[
          T("7.5Jx17 ET44", PNEUS_17, kw=(210, 242, 272, 287), variantes=r"EcoBoost 380"),
          T("8.5Jx17 ET34", "LT315/70 R17 113S", kw=(335,)),
      ]),
    G(F, "F-150", "P552", c6(), annees=(2018, None), libelle="phase 2", source=F1 + "p552-2018-2020/2762", tailles=[
        T("7.5Jx17 ET44", PNEUS_17, kw=(186, 216, 242, 280, 294)),
        T("8.5Jx17 ET34", "LT315/70 R17 113S", kw=(335,)),
    ]),
    G(F, "F-150", "P702", c6(), exclure=r"Raptor", source=F1 + "p702-2021-2024/2763", tailles=[
        T("7.5Jx17 ET44", PNEUS_17, kw=(186, 216, 242, 298, 321)),
        T("7.5Jx18 ET34", "265/60 R18 110T", kw=(186, 216, 242, 298, 321)),
        T("7.5Jx18 ET44", "275/65 R18 116T", kw=(186, 216, 242, 298, 321)),
        T("8.5Jx20 ET44", "275/60 R20 115T", kw=(186, 298, 321)),
        T("9Jx22 ET44", "275/50 R22 115T", kw=(298, 321)),
    ]),
    G(F, "F-150", "P702", c6("M14 x 2,0"), variantes=r"Raptor", source=F1 + "p702-2021-2024/2763", tailles=[
        T("8.5Jx17 ET32", "37x12.50 R17 LT", kw=(335, 522)),
        T("8.5Jx17 ET34", "LT315/70 R17 113T", kw=(335, 522)),
    ]),
    G(F, "F-150 Lightning", "P702 EV", c6(), source=K + "f-150-lightning/1475/p702-2022-now/2765", tailles=[
        T("8.5Jx18 ET44", "275/65 R18 116T", kw=(337,)),
        T("8.5Jx20 ET44", "275/60 R20 115T", kw=(337,)),
        T("8.5Jx22 ET44", "275/50 R22 115T", kw=(433,)),
    ]),
    # ------------------------------------------------------------------ EXPEDITION / EXCURSION
    G(F, "Expedition", "UN93", c5("M12 x 1,75 ou M14 x 2,0", None), source=EX + "un93-1996-2002/2739",
      remarques="Filetage : la source donne M12 x 1,75 ou M14 x 2,0 pour les mêmes moteurs (À vérifier).", tailles=[
          T("7Jx16 ET14", "255/70 R16 109S", kw=(160, 171, 173, 179, 194)),
          T("7.5Jx17 ET14", "265/70 R17 113S ; 275/60 R17 110S", kw=(160, 171, 173, 179, 194)),
      ]),
    G(F, "Expedition", "U222", c6("M14 x 2,0", None), source=EX + "u222-2003-2006/2740", tailles=[
        T("7.5Jx17 ET44", "265/70 R17 113S", kw=(173, 193, 223)),
    ]),
    G(F, "Expedition", "U324", c6("M14 x 2,0"), annees=(None, 2013), source=EX + "u324-2007-2014/2741", tailles=[
        T("7.5Jx17 ET44", "265/70 R17 113S", kw=(224, 231)),
        T("8Jx17 ET44", "265/70 R17 113S", kw=(224, 231)),
        T("8.5Jx18 ET44", "255/70 R18 112S", kw=(224, 231)),
        T("8.5Jx20 ET44", "275/55 R20 111H", kw=(231,)),
    ]),
    G(F, "Expedition", "U324", c6(), annees=(2014, None), libelle="phase 2", source=EX + "u324-2014-2017/2742", tailles=[
        T("8.5Jx18 ET44", "275/65 R18 116T", kw=(272,)),
        T("8.5Jx20 ET44", "275/55 R20 113T", kw=(272,)),
        T("9.5Jx22 ET44", "285/45 R22 114H", kw=(272,)),
    ]),
    G(F, "Expedition", "U553", c6(), source=EX + "u553-2018-2021/2743", tailles=[
        T("8.5Jx18 ET44", "275/65 R18 116T", kw=(280, 298)),
        T("8.5Jx20 ET44", "275/55 R20 113T", kw=(280, 298)),
        T("9.5Jx22 ET44", "285/45 R22 114H", kw=(280, 298)),
    ]),
    G(F, "Excursion", "Excursion", Fixation(8, "170", "125", "M14 x 2,0 ou M14 x 1,5", "ECROUS", None),
      source=K + "excursion/1530/1999-2005/3007",
      remarques="Filetage : la source donne M14 x 2,0 ou M14 x 1,5 selon les moteurs (À vérifier).", tailles=[
          T("7Jx16 ET6.35", "LT265/75 R16", kw=(186, 190, 231, 242)),
      ]),
    # ------------------------------------------------------------------ FLEX
    G(F, "Flex", "D4", Fixation(5, "114.3", "63.4", UNF, "ECROUS", 135), annees=(None, 2012),
      source=K + "flex/1539/2008-2012/3071", remarques="3.5 EcoBoost : la source indique 265 kW (355 hp) sur cette période.",
      tailles=[
          T("7.5Jx18 ET39", "235/60 R18 102T", kw=(195, 265), variantes=r"EcoBoost"),
          T("8Jx19 ET39", "235/55 R19 101H", kw=(195, 265), variantes=r"EcoBoost"),
      ]),
    G(F, "Flex", "D4", Fixation(5, "114.3", "63.4", UNF, "ECROUS", 135), annees=(2013, None), libelle="phase 2",
      source=K + "flex/1539/2013-2019/3072", tailles=[
          T("7.5Jx17 ET39", "235/60 R17 100T", kw=(214,)),
          T("7.5Jx18 ET39", "235/60 R18 102T", kw=(214,)),
          T("8Jx19 ET39", "235/55 R19 101H", kw=(214, 272)),
          T("8Jx20 ET39", "255/45 R20 101V", kw=(214, 272)),
      ]),
]
