"""
Jantes d'origine — Ford USA, lot 5 : Probe, Aerostar, Bronco II, Bronco (1987-1991), Explorer Sport Trac,
Escort (1991-2002, ZX2), Mustang Fox (1979-1993).

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / ford »), pages du marché nord-américain
(« USA+ »). Fixation et montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
Non repris (aucune monte marquée OEM dans la source) : Mustang 1964-1973 et Mustang II, Bronco 1966-1986.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/ford/"
F = "Ford USA"
UNF = '1/2" - 20 UNF'
MU = K + "mustang/1490/"


def u114(alesage, couple=None):
    return Fixation(5, "114.3", alesage, UNF, "ECROUS", couple)


def q108():
    return Fixation(4, "108", "63.4", UNF, "ECROUS", None)


def q100():
    return Fixation(4, "100", "54.1", "M12 x 1,5", "ECROUS", None)


JANTES = [
    # ------------------------------------------------------------------ PROBE
    G(F, "Probe", "Probe", Fixation(5, "114.3", "59.6", "M12 x 1,5", "ECROUS", None), annees=(None, 1991),
      source=K + "probe/1563/1989-1992/3138", tailles=[
          T("5.5Jx14 ET42", "185/70 SR14 90S", kw=(82,)),
          T("6Jx15 ET42", "195/60 VR15 88V ; 205/60 VR15 91V", kw=(108,)),
      ]),
    G(F, "Probe", "Probe", Fixation(5, "114.3", "67.1", "M12 x 1,5", "ECROUS", None), annees=(1992, None), libelle="II",
      source=K + "probe/1563/1993-1998/3139", tailles=[
          T("5.5Jx14 ET35", "195/65 R14 88S", kw=(85,)),
          T("6Jx15 ET40", "205/55 R15 87S", kw=(88,)),
          T("7Jx16 ET40", "225/50 R16 91V", kw=(122,)),
      ]),
    # ------------------------------------------------------------------ AEROSTAR / BRONCO / SPORT TRAC
    G(F, "Aerostar", "Aerostar", u114("70.6"), source=K + "aerostar/1512/1985-1997/2968", tailles=[
        T("6JJx14 ET10", "215/70 SR14 96S", kw=(68, 85, 108, 115)),
    ]),
    G(F, "Bronco II", "Bronco II", u114("70.5"), source=K + "bronco-ii/1515/1984-1988/2974", tailles=[
        T("6Jx15 ET12", "195/75 SR15 ; 205/75 SR15", kw=(64, 86, 104)),
    ]),
    G(F, "Bronco", "1978", Fixation(5, "139.7", "87.1", UNF, "ECROUS", 135), annees=(1987, None), libelle="1987-1991",
      source=K + "bronco/1458/1987-1991/2694", tailles=[
          T("6Jx15 ET0", "235/75 SR15", kw=(108, 138, 157)),
      ]),
    G(F, "Explorer Sport Trac", "Sport Trac", u114("70.5"), annees=(None, 2005),
      source=K + "explorer-sport-trac/1531/2001-2005/3008", tailles=[
          T("7Jx15 ET12", "235/75 R15 105S", kw=(152,)),
          T("7Jx16 ET12", "235/70 R16 104S ; 255/70 R16 109S", kw=(156,)),
      ]),
    G(F, "Explorer Sport Trac", "Sport Trac", u114("70.5"), annees=(2006, None), libelle="II",
      source=K + "explorer-sport-trac/1531/2007-2010/3009", tailles=[
          T("7Jx16 ET44", "235/70 R16 104S", kw=(156, 217)),
          T("7.5Jx17 ET44", "245/65 R17 105T", kw=(156, 217)),
      ]),
    # ------------------------------------------------------------------ ESCORT
    G(F, "Escort", "NA", q100(), annees=(1990, 1996), libelle="1991-1996", source=K + "escort/1468/1991-1996/2725",
      tailles=[
          T("5Jx13 ET45", "175/70 R13", kw=(65,)),
          T("5.5Jx14 ET45", "175/65 R14 ; 185/60 HR14 82H", kw=(65, 94)),
          T("5.5Jx15 ET41", "185/60 HR15 84H", kw=(94,)),
      ]),
    G(F, "Escort", "NA", q100(), annees=(1997, None), libelle="1997-2002", exclure=r"ZX2",
      source=K + "escort/1468/1997-2002/2728", tailles=[
          T("5.5Jx14 ET45", "185/65 R14 85S", kw=(82,)),
      ]),
    G(F, "Escort", "NA", q100(), variantes=r"ZX2", source=K + "escort-zx2/1529/1998-2003/3006", tailles=[
        T("5.5Jx14 ET45", "185/65 R14 85S", kw=(97,)),
        T("5.5Jx15 ET45", "185/60 R15 84H", kw=(97,)),
    ]),
    # ------------------------------------------------------------------ MUSTANG FOX
    G(F, "Mustang", "Fox", q108(), annees=(None, 1982), source=MU + "1979-1982/2863", tailles=[
        T("5.5Jx14 ET28.4", "185/75 SR14", kw=(66,)),
        T("6Jx15 ET25", "190/65 HR15", kw=(89, 104)),
        T("7Jx15 ET22.4", "225/60 HR15", kw=(98,)),
    ]),
    G(F, "Mustang", "Fox", q108(), annees=(1983, 1986), libelle="1983-1986", exclure=r"SVO", source=MU + "1983-1986/2864",
      remarques="3.8 V6 : la source indique 89 kW (119 hp).", tailles=[
          T("5.5Jx14 ET28.4", "185/75 SR14 ; 195/75 SR14 ; 205/70 HR14", kw=(66, 89, 116, 123, 130, 134, 153),
            variantes=r"^3\.8 V6"),
          T("7Jx15 ET22.4", "225/60 VR15", kw=(149, 157)),
      ]),
    G(F, "Mustang", "Fox", u114("70.5"), annees=(1983, 1986), libelle="1983-1986", variantes=r"SVO",
      source=MU + "1983-1986/2864", remarques="SVO : fixation 5 trous.", tailles=[
          T("7Jx16 ET42", "225/50 VR16", kw=(130, 149, 153)),
      ]),
    G(F, "Mustang", "Fox", q108(), annees=(1987, None), libelle="1987-1993", source=MU + "1987-1993/2865", tailles=[
        T("5Jx14 ET28.4", "195/75 SR14", kw=(66, 78)),
        T("5.5Jx14 ET28.4", "195/75 SR14", kw=(66, 78)),
        T("7Jx16 ET22.4", "225/55 R16", kw=(153, 168, 175)),
    ]),
]
