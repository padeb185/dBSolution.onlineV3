"""
Jantes d'origine — Volkswagen, lot 6 (utilitaires) : Caddy (2K, SA, SB), Transporter (T5, T6), Multivan T7,
Crafter (2E, SY), Amarok (2H, AMK2).

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / volkswagen »), une page par génération et par
phase (marché européen). Fixation et montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
Crafter SY : traction / propulsion roues simples (5x120) et roues jumelées (6x205) reprises séparément ; CarsCosts ne
distingue pas les deux, la version reçoit donc les deux montes.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/volkswagen/"
V = "Volkswagen"
CA, TR, AM = K + "caddy/4697/", K + "transporter/4759/", K + "amarok/4690/"


def c112(couple=None):
    return Fixation(5, "112", "57.1", "M14 x 1,5", "VIS", couple)


def c120(couple=180):
    return Fixation(5, "120", "65.1", "M14 x 1,5", "VIS", couple)


JANTES = [
    # ------------------------------------------------------------------ CADDY
    G(V, "Caddy", "2K", c112(), phase="1", source=CA + "typ-2k-2004-2010/9665", tailles=[
        T("6Jx15 ET47", "195/65 R15 91T", kw=(51, 55, 59, 75, 77, 80)),
    ]),
    G(V, "Caddy", "2K", c112(), phase="2", libelle="phase 2", source=CA + "typ-2k-2010-2015/9666", tailles=[
        T("6Jx15 ET47", "195/65 R15 91T", kw=(55, 63, 75, 77, 80, 81)),
        T("6Jx16 ET50", "205/55 R16 94T", kw=(103,)),
    ]),
    G(V, "Caddy", "SA", c112(120), source=CA + "typ-2k-2015-2020/9667", tailles=[
        T("6Jx15 ET47", "195/65 R15 91T", kw=(55, 62, 75, 81, 92, 96)),
        T("6Jx16 ET50", "205/55 R16 94H", kw=(90, 103, 110)),
        T("6Jx17 ET50", "205/50 R17 93H", kw=(90, 103, 110)),
    ]),
    G(V, "Caddy", "SB", c112(), source=CA + "2020-now/9668", tailles=[
        T("6Jx15 ET47", "205/65 R15 99T", kw=(55,)),
        T("6.5Jx15 ET48", "205/65 R15 99T", kw=(55,)),
        T("6.5Jx16 ET48", "205/60 R16 96H", kw=(55, 75, 84, 90, 96)),
    ]),
    # ------------------------------------------------------------------ TRANSPORTER / MULTIVAN
    G(V, "Transporter", "T5", c120(), phase="1", source=TR + "t5-2003-2009/9884", tailles=[
        T("6.5Jx16 ET51", "LT205/65 R16 C 107/105R ; LT215/65 R16 C 102/100R ; 215/65 R16 102S ; 215/65 R16 C 102/100T",
          kw=(63, 77, 85, 96, 120, 128)),
        T("7Jx17 ET55", "235/55 ZR17 103W", kw=(173,)),
    ]),
    G(V, "Transporter", "T5", c120(), phase="2", libelle="phase 2", source=TR + "t5-2010-2015/9885", tailles=[
        T("6.5Jx16 ET51", "LT205/65 R16 C 107/105R ; 215/65 R16 102S ; LT215/65 R16 C 102/100R", kw=(62, 75, 85, 103, 110)),
        T("7Jx17 ET55", "235/55 ZR17 103W", kw=(132, 150)),
    ]),
    G(V, "Transporter", "T6", c120(160), phase="1", source=TR + "t6-2015-2019/9886", tailles=[
        T("6.5Jx16 ET51", "215/65 R16 106T ; 215/65 R16 106/104T", kw=(62, 75, 84, 103, 110, 132, 146, 150)),
        T("7Jx17 ET55", "235/55 R17 103H", kw=(62, 75, 84, 103, 110, 132, 146, 150)),
        T("8Jx18 ET50", "255/45 R18 103H", kw=(62, 75, 84, 103, 110, 132, 146, 150)),
    ]),
    G(V, "Transporter", "T6", c120(160), phase="2", libelle="T6.1", source=TR + "t6-2019-2024/9887", tailles=[
        T("6.5Jx16 ET51", "205/65 R16 C 107/105T ; 215/65 R16 C 106/104T", kw=(66, 81, 110)),
        T("7Jx17 ET55", "215/60 R17 C 109/107T", kw=(66, 81, 110, 146, 150)),
        T("8Jx18 ET50", "255/45 R18 103H", kw=(146, 150)),
    ]),
    G(V, "Multivan", "ST7", c120(None), source=K + "multivan/4727/t7-2021-now/9776",
      remarques="eHybrid : la source indique 110 kW (moteur thermique).", tailles=[
          T("6.5Jx16 ET60", "215/65 R16 102H", kw=(100, 110)),
          T("6.5Jx17 ET60", "235/55 R17 103H", kw=(110, 150), variantes=r"eHybrid"),
      ]),
    # ------------------------------------------------------------------ CRAFTER
    G(V, "Crafter", "2E", Fixation(6, "130", "84.1", "M14 x 1,5", "VIS", 180), source=K + "crafter/4701/typ-2e-2f-2006-2017/9684",
      tailles=[
          T("5.5Jx16 ET62", "195/75 R16 107S", kw=(80, 100, 105, 120)),
          T("6.5Jx16 ET62", "225/75 R16 116R", kw=(80, 100, 105, 120)),
      ]),
    G(V, "Crafter", "SY", c120(160), source=K + "crafter/4701/typ-sy-sz-2017-now/9685", tailles=[
        T("6.5Jx16 ET60", "205/75 R16 C 113/111R ; 235/65 R16 C 115/113R", kw=(75, 90, 100, 103, 120, 130)),
    ]),
    G(V, "Crafter", "SY", Fixation(6, "205", "161", "M14 x 1,5", "ECROUS", 180), libelle="roues jumelées",
      source=K + "crafter/4701/typ-sy-sz-2017-now/9685", remarques="Propulsion roues jumelées arrière.", tailles=[
          T("5.5Jx16 ET118.3", "205/75 R16 C 113/111R", kw=(90, 103, 120, 130)),
      ]),
    # ------------------------------------------------------------------ AMAROK
    G(V, "Amarok", "2H", c120(), phase="1", source=AM + "2010-2016/9639", tailles=[
        T("6.5Jx16 ET52", "205 R16 C 110/108T", kw=(90, 103, 118, 120, 132)),
        T("6.5Jx16 ET62", "245/70 R16 111T", kw=(90, 103, 118, 120, 132)),
    ]),
    G(V, "Amarok", "2H", c120(), phase="2", libelle="phase 2", source=AM + "2016-now/9640", tailles=[
        T("6.5Jx16 ET52", "LT205 R16 110/108T", kw=(103, 132)),
        T("6.5Jx16 ET62", "245/70 R16 111T", kw=(103, 120)),
        T("8Jx17 ET49", "245/65 R17 111T", kw=(103, 120, 132, 150, 165, 190)),
        T("7.5Jx18 ET45", "255/60 R18 112T", kw=(103, 120, 132, 150, 165, 190)),
        T("8Jx20 ET43", "255/50 R20 109H", kw=(165, 190)),
    ]),
    G(V, "Amarok", "AMK2", Fixation(6, "139.7", "93.1", "M12 x 1,5", "ECROUS", None), source=AM + "2022-now/9641",
      remarques="La source ne donne pas le déport de la jante 21 pouces.", tailles=[
          T("7Jx16 ET55", "255/70 R16 111T", kw=(125,)),
          T("7.5Jx17 ET55", "255/70 R17 112T", kw=(125, 151)),
          T("7.5Jx18 ET55", "255/65 R18 111H", kw=(151, 177)),
          T("8Jx20 ET55", "255/55 R20 110V", kw=(151, 177)),
          T("8.5Jx21", "275/45 R21 110V", kw=(177,)),
      ]),
]
