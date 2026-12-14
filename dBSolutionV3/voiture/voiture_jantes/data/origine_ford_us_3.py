"""
Jantes d'origine — Ford USA, lot 3 : Ranger (NA), Crown Victoria, Taurus (1986, 1996, D3), Five Hundred, Freestyle,
Windstar, Freestar, Explorer UN46.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / ford »), pages du marché nord-américain
(« USA+ ») ; Explorer 1990-1994 : seule page disponible (Europe), même véhicule. Fixation et montes marquées « OEM »,
avec les puissances (kW) des versions qui les reçoivent. Matière non indiquée. Couple laissé vide quand la page ne
l'indique pas.
Non repris : Transit et E-Transit (pages européennes, fixation différente du Transit nord-américain),
Taurus 1996-1998 (page Océanie), Ranger 2004-2012 (aucune version CarsCosts de ces années).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/ford/"
F = "Ford USA"
UNF = '1/2" - 20 UNF'
RA, TA = K + "ranger/1495/", K + "taurus/1497/"


def u114(alesage, couple=None):
    return Fixation(5, "114.3", alesage, UNF, "ECROUS", couple)


def c108(type_fixation="ECROUS"):
    return Fixation(5, "108", "63.4", "M12 x 1,5", type_fixation, None)


DEUX_RM = "Montes 14 pouces en 2 roues motrices, 15 pouces en 4 roues motrices (la source ne donne pas les puissances)."

JANTES = [
    # ------------------------------------------------------------------ RANGER
    G(F, "Ranger", "NA", u114("70.6"), annees=(None, 1988), source=RA + "1982-1988/2888", remarques=DEUX_RM, tailles=[
        T("5.5Jx14 ET31", "195/70 SR14 102S", variantes=r"^2\.0 "),
        T("6Jx14 ET25", "205/70 SR14 104S", variantes=r"^2\.0 "),
        T("5Jx15 ET31", "195/75 SR15 106S", variantes=r"^2\.0 |^2\.3 |^2\.9 "),
        T("6Jx15 ET25", "205/75 SR15 108S", variantes=r"^2\.0 |^2\.3 |^2\.9 "),
    ]),
    G(F, "Ranger", "NA", u114("70.6"), annees=(1989, 1991), libelle="1989-1992", source=RA + "1989-1992/2889",
      remarques=DEUX_RM, tailles=[
          T("6Jx15 ET25", "215/75 SR15 106S", variantes=r"^4\.0 "),
          T("7Jx15 ET12", "225/75 SR15 108S", variantes=r"^4\.0 "),
      ]),
    G(F, "Ranger", "NA", u114("70.5"), annees=(1992, 1997), libelle="1993-1997", source=RA + "1993-1997/2890", tailles=[
        T("5.5Jx14 ET12", "195/70 R14", kw=(73, 83, 109)),
        T("6Jx14 ET12", "215/70 R14 ; 225/70 R14", kw=(73, 83, 109)),
        T("6Jx15 ET12", "215/75 R15 ; 235/75 R15", kw=(73, 83, 104, 109, 119)),
        T("7Jx15 ET12", "235/75 R15", kw=(73, 83, 104, 109, 119)),
    ]),
    G(F, "Ranger", "NA", u114("70.5"), annees=(1998, 2000), libelle="1998-2000", source=RA + "1998-2000/2892", tailles=[
        T("5.5Jx14 ET12", "205/75 R14", kw=(89,)),
        T("6Jx14 ET12", "205/75 R14 ; 225/70 R14", kw=(89,)),
        T("6Jx15 ET12", "215/75 R15 ; 235/75 R15", kw=(112, 119)),
        T("7Jx15 ET12", "235/75 R15", kw=(112, 119)),
    ]),
    G(F, "Ranger", "NA", u114("70.5"), annees=(2001, None), libelle="2001-2003", source=RA + "2001-2003/2893",
      remarques="2.3 145 : la source indique 101 kW (135 hp) pour le 2.3 Duratec.", tailles=[
          T("6Jx15 ET12", "225/70 R15 ; 235/75 R15", kw=(89, 101, 112, 115, 154), variantes=r"^2\.3 145"),
      ]),
    # ------------------------------------------------------------------ CROWN VICTORIA
    G(F, "Crown Victoria", "Panther", u114("70.5", 130), annees=(None, 1997), source=K + "crown-victoria/1523/en53-1992-1997/2992",
      tailles=[
          T("6.5Jx15 ET11.4", "215/70 R15 97S", kw=(142, 156)),
          T("6.5Jx15 ET8.9", "215/70 R15 97S", kw=(142, 156)),
      ]),
    G(F, "Crown Victoria", "Panther", u114("70.5", 130), annees=(1998, None), libelle="EN114",
      source=K + "crown-victoria/1523/en114-1998-2011/2993", tailles=[
          T("7Jx16 ET6", "225/60 R16 98T ; 225/60 R16 98V", kw=(149, 160, 164)),
          T("7Jx16 ET12", "225/60 R16 98S ; 225/60 R16 98T", kw=(149, 160, 164)),
          T("7Jx16 ET54", "225/60 R16 98T", kw=(178,)),
          T("7Jx17 ET54", "235/55 R17 99H", kw=(167, 178)),
      ]),
    # ------------------------------------------------------------------ TAURUS / FIVE HUNDRED / FREESTYLE
    G(F, "Taurus", "1986", c108(), source=TA + "1986-1991/2907", tailles=[
        T("5.5Jx14 ET42", "205/70 SR14", kw=(67, 78, 104)),
        T("6Jx15 ET42", "205/65 SR15", kw=(67, 78, 104)),
    ]),
    G(F, "Taurus", "1996", c108(), variantes=r"^3\.0 V6 147", source=TA + "1996-1999/2910", tailles=[
        T("6Jx15 ET42", "205/65 R15", kw=(108,)),
    ]),
    G(F, "Taurus", "1996", c108("VIS"), variantes=r"Duratec", source=TA + "1996-1999/2910", tailles=[
        T("6Jx15 ET42", "205/65 R15 94T", kw=(149,)),
    ]),
    G(F, "Taurus", "D3", u114("63.4", 135), annees=(None, 2008), source=TA + "2008-2009/2912", tailles=[
        T("7Jx17 ET52", "215/60 R17 96H", kw=(196,)),
        T("7.5Jx18 ET52", "225/55 R18 97H", kw=(196,)),
    ]),
    G(F, "Taurus", "D3", u114("63.4", 135), annees=(2009, 2012), libelle="2010-2012", source=TA + "2010-2012/2913", tailles=[
        T("7.5Jx17 ET39", "235/60 R17 100T", kw=(196,)),
        T("7.5Jx18 ET39", "235/55 R18 99T", kw=(196,)),
        T("8Jx19 ET44", "255/45 R19 100V", kw=(196,)),
    ]),
    G(F, "Taurus", "D3", u114("63.4", 135), annees=(2013, None), libelle="phase 2", source=TA + "2013-2019/2914", tailles=[
        T("7.5Jx17 ET39", "235/60 R17 100T", kw=(179, 215)),
        T("8Jx18 ET39", "235/55 R18 99H", kw=(179, 215)),
    ]),
    G(F, "Five Hundred", "D3", u114("63.4"), source=K + "five-hundred/1538/d258-2005-2007/3070", tailles=[
        T("7Jx17 ET52", "215/60 R17 95T", kw=(151,)),
        T("7Jx18 ET52", "225/55 R18 97T", kw=(151,)),
    ]),
    G(F, "Freestyle", "D3", u114("63.4"), annees=(None, 2006), source=K + "freestyle/1544/f2-2004-2007/3077", tailles=[
        T("7Jx17 ET52", "215/65 R17 98T", kw=(151,)),
        T("7Jx18 ET52", "225/60 R18 99H", kw=(151,)),
    ]),
    # ------------------------------------------------------------------ WINDSTAR / FREESTAR / EXPLORER
    G(F, "Windstar", "Windstar", Fixation(5, "108", "63.4", "M12 x 1,5", "ECROUS", None),
      source=K + "windstar/1572/1994-1998/3166", tailles=[
          T("5.5Jx15 ET42", "205/70 R15 95S", kw=(109, 115, 149)),
          T("6Jx15 ET42", "215/70 R15 97S", kw=(109, 115, 149)),
      ]),
    G(F, "Freestar", "Windstar", u114("63.4", 135), source=K + "freestar/1543/2004-2007/3076", tailles=[
        T("6.5Jx16 ET44", "225/60 R16 99T", kw=(144, 150)),
        T("7Jx16 ET44", "235/60 R16 100H", kw=(144, 150)),
    ]),
    G(F, "Explorer", "UN46", u114("70.3"), annees=(None, 1994), source=K + "explorer/1472/un46-1990-1994/2745", tailles=[
        T("6Jx15 ET12", "225/70 SR15 ; 235/75 SR15 ; 225/70 R15 ; 235/75 R15", kw=(116, 119)),
    ]),
    G(F, "Explorer", "UN46", u114("70.3"), annees=(1995, None), libelle="UN105", source=K + "explorer/1472/un105-un150-1995-2001/2746",
      tailles=[
          T("6Jx15 ET12", "225/70 R15 ; 235/75 R15", kw=(151,)),
      ]),
]
