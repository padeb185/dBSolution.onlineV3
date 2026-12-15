"""
Jantes d'origine — Smart (Fortwo 450 / 451 / 453, Forfour 454 / 453, Roadster, #1).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / smart »), une page par génération : fixation
(entraxe, alésage, filetage, vis, couple) et montes avant / arrière marquées « OEM ».
Non repris : #3 et #5 (pages non consultées).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/smart/"
P = "Smart"
F3 = Fixation(3, "112.5", "57.1", "M12 x 1,5", "VIS", None)
F453 = Fixation(4, "100", "60.1", "M12 x 1,5", "VIS", 105)
STD453 = T("5Jx15 ET32", "165/65 R15 81T", jante_ar="5.5Jx15 ET42", pneu_ar="185/60 R15 84T", variantes=r"^(1\.0 |0\.9 Turbo 90|Electric|EQ)")
FORTWO450 = [
    T("3.5Jx15 ET20.5", "135/70 R15 70Q", jante_ar="5.5Jx15 ET-1", pneu_ar="175/55 R15 77Q"),
    T("5.5Jx16 ET30", "175/50 R16 72T", jante_ar="6.5Jx16 ET-1", pneu_ar="205/45 R16 77T", variantes=r"Brabus"),
]

JANTES = [
    G(P, "Fortwo", "450", F3, phase="1", libelle="phase 1", source=K + "fortwo/4081/w450-1998-2007/8187", tailles=FORTWO450[:1]),
    G(P, "Fortwo", "450", F3, phase="2", libelle="phase 2", source=K + "fortwo/4081/w450-1998-2007/8187", tailles=FORTWO450),
    G(P, "Fortwo", "451", Fixation(3, "112.5", "57.1", "M12 x 1,5", "VIS", 110), source=K + "fortwo/4081/w451-2007-2012/8188",
      remarques="Page du restylage 2012 (w451-2012-2015/8189) non consultée.", tailles=[
          T("4.5Jx15 ET23.5", "155/60 R15 74T", jante_ar="5.5Jx15 ET22", pneu_ar="175/55 R15 77T"),
      ]),
    G(P, "Fortwo", "453", F453, phase="1", libelle="phase 1", source=K + "fortwo/4081/w453-2014-2022/8190", tailles=[
        STD453,
        T("6Jx16 ET42", "185/50 R16 81H", jante_ar="7Jx17 ET43", pneu_ar="205/40 R17 80H", variantes=r"Brabus"),
    ]),
    G(P, "Fortwo", "453", F453, phase="2", libelle="phase 2", source=K + "fortwo/4081/w453-2014-2022/8190", tailles=[STD453]),
    G(P, "Forfour", "453", F453, phase="1", libelle="phase 1", source=K + "forfour/4082/w453-2014-2022/8193", tailles=[
        STD453,
        T("6Jx17 ET39", "185/45 R17 78H", jante_ar="7Jx17 ET43", pneu_ar="205/40 R17 80H", variantes=r"Brabus"),
    ]),
    G(P, "Forfour", "453", F453, phase="2", libelle="phase 2", source=K + "forfour/4082/w453-2014-2022/8193", tailles=[
        STD453,
        T("6Jx16 ET44", "185/50 R16 81T", jante_ar="6.5Jx16 ET40", pneu_ar="205/45 R16 83T"),
    ]),
    G(P, "Forfour", "454", Fixation(4, "114.3", "67.1", "M12 x 1,5", "VIS", None), source=K + "forfour/4082/w454-2004-2006/8192",
      tailles=[
          T("5.5Jx14 ET46", "175/65 R14 82T", variantes=r"^1\.[135]"),
          T("7Jx17 ET48", "205/40 R17 84V", jante_ar="8Jx17 ET48", pneu_ar="225/35 R17 86V", variantes=r"Brabus"),
      ]),
    G(P, "Roadster", "452", Fixation(3, "112.5", "57.1", "M12 x 1,5", "VIS", 120), source=K + "roadster/4083/w452-2003-2006/8195",
      tailles=[
          T("5Jx15 ET24", "185/55 R15 82H", jante_ar="6Jx15 ET-20", pneu_ar="185/55 R15 82H", variantes=r"^0\.7 61"),
          T("6Jx15 ET24", "205/50 R15 86H", jante_ar="7Jx15 ET-15.5", pneu_ar="205/50 R15 86H", variantes=r"^0\.7 82"),
          T("7Jx17 ET20", "205/40 ZR17 80Y", jante_ar="8Jx17 ET-15", pneu_ar="225/35 ZR17 82Y", variantes=r"Brabus"),
      ]),
    G(P, "#1", "HX11", Fixation(5, "108", "63.4", "M14 x 1,5", "VIS", 180), source=K + "1/4079/2022-now/8185", tailles=[
        T("7Jx18 ET50", "235/50 R18 101V"),
        T("8Jx19 ET48", "235/45 R19 99V"),
    ]),
]
