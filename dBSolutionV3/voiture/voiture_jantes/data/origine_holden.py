"""
Jantes d'origine — Holden (Commodore VN à ZB, Caprice / Statesman WM et WN, Cruze, Captiva, Malibu, Trax, Equinox, Acadia, Monaro, Barina, Astra, Viva).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / holden »), une page par génération : fixation
et couples jante / pneu marqués « OEM ». Les générations dont la source ne marque aucune taille « OEM »
(Commodore VK / VL, Caprice VQ à WL) ne sont pas reprises.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/holden/"
P = "Holden"
F_V = Fixation(5, "120", "69.5", "M12 x 1,5", "ECROUS", None)      # Commodore VN à VZ
F_VE = Fixation(5, "120", "66.9", "M14 x 1,5", "ECROUS", None)     # VE / VF
F_W = Fixation(5, "120", "66.9", "M14 x 1,5", "ECROUS", 170)       # Caprice WM / WN
F_ZB = Fixation(5, "115", "70.2", "M12 x 1,5", "ECROUS", 140)

JANTES = [
    # ------------------------------------------------------------------ Commodore
    G(P, "Commodore", "VN", F_V, source=K + "commodore/1892/vn-1988-1991/3648", tailles=[
        T("6Jx14 ET43", "185/75 R14", variantes=r"^3\.8"),
        T("6Jx15 ET43", "205/65 R15", variantes=r"^5\.0"),
    ]),
    G(P, "Commodore", "VP", F_V, source=K + "commodore/1892/vp-1991-1993/3649", tailles=[
        T("6Jx14 ET43", "185/75 R14", variantes=r"^3\.8"),
        T("6Jx15 ET43", "205/65 R15", variantes=r"^5\.0"),
    ]),
    G(P, "Commodore", "VR", F_V, source=K + "commodore/1892/vr-1993-1995/3650", tailles=[
        T("6Jx15 ET43", "205/65 R15"),
    ]),
    G(P, "Commodore", "VS", F_V, source=K + "commodore/1892/vs-1995-1997/3651",
      remarques="3.8 V6 Compresseur non listé par la source.", tailles=[
          T("6Jx15 ET43", "205/65 R15", variantes=r"^(3\.8 V6 200|5\.0)"),
      ]),
    G(P, "Commodore", "VT", F_V, source=K + "commodore/1892/vt-1997-2000/3652",
      remarques="5.7 : monte indiquée par la source pour les GTS / Senator 220 kW (À vérifier).", tailles=[
          T("6Jx15 ET43", "205/65 R15 92H ; 225/60 R15 96V", variantes=r"^(3\.8 V6 200|5\.0)"),
          T("7Jx16 ET48", "215/60 R16 92H ; 225/50 R16 92H", variantes=r"Compresseur"),
          T("8Jx17 ET48", "235/45 ZR17", variantes=r"^5\.7"),
      ]),
    G(P, "Commodore", "VX", F_V, source=K + "commodore/1892/vx-2000-2002/3653", tailles=[
        T("6Jx15 ET43", "205/65 R15 95H ; 225/60 R15 96V"),
    ]),
    G(P, "Commodore", "VY", F_V, source=K + "commodore/1892/vy-2002-2004/3654", tailles=[
        T("6Jx15 ET43", "205/65 R15 95H", variantes=r"^3\.8 V6 207"),
        T("7Jx15 ET43", "225/60 R15 96V", variantes=r"^3\.8 V6 207"),
        T("7Jx16 ET43", "225/55 R16 95V", variantes=r"5\.7"),
        T("8Jx17 ET41", "235/45 R17 93V", variantes=r"Compresseur|5\.7"),
    ]),
    G(P, "Commodore", "VZ", F_V, source=K + "commodore/1892/vz-2004-2007/3655", tailles=[
        T("6Jx15 ET43", "205/65 R15 95H", variantes=r"^3\.6 V6 238"),
        T("7Jx15 ET43", "205/65 R15 95H", variantes=r"^3\.6 V6 238"),
        T("7Jx16 ET43", "225/55 R16 95V", variantes=r"^3\.6 V6 238"),
        T("8Jx17 ET41", "235/45 R17 93V", variantes=r"^(3\.6 V6 HO|SS)"),
        T("8Jx18 ET41", "235/40 ZR18 91W", variantes=r"^SS"),
    ]),
    G(P, "Commodore", "VE", F_VE, source=K + "commodore/1892/ve-2006-2013/3656",
      remarques="Une seule page 2006-2013 pour les deux phases.", tailles=[
          T("7Jx16 ET43", "225/60 R16 98V", variantes=r"^(3\.6 V6 245|3\.0)"),
          T("7Jx17 ET43", "225/55 R17 97V", variantes=r"^3\."),
          T("8Jx18 ET48", "245/45 R18 96V", variantes=r"^(3\.6 V6 (HO|SIDI)|SS)"),
          T("8Jx19 ET48", "245/40 ZR19 94W", variantes=r"^SS"),
      ]),
    G(P, "Commodore", "VF", F_VE, source=K + "commodore/1892/vf-2013-2017/3657", tailles=[
        T("7Jx16 ET43", "225/60 R16 98V", variantes=r"^3\.0"),
        T("8Jx18 ET48", "235/50 ZR18 101W ; 245/45 R18 100V", variantes=r"^(3\.6|SS)"),
        T("8Jx19 ET48", "245/40 ZR19 98W", variantes=r"^SS"),
    ]),
    G(P, "Commodore", "ZB", F_ZB, source=K + "commodore/1892/zb-2018-2021/3658", tailles=[
        T("7.5Jx17 ET45", "225/55 ZR17 97W", variantes=r"^2\.0"),
        T("8.5Jx18 ET49", "245/45 ZR18 96W"),
    ]),
]

# ------------------------------------------------------------------ Caprice / Statesman (même voiture)
for _modele in ("Caprice", "Statesman"):
    _note = "" if _modele == "Caprice" else "Données de la page Caprice (même voiture). "
    JANTES += [
        G(P, _modele, "WM", F_W, source=K + "caprice/1885/wm-2006-2012/3634",
          remarques=(_note + "Une monte pour toutes les versions selon la source.").strip(), tailles=[
              T("8Jx18 ET48", "245/45 R18 96V"),
          ]),
        G(P, _modele, "WN", F_W, source=K + "caprice/1885/wn-2013-2017/3635",
          remarques=(_note + "La source marque le 19\" (8.5Jx19 ET48) sur la 6.2, absente du référentiel.").strip(), tailles=[
              T("8Jx18 ET48", "245/45 R18 96V"),
          ]),
    ]

# ================================================================== lot 2
F_105 = Fixation(5, "105", "56.5", "M12 x 1,5", "ECROUS", None)
F_115 = Fixation(5, "115", "70.3", "M12 x 1,5", "ECROUS", None)
JANTES += [
    G(P, "Cruze", "JG / JH", F_105, variantes=r"^(1\.8|1\.4)", libelle="1.8 / 1.4 Turbo (5x105)",
      source=K + "cruze/1895/jg-2008-2011/3663", remarques="JH : " + K + "cruze/1895/jh-2011-2014/3664.", tailles=[
          T("6.5Jx15 ET39", "205/65 R15 94H"),
          T("6.5Jx16 ET39", "205/60 R16 92V ; 215/60 R16 94V"),
          T("7Jx17 ET42", "215/50 R17 91V"),
      ]),
    G(P, "Cruze", "JG / JH", F_115, variantes=r"^(SRi|2\.0)", libelle="SRi / 2.0 VCDi (5x115)",
      source=K + "cruze/1895/jh-2011-2014/3664", tailles=[
          T("6.5Jx16 ET41", "205/60 R16 92V", variantes=r"^2\.0"),
          T("7Jx17 ET44", "225/50 R17 94V", variantes=r"^2\.0"),
          T("7Jx17 ET41", "225/50 R17 94V", variantes=r"^SRi"),
          T("8Jx18 ET40", "235/45 ZR18 94W", variantes=r"^SRi"),
      ]),
    G(P, "Captiva", "CG", Fixation(5, "115", "70.5", "M12 x 1,5", "ECROUS", 140), source=K + "captiva-7/1888/cg-2006-2015/3639",
      remarques="Alésage 70.2 mm sur la 2.4 selon la source.", tailles=[
          T("6.5Jx16 ET46", "215/70 R16 105T", variantes=r"^2\.0"),
          T("7Jx17 ET46", "235/60 R17"),
          T("7Jx18 ET46", "235/55 R18 103H", variantes=r"^(2\.2|3\.2)"),
      ]),
    G(P, "Malibu", "EM", Fixation(5, "120", "67.4", "M14 x 1,5", "ECROUS", None), source=K + "malibu/1900/v300-2013-2017/3672", tailles=[
        T("7Jx17 ET41", "225/55 R17 97V"),
        T("8Jx18 ET42", "245/45 R18 100V"),
    ]),
    G(P, "Trax", "TJ", Fixation(5, "105", "56.6", "M12 x 1,5", "ECROUS", 140), source=K + "trax/1908/tj-2013-2016/3684",
      remarques="Restylage 2016 : " + K + "trax/1908/tj-2016-2021/3685.", tailles=[
          T("6.5Jx16 ET38", "205/70 R16 97H ; 215/65 R16 97H"),
          T("7Jx17 ET38", "215/60 R17 96H"),
          T("7Jx18 ET38", "215/55 R18 95H"),
      ]),
    G(P, "Equinox", "EQ", Fixation(5, "115", "70.3", "M12 x 1,5", "ECROUS", 140), source=K + "equinox/1896/eq-2017-2021/3666", tailles=[
        T("7Jx17 ET41", "225/65 R17 102V", variantes=r"^1\.5"),
        T("7Jx18 ET43", "225/60 R18 100V"),
        T("7.5Jx19 ET46", "235/50 R19 99V"),
    ]),
    G(P, "Acadia", "AC", Fixation(6, "120", "66.9", "M14 x 1,5", "ECROUS", 190), source=K + "acadia/1877/c1xx-2018-2021/3609", tailles=[
        T("7.5JJx18 ET50", "235/65 R18 106H"),
        T("8JJx20 ET50", "235/55 R20 102H"),
    ]),
    G(P, "Monaro", "V2", F_V, source=K + "monaro/1901/v2-2001-2003/3673",
      remarques="CV6 : la source indique la 3.8 compresseur 171 kW (À vérifier). CV8-Z : page VZ " + K + "monaro/1901/vz-2004-2006/3674.", tailles=[
          T("8Jx17 ET48", "235/45 ZR17 93W", variantes=r"^CV6"),
          T("8Jx18 ET48", "235/40 ZR18 91W", variantes=r"^CV8"),
      ]),
]

# ================================================================== lot 3
# Barina SB / XC, Astra TR / TS / AH, Vectra : la source ne marque aucune taille « OEM » (non repris).
F_105_140 = Fixation(5, "105", "56.6", "M12 x 1,5", "ECROUS", 140)
JANTES += [
    G(P, "Barina", "TK", Fixation(4, "100", "56.6", "M12 x 1,5", "ECROUS", 120), source=K + "barina/1883/tk-2005-2008/3622",
      remarques="Restylage 2008 : " + K + "barina/1883/tk-2008-2011/3623.", tailles=[
          T("6Jx15 ET45", "185/55 R15 82V"),
      ]),
    G(P, "Barina", "TM", F_105_140, source=K + "barina/1883/tm-2011-2016/3624",
      remarques="16\" : restylage 2016 (" + K + "barina/1883/tm-2016-2018/3625).", tailles=[
          T("6Jx15 ET39", "195/65 R15 91H", variantes=r"^1\.6"),
          T("6Jx16 ET39", "205/55 R16 91H", variantes=r"^1\.6"),
          T("6.5Jx17 ET41.5", "205/50 R17 89H"),
      ]),
    G(P, "Astra", "BK", F_105_140, source=K + "astra/1880/bk-bl-2016-2020/3616", tailles=[
        T("7Jx16 ET41", "205/55 R16 91V", variantes=r"^1\.4"),
        T("7.5Jx17 ET44", "225/45 R17 91V"),
        T("7.5Jx18 ET44", "225/40 ZR18 92W", variantes=r"^RS"),
    ]),
    G(P, "Viva", "JF", Fixation(4, "114.3", "56.6", "M12 x 1,5", "ECROUS", None), source=K + "viva/1911/jf-2005-2009/3694", tailles=[
        T("6Jx15 ET44", "195/55 R15 85V"),
    ]),
]
