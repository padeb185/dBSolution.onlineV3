"""
Jantes d'origine — groupe Volkswagen, lot 2 : VW Tiguan, Touran, T-Roc ; Skoda Octavia ; Seat Leon.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed »), une page par génération
(marché européen) : fixation et couples jante / pneu marqués « OEM ». Matière non indiquée.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/"


def vag(trous=5, entraxe="112", couple=None):
    return Fixation(trous, entraxe, "57.1", "M14 x 1,5", "VIS", couple)


JANTES = [
    # ------------------------------------------------------------------ TIGUAN
    G("Volkswagen", "Tiguan", "5N", vag(couple=140), annees=(2007, 2010),
      source=K + "volkswagen/tiguan/4751/5n-2007-2011/9856", tailles=[
          T("6.5Jx16 ET33", "215/65 R16 98H"),
      ]),
    G("Volkswagen", "Tiguan", "5N", vag(couple=140), annees=(2011, 2016), libelle="phase 2",
      source=K + "volkswagen/tiguan/4751/5n-2011-2017/9857", tailles=[
          T("6.5Jx16 ET33", "215/65 R16 98H / 98V"),
      ]),
    G("Volkswagen", "Tiguan", "AD1", vag(couple=140), annees=(2016, 2019),
      source=K + "volkswagen/tiguan/4751/ad-bw-2016-2021/9858", tailles=[
          T("7Jx17 ET40", "215/65 R17 99V", kw=(96, 110, 85, 140, 176)),
          T("7Jx18 ET43", "235/55 R18 100V", kw=(96, 110, 85, 140, 176)),
      ]),
    G("Volkswagen", "Tiguan", "AD1", vag(couple=140), annees=(2020, 2024), libelle="phase 2",
      source=K + "volkswagen/tiguan/4751/ad-bw-2020-2024/9860", tailles=[
          T("7Jx17 ET40", "215/65 R17 99V", kw=(180, 96, 110, 90)),
          T("7Jx18 ET43", "235/55 R18 100V", kw=(180, 96, 110, 90, 147, 140)),
          T("7Jx19 ET43", "235/50 R19 99V", kw=(147, 180)),
          T("8.5Jx21 ET38", "255/35 ZR21 98Y", kw=(235,)),
      ]),
    G("Volkswagen", "Tiguan", "CT1", vag(), source=K + "volkswagen/tiguan/4751/2024-now/9861",
      remarques="Déport non indiqué par la source.", tailles=[
          T("7Jx17", "215/65 R17 99V", kw=(195, 110, 96)),
          T("7.5Jx18", "235/55 R18 100V", kw=(215, 142)),
      ]),
    # ------------------------------------------------------------------ TOURAN
    G("Volkswagen", "Touran", "1T", vag(couple=120), annees=(2003, 2005),
      source=K + "volkswagen/touran/4757/1t-2003-2006/9874", tailles=[
          T("6.5Jx15 ET50", "195/65 R15 91H", kw=(85, 75, 77, 66, 74)),
          T("6.5Jx16 ET50", "205/55 R16 91H / 91V", kw=(85, 75, 77, 66, 74, 110, 100)),
      ]),
    G("Volkswagen", "Touran", "1T", vag(couple=120), annees=(2006, 2009), libelle="phase 2",
      source=K + "volkswagen/touran/4757/1t-2006-2010/9875", tailles=[
          T("6.5Jx15 ET50", "195/65 R15 91H", kw=(103, 125, 77, 66, 80)),
          T("6.5Jx16 ET50", "205/55 R16 91H / 91V", kw=(103, 125, 75, 77, 66, 80)),
      ]),
    G("Volkswagen", "Touran", "1T", vag(couple=120), annees=(2010, 2016), libelle="phase 3",
      source=K + "volkswagen/touran/4757/1t-2010-2016/9876", tailles=[
          T("6Jx15 ET47", "185/70 R15 ; 195/65 R15 95H", kw=(77, 125, 103, 66)),
          T("6.5Jx16 ET50", "205/55 R16 91H / 94V", kw=(77, 125, 103, 66, 130)),
      ]),
    G("Volkswagen", "Touran", "5T", vag(), annees=(2015, 2020),
      source=K + "volkswagen/touran/4757/5t-2015-2021/9877", tailles=[
          T("6.5Jx16 ET48", "205/60 R16 96V", kw=(81, 85, 90, 110, 132, 140)),
      ]),
    G("Volkswagen", "Touran", "5T", vag(), annees=(2021, 2030), libelle="phase 2",
      source=K + "volkswagen/touran/4757/5t-2021-now/9878", tailles=[
          T("6.5Jx16 ET48", "205/60 R16 96V"),
          T("6.5Jx17 ET52", "215/55 ZR17 94W"),
          T("7Jx18 ET52", "225/45 ZR18 95W"),
      ]),
    # ------------------------------------------------------------------ T-ROC
    G("Volkswagen", "T-Roc", "A1", vag(), annees=(2017, 2021),
      source=K + "volkswagen/t-roc/4741/a11-ac7-2017-2022/9840", tailles=[
          T("6Jx16 ET43", "205/60 R16 92H", kw=(85, 81, 110, 140)),
          T("6.5Jx16 ET43", "215/60 R16 95V", kw=(85, 81, 110, 140)),
          T("7Jx17 ET45", "215/55 R17 94V", kw=(85, 81, 110, 140)),
          T("7Jx18 ET45", "215/50 ZR18 92W", kw=(221,)),
      ]),
    G("Volkswagen", "T-Roc", "A1", vag(), annees=(2022, 2025), libelle="phase 2",
      source=K + "volkswagen/t-roc/4741/a11-ac7-2021-now/9841", tailles=[
          T("6.5Jx16 ET45", "215/60 R16 95V", kw=(85,)),
          T("6.5Jx16 ET43", "215/60 R16 95V", kw=(81, 110, 85)),
          T("7Jx17 ET45", "215/55 R17 94V", kw=(140,)),
          T("7Jx18 ET45", "215/50 ZR18 92W", kw=(221,)),
          T("8Jx19 ET47", "235/40 ZR19 96Y", kw=(221,)),
      ]),
    # ------------------------------------------------------------------ SKODA OCTAVIA
    G("Skoda", "Octavia", "1U", vag(5, "100"), source=K + "skoda/octavia/4059/mk1-a4-1u-1996-2004/8145", tailles=[
        T("6Jx14 ET38", "175/80 R14 89S", kw=(55, 75, 74, 51)),
        T("6Jx15 ET38", "195/65 R15 88T / 88H", kw=(75, 74, 55, 81, 92)),
        T("6.5Jx15 ET42", "205/60 R15 88H", kw=(85,)),
        T("6.5Jx16 ET42", "205/55 R16 88H", kw=(110,)),
    ]),
    G("Skoda", "Octavia", "1Z", vag(), source=K + "skoda/octavia/4059/mk2-a5-1z-2005-2012/8146", tailles=[
        T("6Jx15 ET47", "195/65 R15 92H", kw=(59, 75, 77, 85)),
        T("6.5Jx15 ET50", "205/60 R15 92H", kw=(77,)),
        T("6.5Jx16 ET50", "205/55 R16 91V", kw=(90, 103, 110, 112, 118)),
        T("7Jx17 ET54", "225/45 ZR17 91W", kw=(125, 147)),
    ]),
    G("Skoda", "Octavia", "5E", vag(couple=120), annees=(2013, 2016),
      source=K + "skoda/octavia/4059/mk3-a7-5e-2013-2017/8147", tailles=[
          T("6Jx15 ET43", "195/65 R15 91H", kw=(85, 63, 77, 81, 66)),
          T("6Jx16 ET48", "205/55 R16 91H / 91V", kw=(85, 63, 77, 81, 103, 110, 66, 132)),
          T("6.5Jx16 ET46", "205/55 R16 91H / 91V", kw=(85, 63, 81, 103, 66, 110, 77, 132)),
          T("7Jx17 ET49", "225/45 ZR17 91Y", kw=(132, 110, 135)),
          T("7.5Jx18 ET51", "225/40 ZR18 92Y", kw=(135, 162, 169)),
      ]),
    G("Skoda", "Octavia", "5E", vag(couple=120), annees=(2017, 2020), libelle="phase 2",
      source=K + "skoda/octavia/4059/mk3-a7-5e-2017-2022/8148", tailles=[
          T("6Jx15 ET43", "195/65 R15 91H", kw=(81,)),
          T("6Jx16 ET48", "205/55 R16 91H", kw=(63, 66, 81, 85, 96, 110, 132)),
          T("6.5Jx16 ET46", "205/55 R16 91V", kw=(63, 66, 81, 85, 96, 110, 132)),
          T("7Jx17 ET49", "225/45 ZR17 91Y", kw=(110, 132, 140)),
          T("7.5Jx17 ET51", "225/45 ZR17 91Y", kw=(135,)),
          T("7.5Jx18 ET51", "225/40 ZR18 92Y", kw=(135, 169, 180)),
      ]),
    G("Skoda", "Octavia", "NX", vag(couple=140), annees=(2020, 2023),
      source=K + "skoda/octavia/4059/mk4-a8-nx-2020-2024/8149", tailles=[
          T("6.5Jx16 ET46", "205/60 R16 92V", kw=(81, 110, 96, 85)),
          T("7Jx16 ET46", "205/60 R16 92V", kw=(81, 110, 96, 85)),
          T("7Jx17 ET46", "205/55 R17 91V", kw=(81, 110, 150, 96, 85, 140)),
          T("7.5Jx18 ET48", "225/45 ZR18 91W", kw=(180, 147, 140)),
      ]),
    G("Skoda", "Octavia", "NX", vag(couple=140), annees=(2024, 2030), libelle="phase 2",
      source=K + "skoda/octavia/4059/mk4-a8-nx-2024-now/8150", tailles=[
          T("6.5Jx16 ET46", "205/60 R16 92V", kw=(85,)),
          T("7Jx16 ET46", "205/60 R16 92V", kw=(85,)),
          T("7Jx17 ET46", "205/55 R17 91V", kw=(85, 110)),
          T("7.5Jx18 ET48", "225/45 ZR18 91W", kw=(110, 195)),
      ]),
    # ------------------------------------------------------------------ SEAT LEON
    G("SEAT", "Leon", "1M", vag(5, "100", 120), source=K + "seat/leon/4021/mk1-1m-1999-2005/8088", tailles=[
        T("6Jx14 ET38", "175/80 R14 85S / 85H / 85R", kw=(55, 74, 50)),
        T("6Jx15 ET38", "195/65 R15 91H / 85H / 91V", kw=(77, 92, 74, 81, 96, 110)),
        T("6.5Jx16 ET42", "205/55 R16 91V ; 205/55 ZR16 86W", kw=(92, 110, 132)),
        T("6.5Jx16 ET38", "205/55 R16 91V ; 205/55 ZR16 91W", kw=(110, 96, 150)),
        T("7Jx17 ET38", "225/45 R17 91H", kw=(154, 165)),
        T("7.5Jx17 ET38", "225/45 ZR17 91W", kw=(154, 165)),
        T("7.5Jx18 ET38", "225/40 ZR18 92Y ; 225/40 R18 91H", kw=(165,)),
    ]),
    G("SEAT", "Leon", "1P", vag(couple=120), source=K + "seat/leon/4021/mk2-1p-2005-2012/8089", tailles=[
        T("6Jx15 ET47", "195/65 R15 91H / 91V", kw=(77, 63, 92, 75, 66, 103)),
        T("6.5Jx15 ET50", "195/65 R15 91H / 91V", kw=(77, 63, 103)),
        T("6Jx16 ET50", "205/55 R16 91V / 91H ; 205/50 R16 91V", kw=(92, 75, 118, 77, 66, 125, 136, 147, 110)),
        T("6.5Jx16 ET50", "205/55 R16 91V / 91H ; 205/55 ZR16 91W", kw=(118, 110, 103, 125, 136, 147, 155)),
        T("7Jx17 ET54", "225/45 R17 91V ; 225/45 ZR17 91W", kw=(103, 125, 136, 147, 155)),
        T("7.5Jx18 ET51", "225/40 R18 92V / 91V ; 225/40 ZR18 91W / 91Y", kw=(177, 195)),
    ]),
    G("SEAT", "Leon", "5F", vag(couple=120), source=K + "seat/leon/4021/mk3-5f-2012-2020/8090", tailles=[
        T("6Jx15 ET43", "195/65 R15 91H", kw=(63, 66, 77, 81, 85, 96)),
        T("6Jx16 ET48", "205/55 R16 91V / 91H", kw=(90, 92, 105)),
        T("6.5Jx16 ET46", "205/55 R16 91V", kw=(85, 96, 103, 110, 132, 135)),
        T("7Jx17 ET49", "205/50 R17 93V ; 225/45 ZR17 91W", kw=(96, 110, 140)),
        T("7.5Jx18 ET51", "225/40 ZR18 92Y", kw=(195, 206)),
        T("8Jx19 ET50", "235/35 ZR19 91Y", kw=(213, 221, 228)),
    ]),
    G("SEAT", "Leon", "KL", vag(couple=140), source=K + "seat/leon/4021/mk4-kl-2020-now/8091", tailles=[
        T("6Jx15 ET43", "195/65 R15 91H", kw=(66,)),
        T("6.5Jx16 ET46", "205/55 R16 91V", kw=(66, 81, 85, 96, 110)),
        T("7Jx16 ET43", "205/55 R16 91V", kw=(81, 85, 96, 110, 140)),
        T("7.5Jx17 ET46", "225/45 ZR17 91W", kw=(140, 150)),
    ]),
]
