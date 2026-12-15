"""
Jantes d'origine — Saab (900 classique, 9000, 900 NG, 9-3 I, 9-3 II, 9-5 I, 9-5 II, 9-4X).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / saab »), une page par génération : fixation
(entraxe, alésage, filetage, vis, couple) et montes marquées « OEM » (sans distinction avant / arrière).
Non repris : 92, 93, 95, 96, 99, 90 et Sonett (absents de la source) ; 9-2X, 9-3X, 9-7X (absents du référentiel).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/saab/"
P = "Saab"
F4_108 = Fixation(4, "108", "65.1", "M14 x 1,5", "VIS", None)
F5_110 = Fixation(5, "110", "65.1", "M12 x 1,5", "VIS", 110)
F5_110_N = Fixation(5, "110", "65.1", "M12 x 1,5", "VIS", None)

JANTES = [
    G(P, "900", "900 classique", F4_108, source=K + "900/3998/og-1987-1993/8046",
      remarques="Montes de la page 1987-1993 ; page 1979-1987 (900/3998/og-1979-1987/8045) non consultée.", tailles=[
          T("5.5Jx15 ET40", "185/65 R15 87T"),
          T("6Jx15 ET33", "195/60 R15 88V", variantes=r"Turbo"),
      ]),
    G(P, "9000", "9000", F4_108, source=K + "9000/3999/1984-1998/8048",
      remarques="Autres pneus d'origine sur 6Jx15 ET33 : 195/65 VR15 ou 205/60 ZR15 selon la version.", tailles=[
          T("5.5Jx15 ET44", "185/65 R15", variantes=r"^(i 2\.0|2\.3 150)"),
          T("6Jx15 ET33", "195/65 R15"),
          T("6.5Jx16 ET22", "205/55 ZR16", variantes=r"(Turbo 2\.0|Turbo 200|Aero|V6)"),
      ]),
    G(P, "900", "900 NG", F5_110_N, source=K + "900/3998/ng-1994-1998/8047",
      remarques="2.0 133 : pneu d'origine 185/65 R15 88H.", tailles=[
          T("6Jx15 ET49", "195/60 R15 88V"),
      ]),
    G(P, "9-3", "9-3 I", F5_110_N, variantes=r"^2\.0", source=K + "9-3/3993/ys3d-1998-2003/8036",
      remarques="2.3 150 absent de la page source.", tailles=[
          T("6Jx15 ET41", "185/65 R15 91S", hp=(128, 148)),
          T("6.5Jx16 ET41", "205/50 R16 93H", hp=(148, 182)),
      ]),
    G(P, "9-3", "9-3 I", Fixation(5, "110", "65.1", "M14 x 1,5", "VIS", None), variantes=r"(TiD|Viggen)", libelle="TiD / Viggen",
      source=K + "9-3/3993/ys3d-1998-2003/8036", tailles=[
          T("6Jx15 ET41", "185/65 R15 91S", variantes=r"TiD"),
          T("6.5Jx15 ET41", "195/60 R15 91T", variantes=r"TiD"),
          T("7Jx17 ET45", "215/45 ZR17 91W", variantes=r"Viggen"),
      ]),
    G(P, "9-3", "9-3 II", F5_110, phase="1", libelle="phase 1", source=K + "9-3/3993/ys3f-2003-2007/8037",
      remarques="Autres pneus d'origine en 15 pouces : 205/65 R15 94H, 215/60 R15 94H.", tailles=[
          T("6.5Jx15 ET41", "195/65 R15 91H", hp=(121, 148, 118, 173, 123)),
          T("6.5Jx16 ET41", "215/55 R16 93H", variantes=r"(TiD|^2\.0)"),
          T("7Jx17 ET41", "225/45 R17 94V", hp=(207,)),
          T("7.5Jx17 ET41", "235/45 R17 94V", hp=(247,)),
      ]),
    G(P, "9-3", "9-3 II", F5_110, phase="2", libelle="phase 2", source=K + "9-3/3993/ys3f-2008-2014/8038",
      remarques="1.9 TTiD 180 : pneu d'origine 225/50 R17 94V.", tailles=[
          T("6.5Jx16 ET41", "215/55 R16 93H", hp=(118, 148, 173, 207)),
          T("7Jx17 ET41", "225/45 R17 94V", hp=(173, 178)),
          T("7.5Jx17 ET41", "235/45 R17 94V", hp=(207, 276)),
      ]),
    G(P, "9-5", "9-5 I", F5_110, phase="1", libelle="phase 1", source=K + "9-5/3996/ys3e-1997-2005/8041",
      remarques="2.3 T 220 absent de la page source.", tailles=[
          T("6Jx15 ET49", "205/65 R15 93H", hp=(148, 118)),
          T("6.5Jx16 ET49", "215/55 R16 93H", hp=(168, 182)),
          T("7Jx17 ET49", "225/45 R17 94V", hp=(227, 247, 197, 173)),
      ]),
    G(P, "9-5", "9-5 I", F5_110, phase="2", libelle="phase 2", source=K + "9-5/3996/ys3e-2005-2009/8042", tailles=[
        T("6Jx15 ET49", "205/65 R15 93H", hp=(148,)),
        T("6.5Jx16 ET49", "215/55 R16 93H", hp=(148, 182)),
        T("7Jx17 ET49", "225/45 R17 94V", hp=(182, 256)),
        T("7.5Jx17 ET47", "235/45 ZR17 94W", hp=(256,)),
    ]),
    G(P, "9-5", "9-5 II", Fixation(5, "120", "66.9", "M14 x 1,5", "ECROUS", 150), source=K + "9-5/3996/ys3g-2010-2012/8043",
      tailles=[
          T("7Jx16 ET41", "225/60 R16 98V", hp=(177, 158)),
          T("7Jx17 ET41", "225/55 ZR17 97W", hp=(177, 158, 188)),
          T("7Jx17 ET49", "225/55 ZR17 97W", hp=(217,)),
          T("8Jx18 ET45", "245/45 ZR18 98W", hp=(217, 188)),
          T("8.5Jx19 ET45", "245/40 ZR19 98W", hp=(296,)),
      ]),
    G(P, "9-4X", "9-4X", Fixation(6, "120", "66.9", "M14 x 1,5", "VIS", None), source=K + "9-4x/3995/2011-2011/8040",
      remarques="Fixation par vis indiquée par la source pour le 2.8T.", tailles=[
          T("8Jx18 ET53", "235/65 R18 106H"),
      ]),
]
