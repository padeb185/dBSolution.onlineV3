"""
Jantes d'origine — Acura (MDX, RDX, TLX, Integra DE4, TL, TSX, NSX NC1, ILX).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / acura »), une page par génération : fixation
(entraxe, alésage, filetage, écrous, couple) et montes marquées « OEM » (sans distinction avant / arrière sauf NSX).
Non repris : Integra DA / DC2, RSX, Legend, TL UA2 / UA5, CSX, ILX phase 2, RL, RLX, NSX NA1, ZDX, CDX, ADX
(pages non consultées).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/acura/"
P = "Acura"
F114 = Fixation(5, "114.3", "64.1", "M12 x 1,5", "ECROUS", 108)
F120 = Fixation(5, "120", "64.1", "M14 x 1,5", "ECROUS", 127)

JANTES = [
    G(P, "MDX", "YD1", F114, source=K + "mdx/2/yd1-2001-2006/5", tailles=[
        T("6.5Jx17 ET45", "235/65 R17 103T"),
    ]),
    G(P, "MDX", "YD2", F120, source=K + "mdx/2/yd2-2007-2009/6",
      remarques="Page du restylage 2010 (yd2-2010-2013/7) non consultée.", tailles=[
          T("8Jx18 ET45", "255/55 R18 104H"),
          T("8.5Jx19 ET45", "255/50 R19 103H"),
      ]),
    G(P, "MDX", "YD3", F114, variantes=r"^3\.5", source=K + "mdx/2/yd3-2014-2016/8",
      remarques="Sport Hybrid (restylage 2017, yd3-2017-2021/9) non reprise.", tailles=[
          T("8Jx18 ET55", "245/60 R18 105H"),
          T("8Jx19 ET55", "245/55 R19 103H"),
      ]),
    G(P, "MDX", "YD4", F120, source=K + "mdx/2/yd4-2021-2024/10", tailles=[
        T("8.5Jx19 ET55", "255/55 R19", variantes=r"^3\.5"),
        T("9Jx20 ET55", "255/50 R20", variantes=r"^3\.5"),
        T("9.5Jx21 ET55", "275/40 R21 104H", variantes=r"^Type S"),
    ]),
    G(P, "RDX", "TB1", F114, source=K + "rdx/4/tb1-2-2006-2009/15", tailles=[
        T("7.5Jx18 ET45", "235/55 R18 99V"),
    ]),
    G(P, "RDX", "TB3", F114, source=K + "rdx/4/tb3-4-2013-2015/17", tailles=[
        T("7.5Jx18 ET45", "235/60 R18 102V"),
    ]),
    G(P, "RDX", "TC1", F114, source=K + "rdx/4/tc1-tc2-2018-2022/19", tailles=[
        T("8Jx19 ET50", "235/55 R19 101H"),
    ]),
    G(P, "TLX", "UB1", F114, source=K + "tlx/5/ub1-4-2014-2017/21", tailles=[
        T("7.5Jx17 ET50", "225/55 R17 97H", variantes=r"^2\.4"),
        T("7.5Jx18 ET50", "225/50 R18 95H", variantes=r"^3\.5"),
        T("8.5Jx18 ET50", "225/50 R18 95H", variantes=r"^3\.5"),
    ]),
    G(P, "TLX", "UB5", F120, source=K + "tlx/5/ub5-7-2021-now/23", tailles=[
        T("8Jx18 ET50", "235/50 R18 97V", variantes=r"^2\.0"),
        T("8.5Jx19 ET50", "255/40 ZR19 96W", variantes=r"^2\.0"),
        T("9Jx20 ET50", "255/35 ZR20 97Y"),
    ]),
    G(P, "Integra", "DE4", F114, variantes=r"^1\.5", source=K + "integra/1/de-2023-now/4",
      remarques="Type S : monte non reprise (indications incomplètes de la source).", tailles=[
          T("7Jx17 ET45", "215/50 R17 91H"),
          T("8Jx18 ET50", "235/40 ZR18 91W"),
      ]),
    G(P, "TL", "UA6", F114, source=K + "tl/19/ua6-7-2004-2008/49", tailles=[
        T("8Jx17 ET45", "235/45 ZR17 93W"),
    ]),
    G(P, "TL", "UA8", Fixation(5, "120", "64.1", "M14 x 1,5", "ECROUS", None), source=K + "tl/19/ua8-9-2009-2011/50",
      remarques="Page du restylage 2012 (ua8-9-2012-2014/51) non consultée.", tailles=[
          T("8Jx17 ET55", "245/50 R17 98V", variantes=r"^3\.5"),
          T("8Jx18 ET55", "245/45 R18 96V", variantes=r"3\.7"),
      ]),
    G(P, "TSX", "CL9", F114, source=K + "tsx/21/cl9-2003-2008/53", tailles=[
        T("7Jx17 ET55", "215/50 R17 93V"),
    ]),
    G(P, "TSX", "CU2", F114, source=K + "tsx/21/cu2-2009-2014/54", tailles=[
        T("7.5Jx17 ET55", "225/50 R17 96V", variantes=r"^2\.4"),
        T("8Jx18 ET51", "235/45 ZR18 95W", variantes=r"^V6"),
    ]),
    G(P, "ILX", "DE1", F114, phase="1", libelle="phase 1", source=K + "ilx/12/de-2012-2015/33", tailles=[
        T("6.5Jx16 ET45", "205/55 R16 89H", variantes=r"^(2\.0|Hybrid)"),
        T("7Jx17 ET50", "215/45 R17 87V", variantes=r"^2\.4"),
    ]),
    G(P, "NSX", "NC1", Fixation(5, "120", "70.1", "M14 x 1,5", "ECROUS", None), source=K + "nsx/3/nc1-2016-2023/14", tailles=[
        T("8.5Jx19 ET55", "245/35 ZR19 93Y", jante_ar="11Jx20 ET55", pneu_ar="305/30 ZR20 103Y"),
    ]),
]
