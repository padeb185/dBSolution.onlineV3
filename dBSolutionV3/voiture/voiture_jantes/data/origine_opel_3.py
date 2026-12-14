"""
Jantes d'origine — Opel, lot 3 : Omega A / B, Calibra, Frontera A / B, Cascada, Speedster, Ampera, Ampera-e ;
et marque « Opel OPC » (OPC, GSi, GSe) pour les versions présentes dans la source.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / opel »), pages vendues en Europe.
Fixation et montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent. Matière non indiquée.
Couple laissé vide quand la page ne l'indique pas.
Non repris : Frontera 2024 (dimensions de jante absentes de la source), Astra J OPC, Corsa D / E OPC, Insignia A OPC,
Mokka et Corsa GSE (absents de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/opel/"
O, OPC = "Opel", "Opel OPC"


def c110(couple=None):
    return Fixation(5, "110", "65.1", "M12 x 1,5", "VIS", couple)


def c115(couple=140, alesage="70.2"):
    return Fixation(5, "115", alesage, "M12 x 1,5", "ECROUS", couple)


def c6(couple=118):
    return Fixation(6, "139.7", "100.5", "M12 x 1,5", "ECROUS", couple)


JANTES = [
    # ------------------------------------------------------------------ OMEGA / CALIBRA
    G(O, "Omega", "Omega A", c110(), source=K + "omega/3660/a-1986-1994/7391", tailles=[
        T("5.5Jx14 ET39", "185/70 R14 88T", kw=(54, 61, 66, 74, 85, 92)),
        T("6Jx15 ET33", "195/65 HR15 91H ; 195/65 VR15 91V", kw=(54, 61, 66, 74, 85, 92, 110, 115, 130, 147, 150)),
        T("7Jx15 ET33", "205/65 VR15 94V", kw=(110, 115, 130, 147, 150)),
    ]),
    G(O, "Omega", "Omega B", c110(), source=K + "omega/3660/b-1994-2004/7392", remarques="Pneus selon motorisation.",
      tailles=[
          T("6Jx15 ET33", "195/65 R15 91H ; 195/65 R15 91V ; 205/65 R15 94H ; 205/65 R15 94V ; 205/65 ZR15 94W",
            kw=(74, 85, 88, 96, 100, 107, 110, 125, 132, 155, 160)),
          T("6.5Jx15 ET33", "205/65 R15 94H ; 205/65 R15 94V ; 205/65 ZR15 94W", kw=(96, 110, 125, 132, 155, 160)),
      ]),
    G(O, "Calibra", "Calibra", Fixation(4, "100", "56.6", "M12 x 1,5", "VIS", None), exclure=r"Turbo|V6",
      source=K + "calibra/3643/1990-1997/7360",
      remarques="2.0 115 : la source indique 88 kW (C20NE) pour ce moteur.", tailles=[
          T("5.5Jx14 ET49", "175/70 R14 ; 195/60 R14", kw=(88,), variantes=r"^2\.0 115$"),
          T("6Jx15 ET49", "195/60 R15 ; 205/55 R15", kw=(101, 112)),
      ]),
    G(O, "Calibra", "Calibra", c110(), variantes=r"Turbo|V6", source=K + "calibra/3643/1990-1997/7360",
      remarques="2.5 V6 : la source indique 130 kW pour ce moteur.", tailles=[
          T("7Jx16 ET42", "205/50 R16 ; 225/45 R16", kw=(130, 152), variantes=r"V6"),
          T("7.5Jx17 ET40", "215/40 R17", kw=(130, 152), variantes=r"V6"),
      ]),
    # ------------------------------------------------------------------ FRONTERA
    G(O, "Frontera", "Frontera A", c6(), annees=(None, 1994), source=K + "frontera/3624/a-1991-1995/7323", tailles=[
        T("6Jx15 ET38", "225/75 SR15", kw=(74, 85, 92)),
    ]),
    G(O, "Frontera", "Frontera A", c6(), annees=(1995, None), libelle="phase 2", source=K + "frontera/3624/a-1995-1998/7324",
      tailles=[
          T("6.5Jx15 ET38", "235/75 R15", kw=(83, 85, 100)),
      ]),
    G(O, "Frontera", "Frontera B", c6(), source=K + "frontera/3624/b-1998-2004/7325", tailles=[
        T("6.5Jx15 ET38", "235/75 R15 105S", kw=(85, 88, 100)),
        T("7Jx16 ET38", "245/70 R16 106H", kw=(151,)),
    ]),
    # ------------------------------------------------------------------ CASCADA / SPEEDSTER / AMPERA
    G(O, "Cascada", "Cascada", c115(), source=K + "cascada/3645/a-2013-2019/7362", tailles=[
        T("7Jx17 ET41", "225/55 R17 97V", kw=(88, 100, 103, 121, 125, 143, 147)),
        T("7Jx17 ET44", "225/55 R17 97H", kw=(88, 100, 103, 121, 125, 143, 147)),
    ]),
    G(O, "Speedster", "Speedster", c110(90), source=K + "speedster/3665/2000-2005/7399", tailles=[
        T("5.5Jx17 ET26", "175/55 R17 81V", jante_ar="7.5Jx17 ET36", pneu_ar="225/45 R17 90V", kw=(108, 149)),
    ]),
    G(O, "Ampera", "Ampera", c115(None, "70.3"), source=K + "ampera/3634/d1joi-2011-2016/7348",
      remarques="La source donne la puissance du moteur thermique (63 kW).", tailles=[
          T("6.5Jx16 ET41", "205/60 R16 96H", kw=(63,), variantes=r"Range Extender"),
          T("7Jx17 ET38", "215/55 R17 94H", kw=(63,), variantes=r"Range Extender"),
      ]),
    G(O, "Ampera-e", "Ampera-e", Fixation(5, "105", "56.6", "M12 x 1,5", "ECROUS", 140),
      source=K + "ampera-e/3635/2017-2021/7349", tailles=[
          T("6.5Jx16 ET41", "205/55 R16 93V", kw=(150,)),
          T("6.5Jx17 ET44", "215/50 R17 95V", kw=(150,)),
      ]),
    # ------------------------------------------------------------------ OPEL OPC / GSi / GSe
    G(OPC, "Astra OPC", "Astra G OPC", Fixation(4, "100", "56.6", "M12 x 1,5", "VIS", 115), exclure=r"Turbo",
      source=K + "astra/3618/g-t98-1998-2005/7294", tailles=[
          T("6Jx16 ET49", "205/50 R16 87V ; 205/50 R16 87Q", kw=(118,)),
      ]),
    G(OPC, "Astra OPC", "Astra G OPC", c110(115), variantes=r"Turbo", source=K + "astra/3618/g-t98-1998-2005/7294",
      remarques="La source indique 140 kW pour le 2.0 Turbo.", tailles=[
          T("6Jx16 ET49", "205/50 ZR16 87W", kw=(140,), variantes=r"Turbo 200"),
      ]),
    G(OPC, "Astra OPC", "Astra H OPC", c110(110), source=K + "astra/3618/h-a04-2004-2007/7295", tailles=[
        T("7Jx17 ET39", "205/50 R17 93Q ; 225/45 ZR17 91W", kw=(177,)),
    ]),
    G(OPC, "Vectra OPC", "Vectra C OPC", c110(115), source=K + "vectra/3667/c-2005-2008/7405", tailles=[
        T("7Jx17 ET39", "225/45 ZR17 91W", kw=(206,)),
    ]),
    G(OPC, "Insignia GSi", "Insignia B GSi", Fixation(5, "120", "67.1", "M14 x 1,5", "ECROUS", 190), exclure=r"CDTI",
      source=K + "insignia/3651/b-z18-2017-2020/7373", tailles=[
          T("7.5Jx18 ET41", "235/45 R18 98V", kw=(191,)),
          T("8Jx18 ET41", "235/45 R18 98V", kw=(191,)),
      ]),
    G(OPC, "Insignia GSi", "Insignia B GSi", Fixation(5, "115", "70.2", "M12 x 1,5", "ECROUS", 125), variantes=r"CDTI",
      source=K + "insignia/3651/b-z18-2017-2020/7373", tailles=[
          T("7.5Jx17 ET45", "225/55 R17 98V ; 225/55 R17 101V", kw=(154,)),
          T("7.5Jx18 ET41", "235/45 R18 98V", kw=(154,)),
      ]),
    G(OPC, "Meriva OPC", "Meriva A OPC", c110(110), source=K + "meriva/3657/a-2002-2010/7385", tailles=[
        T("6Jx16 ET44", "205/50 R16 87V", kw=(132,)),
    ]),
    G(OPC, "Zafira OPC", "Zafira A OPC", c110(110), source=K + "zafira/3669/a-t98-1999-2005/7408", tailles=[
        T("6Jx16 ET39", "205/55 ZR16 91W", kw=(141, 147)),
        T("7.5Jx17 ET47", "225/45 ZR17 91W", kw=(141, 147)),
    ]),
    G(OPC, "Zafira OPC", "Zafira B OPC", c110(110), source=K + "zafira/3669/b-a05-2005-2014/7409", tailles=[
        T("7Jx17 ET35", "225/45 ZR17 91W", kw=(177,)),
    ]),
    G(OPC, "Astra GSe", "Astra L GSe", Fixation(5, "108", "65.1", "M12 x 1,25", "VIS", 115),
      source=K + "astra/3618/l-c02-2021-now/7301", tailles=[
          T("8Jx18 ET48", "225/40 ZR18 92Y", kw=(165,)),
      ]),
    G(OPC, "Grandland GSe", "Grandland X GSe", Fixation(5, "108", "65.1", "M12 x 1,25", "VIS", 100),
      source=K + "grandland-x/3649/2017-2023/7369", tailles=[
          T("7.5Jx18 ET49", "225/55 R18 98V", kw=(221,)),
      ]),
]
