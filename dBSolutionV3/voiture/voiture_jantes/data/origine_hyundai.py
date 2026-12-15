"""
Jantes d'origine — Hyundai et Hyundai N (i10, i20, Bayon, i30, Kona, Tucson, ix35, ix20, Ioniq, Ioniq 5, Ioniq 6, Santa Fe, Getz, i40, Matrix, Trajet, Accent, Atos, Coupé, Elantra, Lantra, Sonata, Veloster, Nexo, Staria, Palisade, modèles N).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / hyundai »), une page par génération : fixation
(entraxe, alésage, filetage, type ; couple non indiqué par la source) et couples jante / pneu marqués « OEM »,
puissances en kW. Matière non indiquée par la source.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/hyundai/"
P = "Hyundai"
PN = "Hyundai N"
F4 = Fixation(4, "100", "54.1", "M12 x 1,5", "ECROUS", None)
F5 = Fixation(5, "114.3", "67.1", "M12 x 1,5", "ECROUS", None)
F4_114 = Fixation(4, "114.3", "67.1", "M12 x 1,5", "ECROUS", None)

JANTES = [
    # ------------------------------------------------------------------ i10
    G(P, "i10", "PA", F4, phase="1", source=K + "i10/2170/pa-2008-2011/4447", tailles=[
        T("4Jx13 ET46", "155/70 R13 75T", kw=(49,)),
        T("5Jx14 ET46", "175/60 R14 79H", kw=(55, 57)),
    ]),
    G(P, "i10", "PA", F4, phase="2", libelle="phase 2", source=K + "i10/2170/pa-2011-2013/4448", tailles=[
        T("4Jx13 ET46", "155/70 R13 75T"),
    ]),
    G(P, "i10", "IA", F4, source=K + "i10/2170/ia-2013-2016/4449",
      remarques="Mêmes montes sur la page 2016-2019 (" + K + "i10/2170/ia-2016-2019/4450).", tailles=[
          T("4.5Jx13 ET35", "155/70 R13 75T", kw=(49,)),
          T("5.5Jx14 ET47", "175/65 R14 86T", kw=(64,)),
      ]),
    G(P, "i10", "AC3", F4, phase="1", source=K + "i10/2170/ac3-2019-2023/4451", tailles=[
        T("5.5Jx14 ET42", "175/65 R14 86T", kw=(49,)),
        T("6Jx15 ET48", "185/55 R15 86H", kw=(49, 62)),
        T("6.5Jx16 ET48", "195/45 R16 84H ; 195/45 R16 84V ; 195/45 R16 87V", kw=(49, 62, 74)),
    ]),
    G(P, "i10", "AC3", F4, phase="2", libelle="phase 2", source=K + "i10/2170/ac3-2023-now/4452", tailles=[
        T("5.5Jx14 ET42", "175/65 R14 86T", kw=(46,)),
        T("6Jx15 ET48", "185/55 R15 86H", kw=(46, 58)),
        T("6.5Jx16 ET48", "195/45 R16 84H ; 195/45 R16 84V ; 195/45 R16 87V", kw=(46, 58, 66)),
    ]),
    # ------------------------------------------------------------------ i20
    G(P, "i20", "PB", F4, phase="1", source=K + "i20/2171/pb-2008-2012/4453", tailles=[
        T("5Jx14 ET45", "175/70 R14 84T", kw=(57, 66, 74, 85, 94)),
        T("5.5Jx14 ET46", "175/70 R14 84T", kw=(93,)),
    ]),
    G(P, "i20", "PB", F4, phase="2", libelle="phase 2", source=K + "i20/2171/pb-2012-2015/4454", tailles=[
        T("5.5Jx14 ET46", "175/70 R14 84T"),
    ]),
    G(P, "i20", "GB", F4, phase="1", source=K + "i20/2171/gb-2014-2018/4455", tailles=[
        T("6Jx15 ET47", "185/65 R15 88T"),
        T("6Jx16 ET50", "195/55 R16 87H"),
    ]),
    G(P, "i20", "GB", F4, phase="2", libelle="phase 2", source=K + "i20/2171/gb-2018-2020/4456", tailles=[
        T("5.5Jx14 ET46", "185/70 R14 88T", kw=(55, 62)),
        T("6Jx15 ET47", "185/65 R15 88T"),
        T("6Jx16 ET50", "195/55 R16 87H"),
    ]),
    G(P, "i20", "BC3", F4, source=K + "i20/2171/bc3-bi3-2020-2023/4457",
      remarques="Mêmes montes sur la page 2023+ (" + K + "i20/2171/bc3-bi3-2023-now/4458).", tailles=[
          T("6Jx15 ET47", "185/65 R15 88H"),
          T("6Jx16 ET50", "195/55 R16 87H"),
      ]),
    G(P, "Bayon", "BC3 CUV", F4, phase="1", source=K + "bayon/2152/bc3-2021-2024/4387", tailles=[
        T("6Jx15 ET47", "185/65 R15 88H", kw=(62, 73)),
        T("6Jx16 ET50", "195/55 R16 87H"),
    ]),
    G(P, "Bayon", "BC3 CUV", F4, phase="2", libelle="phase 2", source=K + "bayon/2152/bc3-2024-now/4388", tailles=[
        T("6Jx15 ET47", "185/65 R15 88H", kw=(58,)),
        T("6Jx16 ET50", "195/55 R16 87H"),
    ]),
    # ------------------------------------------------------------------ i30
    G(P, "i30", "FD", F5, source=K + "i30/2173/fd-2007-2012/4460",
      remarques="Mêmes montes pour toutes les versions selon la source.", tailles=[
          T("5.5Jx15 ET47", "185/65 R15 88H ; 195/65 R15 91H"),
          T("6Jx16 ET50", "205/55 R16 91H"),
      ]),
    G(P, "i30", "GD", F5, source=K + "i30/2173/gd-2012-2017/4461", tailles=[
        T("6Jx15 ET46", "195/65 R15 91H", kw=(73, 74, 99)),
        T("6.5Jx16 ET50", "205/55 R16 91H", kw=(66, 99, 94, 100)),
    ]),
    G(P, "i30", "PD", F5, phase="1", source=K + "i30/2173/pd-2017-2020/4462", tailles=[
        T("6Jx15 ET46", "195/65 R15 91H", kw=(88, 73, 70, 81, 85)),
        T("6.5Jx16 ET48", "205/55 R16 91H", kw=(73, 103, 100, 120)),
        T("6.5Jx16 ET50", "205/55 R16 91H", kw=(70, 81, 85)),
        T("7Jx17 ET51", "225/45 ZR17 91W", kw=(150,)),
    ]),
    G(P, "i30", "PD", F5, phase="2", libelle="phase 2", source=K + "i30/2173/pd-2020-2024/4463", tailles=[
        T("6Jx15 ET46", "195/65 R15 91H", kw=(88, 81)),
        T("6.5Jx16 ET48", "205/55 R16 91H", kw=(85, 100)),
        T("7.5Jx18 ET53", "225/40 ZR18 92Y", kw=(117,)),
    ]),
    G(P, "i30", "PD", F5, phase="3", libelle="phase 3", source=K + "i30/2173/pd-2024-now/4464", tailles=[
        T("6Jx15 ET46", "195/65 R15 91H", kw=(74,)),
        T("7.5Jx18 ET53", "225/40 ZR18 92Y", kw=(103,)),
    ]),
    # ================================================================== lot 2
    # ------------------------------------------------------------------ Kona
    G(P, "Kona", "OS", F5, phase="1", source=K + "kona/2184/os-2017-2021/4484", tailles=[
        T("6.5Jx16 ET44", "205/60 R16 92H", kw=(88, 85, 104)),
        T("7Jx17 ET50", "215/55 R17 94V ; 215/50 R17 94V", kw=(100, 150, 130)),
        T("7.5Jx18 ET52", "235/45 R18 94V", kw=(100, 130)),
    ]),
    G(P, "Kona", "OS", F5, phase="2", libelle="phase 2", source=K + "kona/2184/os-2020-2023/4485", tailles=[
        T("6.5Jx16 ET44", "205/60 R16 92H", kw=(88, 100, 104)),
        T("7Jx17 ET50", "215/55 R17 94V", kw=(100, 104, 150)),
        T("7.5Jx18 ET52", "235/45 R18 94V", kw=(100, 146)),
    ]),
    # ------------------------------------------------------------------ Tucson / ix35
    G(P, "Tucson", "JM", F5, source=K + "tucson/2200/jm-2004-2010/4531", tailles=[
        T("6.5Jx16 ET46", "215/65 R16"),
        T("7Jx17 ET42", "235/55 R17", kw=(129,)),
    ]),
    G(P, "ix35", "LM", F5, phase="1", source=K + "ix35/2182/lm-2009-2013/4477", tailles=[
        T("6.5Jx16 ET45", "215/70 R16 100H", kw=(99, 85)),
        T("6.5Jx17 ET48", "225/60 R17 99H", kw=(135, 100, 120)),
    ]),
    G(P, "ix35", "LM", F5, phase="2", libelle="phase 2", source=K + "ix35/2182/lm-2013-2018/4478", tailles=[
        T("6.5Jx16 ET48", "215/70 R16 100H", kw=(99, 85)),
        T("6.5Jx17 ET51", "225/60 R17 99H", kw=(99, 85, 135, 100, 122)),
        T("7Jx18 ET51", "225/55 R18 98H", kw=(85,)),
        T("6.5Jx18 ET51", "225/55 R18 98H", kw=(135, 122)),
    ]),
    G(P, "ix35 Fuel Cell", "LM FCEV", F5, source=K + "ix35/2182/lm-2013-2018/4478", tailles=[
        T("6.5Jx17 ET51", "225/60 R17 99H"),
        T("6.5Jx18 ET51", "225/55 R18 98H"),
    ]),
    G(P, "Tucson", "TL", F5, phase="1", source=K + "tucson/2200/tl-2015-2018/4533", tailles=[
        T("6.5Jx16 ET45", "215/70 R16 100H", kw=(97, 130, 85, 100)),
        T("7Jx17 ET51", "225/60 R17 99V ; 225/60 R17 99H", kw=(130, 104, 136)),
    ]),
    G(P, "Tucson", "TL", F5, phase="2", libelle="phase 2", source=K + "tucson/2200/tl-2018-2021-cf/4535", tailles=[
        T("6.5Jx16 ET45", "215/70 R16 100H", kw=(97, 130)),
        T("7Jx17 ET51", "225/60 R17 99V ; 225/60 R17 99H", kw=(85, 100, 97, 130)),
        T("7Jx18 ET51", "225/55 R18 98V", kw=(85, 100, 130, 135)),
        T("7.5Jx19 ET53", "245/45 R19 98H", kw=(135,)),
    ]),
    G(P, "Tucson", "NX4", F5, phase="1", source=K + "tucson/2200/nx4-2021-2024/4536", tailles=[
        T("7Jx17 ET43.5", "215/65 R17 103H ; 215/65 R17 103V", kw=(85, 100, 110, 132, 169)),
        T("7.5Jx18 ET51", "235/55 R18 104H ; 235/55 R18 104V", kw=(85, 100, 132, 169, 195)),
        T("7.5Jx19 ET51", "235/50 R19 103H ; 235/50 R19 103V", kw=(100, 132, 169, 195)),
    ]),
    G(P, "Tucson", "NX4", F5, phase="2", libelle="phase 2", source=K + "tucson/2200/nx4-2024-now/4537", tailles=[
        T("7Jx17 ET43.5", "215/65 R17 103V", kw=(100, 118, 158)),
        T("7.5Jx18 ET51", "235/55 R18 104V", kw=(100, 158, 185)),
        T("7.5Jx19 ET51", "235/50 R19 103V", kw=(100, 158, 185)),
    ]),
    # ------------------------------------------------------------------ ix20 / Ioniq
    G(P, "ix20", "JC", F5, source=K + "ix20/2246/jc-2010-2015/4625",
      remarques="Mêmes montes pour toutes les versions selon la source.", tailles=[
          T("6Jx15 ET48", "195/65 R15 91H"),
          T("6Jx16 ET51", "205/55 R16 91H"),
          T("6.5Jx17 ET54", "205/50 R17 89V"),
      ]),
    G(P, "Ioniq", "AE", F5, phase="1", source=K + "ioniq/2245/ae-2016-2020/4623", tailles=[
        T("6Jx15 ET46", "195/65 R15 91T", kw=(104,)),
        T("6.5Jx16 ET50", "205/55 R16 91H", kw=(104, 88)),
        T("7Jx17 ET53", "225/45 R17 91V", kw=(104,)),
    ]),
    G(P, "Ioniq", "AE", F5, phase="2", libelle="phase 2", source=K + "ioniq/2245/ae-2020-2023/4624", tailles=[
        T("6.5Jx16 ET50", "205/55 R16 91H (Plug-in) ; 205/60 R16 92H (Electric)", variantes=r"^Plug-in|^Electric"),
        T("7Jx17 ET53", "225/45 R17 91V", variantes=r"^Hybrid"),
    ]),
    G(P, "Ioniq 5", "NE", F5, phase="1", source=K + "ioniq-5/2179/ne-2021-2024/4473", tailles=[
        T("7.5Jx19 ET49.5", "235/55 ZR19 105W", kw=(125, 160)),
        T("8.5Jx20 ET50", "255/45 ZR20 105W", kw=(125, 160, 225)),
    ]),
    G(P, "Ioniq 5", "NE", F5, phase="2", libelle="phase 2", source=K + "ioniq-5/2179/ne-2024-now/4474", tailles=[
        T("7.5Jx19 ET49.5", "235/55 ZR19 105W", kw=(125, 168, 239)),
        T("8Jx19 ET50", "235/55 ZR19 105W", kw=(125, 168, 239)),
        T("8.5Jx20 ET50", "255/45 ZR20 105W"),
        T("8.5Jx20 ET54.5", "255/45 ZR20 105W"),
    ]),
    G(P, "Ioniq 6", "CE", F5, source=K + "ioniq-6/2181/ce-2022-now/4476", tailles=[
        T("7.5Jx18 ET51", "225/55 ZR18 98W ; 225/50 ZR18 98W", kw=(239, 168, 111)),
        T("8.5Jx20 ET53.5", "245/40 ZR20 99W", kw=(239, 168)),
    ]),
    # ------------------------------------------------------------------ Santa Fe
    G(P, "Santa Fe", "CM", F5, source=K + "santa-fe/2192/cm-2006-2010/4500",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("7Jx17 ET41", "235/65 R17 104T"),
      ]),
    G(P, "Santa Fe", "DM", F5, source=K + "santa-fe/2192/dm-nc-2012-2016/4502", tailles=[
        T("7Jx17 ET47", "235/65 R17 104T"),
        T("7.5Jx18 ET49.5", "235/60 R18 103H", kw=(110,)),
        T("7.5Jx19 ET49.5", "235/55 R19 101H", kw=(110,)),
    ]),
    G(P, "Santa Fe", "TM", F5, phase="1", source=K + "santa-fe/2192/tm-2018-2021/4504", tailles=[
        T("7Jx17 ET47", "235/65 R17 104H", kw=(110, 147)),
        T("7.5Jx18 ET49.5", "235/60 R18 107V", kw=(110, 147, 185)),
        T("8Jx19 ET51", "235/55 R19 101V", kw=(110, 147, 185)),
    ]),
    G(P, "Santa Fe", "TM", F5, phase="2", libelle="phase 2", source=K + "santa-fe/2192/tm-2020-2024/4505", tailles=[
        T("7Jx17 ET47", "235/65 R17 104H", kw=(148,)),
        T("7.5Jx18 ET49.5", "235/60 R18 107V ; 235/60 R18 103H", kw=(169, 148)),
        T("7.5Jx19 ET49.5", "235/55 R19 101V", kw=(195, 148)),
        T("8Jx19 ET51", "235/55 R19 101V", kw=(195,)),
        T("8.5Jx20 ET54", "255/45 ZR20 99W ; 255/45 R20 105V", kw=(169, 195, 148)),
    ]),
    G(P, "Santa Fe", "MX5", F5, source=K + "santa-fe/2192/mx5-2023-now/4506",
      remarques="Déports non indiqués par la source.", tailles=[
          T("7.5Jx18", "235/60 R18 103H", kw=(158,)),
          T("8.5Jx20", "255/45 R20 105H", kw=(158, 186)),
      ]),
    # ================================================================== lot 3
    G(P, "Kona", "SX2", F5, source=K + "kona/2184/sx2-2023-now/4486",
      remarques="À vérifier : la source ne liste que deux versions électriques (99 et 150 kW, données hors UE) ; "
                "rattachées ici aux Electric 156 et 218. Versions thermiques et hybride non couvertes.", tailles=[
          T("7Jx17 ET50", "215/60 R17 96H", variantes=r"^Electric 156"),
          T("7.5Jx19 ET52", "235/45 R19 96V", variantes=r"^Electric 218"),
      ]),
    G(P, "Santa Fe", "SM", F5, source=K + "santa-fe/2192/sm-2000-2006/4499",
      remarques="2.0 CRDi 125 non listé par la source.", tailles=[
          T("6Jx15 ET46", "215/70 R15 98T", variantes=r"^2\.0 136"),
          T("6.5Jx16 ET46", "225/70 R16 102H", variantes=r"^(2\.4|2\.7|2\.0 CRDi 113)"),
      ]),
    # ------------------------------------------------------------------ Getz
    G(P, "Getz", "TB", F4, phase="1", source=K + "getz/2230/2002-2005/4596", tailles=[
        T("5.5Jx13 ET46", "155/80 R13 79T", variantes=r"^1\.[13] "),
        T("5.5Jx14 ET46", "175/65 R14 82T", variantes=r"^(1\.6|1\.5 CRDi)"),
    ]),
    G(P, "Getz", "TB", F4, phase="2", libelle="phase 2", source=K + "getz/2230/2005-2011/4597", tailles=[
        T("5.5Jx13 ET46", "155/80 R13 79T", variantes=r"^1\.1 "),
        T("5Jx14 ET46", "165/65 R14 (1.1) ; 175/65 R14 (1.4)", variantes=r"^1\.[14] "),
        T("5.5Jx14 ET46", "175/65 R14 82T", variantes=r"^(1\.4|1\.6|1\.5 CRDi)"),
    ]),
    # ------------------------------------------------------------------ i40
    G(P, "i40", "VF", F5, phase="1", source=K + "i40/2240/vf-2011-2015/4614",
      remarques="1.7 CRDi 115 non listé par la source.", tailles=[
          T("7Jx16 ET40", "205/60 R16 92V", kw=(99, 100)),
          T("7.5Jx17 ET46", "215/50 R17 95V", kw=(131,)),
      ]),
    G(P, "i40", "VF", F5, phase="2", libelle="phase 2", source=K + "i40/2240/vf-2015-2019/4615", tailles=[
        T("7Jx16 ET40", "205/60 R16 92V", variantes=r"^(?!.*48V)"),
        T("7.5Jx17 ET46", "215/50 R17 95V", variantes=r"48V"),
    ]),
    # ------------------------------------------------------------------ Matrix / Trajet
    G(P, "Matrix", "FC", F4_114,
      source=K + "matrix/2252/fc-2001-2008/4639",
      remarques="Une monte pour toutes les versions selon la source (phase 2008-2010 : " + K + "matrix/2252/fc-2008-2010/4640).", tailles=[
          T("5.5Jx15 ET46", "195/55 R15 85H"),
      ]),
    G(P, "Trajet", "FO", F5, source=K + "trajet/2269/fo-2000-2008/4674",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("6Jx15 ET46", "215/65 R15 96H"),
      ]),
    # ------------------------------------------------------------------ Hyundai N
    G(PN, "i20 N", "BC3 N", F5, source=K + "i20-n/2172/bc3-2021-now/4459", tailles=[
        T("7.5Jx18 ET53", "215/40 ZR18 89Y"),
    ]),
    G(PN, "i30 N", "PDe N", F5, phase="1", source=K + "i30-n/2176/pd-2017-2021/4467", tailles=[
        T("7.5Jx18 ET53", "225/40 ZR18 92Y", variantes=r"^2\.0"),
        T("8Jx19 ET55", "235/35 ZR19 91Y", variantes=r"^Performance"),
    ]),
    G(PN, "i30 N", "PDe N", F5, phase="2", libelle="phase 2", source=K + "i30-n/2176/pd-2021-now/4468", tailles=[
        T("8Jx19 ET55", "235/35 ZR19 91Y"),
    ]),
    G(PN, "Kona N", "OS N", F5, source=K + "kona-n/2249/os-2021-2023/4631", tailles=[
        T("8Jx19 ET55", "235/40 ZR19 96Y"),
    ]),
    # ================================================================== lot 4 (anciens)
    G(P, "Accent", "X3", F4_114, source=K + "accent/2146/x3-1994-1999/4360", variantes=r"^1\.5",
      remarques="À vérifier : la source ne donne qu'une plage de déport 44-48 (ET46 retenu) et seulement le 1.5 (78 kW).", tailles=[
          T("4.5Jx13 ET46", "155/80 R13"),
          T("5Jx13 ET46", "175/70 R13"),
      ]),
    G(P, "Accent", "LC", F4, source=K + "accent/2146/lc-1999-2012/4361",
      remarques="Phase 2003 : " + K + "accent/2146/lc2-2003-2006/4362 (mêmes montes).", tailles=[
          T("4.5Jx13 ET46", "155/80 R13", variantes=r"^1\.3 75"),
          T("5Jx13 ET46", "155/80 R13 ; 175/70 R13", variantes=r"^(1\.3|1\.5 90|1\.5 CRDi)"),
          T("5.5Jx14 ET46", "185/60 R14", variantes=r"^1\.6"),
      ]),
    G(P, "Accent", "MC", F4, source=K + "accent/2146/mc-2005-2011/4363",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("5Jx14 ET39", "175/70 R14 84T"),
      ]),
    G(P, "Atos", "MX", F4_114, variantes=r"^1\.0 54", source=K + "atos/2206/mx-1997-2003/4555", tailles=[
        T("4Bx13 ET39", "155/70 R13 75S"),
    ]),
    G(P, "Atos", "MX", F4, variantes=r"^1\.1", libelle="1.1 (4x100)", source=K + "atos/2206/mx-2004-2011/4556",
      remarques="1.0 58 non listé par la source.", tailles=[
          T("4Bx13 ET39", "155/70 R13 75S"),
      ]),
    G(P, "Coupé", "RD", F4_114, source=K + "coupe/2211/rd-1996-1999/4564", tailles=[
        T("6Jx14 ET42", "195/60 R14 86H", variantes=r"^1\.6"),
        T("6.5Jx15 ET46", "195/55 R15 86V", variantes=r"^2\.0"),
    ]),
    G(P, "Coupé", "GK", F5, source=K + "coupe/2211/gk-2002-2005/4566",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("6.5Jx16 ET46", "205/55 R16 91V"),
      ]),
    G(P, "Veloster", "FS", F5, source=K + "veloster/2271/fs-2011-2018/4678", tailles=[
        T("7Jx17 ET47", "215/45 R17 87H", variantes=r"^1\.6 GDI"),
        T("7.5Jx18 ET49", "215/40 R18 85V ; 225/40 R18 88V", variantes=r"^Turbo"),
    ]),
    G(P, "Elantra", "XD", F4_114, source=K + "elantra/2159/xd-2000-2003/4404",
      remarques="1.8 132 non listé par la source.", tailles=[
          T("5.5Jx15 ET46", "185/65 R15", variantes=r"^(1\.6|2\.0)"),
      ]),
    G(P, "Elantra", "MD", F5, source=K + "elantra/2159/md-ud-2010-2013/4407", tailles=[
        T("6Jx15 ET46", "195/65 R15 91H", variantes=r"^1\.6"),
    ]),
    G(P, "Elantra", "AD", F5, source=K + "elantra/2159/ad-2016-2019/4409", variantes=r"^1\.6", tailles=[
        T("6Jx15 ET46", "195/65 R15 91H"),
        T("6Jx16 ET50", "205/55 R16 91H"),
        T("6.5Jx16 ET50", "205/55 R16 91H"),
    ]),
    G(P, "Lantra", "J1", F4_114, source=K + "lantra/2250/j1-1990-1993/4632", tailles=[
        T("5.5Jx14 ET46", "185/60 R14 (1.6) ; 175/65 R14 (1.8)"),
    ]),
    G(P, "Lantra", "J2", F4_114, source=K + "lantra/2250/j2-1995-1998/4634",
      remarques="Même monte sur la page J3 1998-2000 (" + K + "lantra/2250/j3-1998-2000/4635).", tailles=[
          T("5.5Jx14 ET46", "175/65 R14"),
      ]),
    G(P, "Sonata", "Y3", F4_114, source=K + "sonata/2194/y3-1993-1996/4511", tailles=[
        T("6Jx15 ET40", "195/65 R15"),
    ]),
    G(P, "Sonata", "EF", F4_114, source=K + "sonata/2194/ef-1998-2001/4513",
      remarques="Phase 2001 : " + K + "sonata/2194/ef-2001-2017/4514. 2.5 V6 : la source indique 118 kW (À vérifier). 2.4 146 non listé.", tailles=[
          T("5.5Jx14 ET46", "195/70 R14", variantes=r"^2\.0"),
          T("6Jx15 ET46", "205/60 R15", variantes=r"^2\.5"),
          T("6Jx16 ET46", "205/60 R16", variantes=r"^2\.7"),
      ]),
    G(P, "Sonata", "NF", F5, source=K + "sonata/2194/nf-2004-2008/4515",
      remarques="2.0 CRDi 150 non listé par la source.", tailles=[
          T("6.5Jx16 ET46", "215/60 R16", variantes=r"^2\.0 CRDi 140"),
          T("7.5Jx17 ET40", "215/55 R17", variantes=r"^2\.4"),
          T("8Jx17 ET40", "225/50 R17", variantes=r"^2\.4"),
          T("6.5Jx17 ET46", "215/55 R17 93V", variantes=r"^3\.3"),
      ]),
    # ================================================================== lot 5
    G(P, "Nexo", "FE", F5, source=K + "nexo/2188/fe-2018-now/4492", tailles=[
        T("7.5Jx19 ET48", "245/45 ZR19 98W"),
    ]),
    G(P, "Staria", "US4", Fixation(6, "139.7", "92.5", "M12 x 1,5", "ECROUS", None), variantes=r"^2\.2 CRDi",
      source=K + "staria/2199/2021-now/4530",
      remarques="Versions Hybrid et Electric non listées par la source.", tailles=[
          T("6.5Jx17 ET48", "215/65 R17 C 108/105H"),
          T("7Jx18 ET53.5", "235/55 R18 104H"),
      ]),
    G(P, "Palisade", "LX2", F5, source=K + "palisade/2189/lx2-2018-2022/4493",
      remarques="Source hors Europe (Palisade non vendu en UE).", tailles=[
          T("7.5Jx18 ET49.5", "245/60 R18 105H"),
          T("7.5Jx20 ET49.5", "245/50 R20 102V"),
      ]),
    # ------------------------------------------------------------------ Hyundai N (suite)
    G(PN, "Veloster N", "JS N", F5, source=K + "veloster-n/2272/js-2018-2022/4680", tailles=[
        T("7.5Jx18 ET53", "225/40 ZR18 92W", variantes=r"^2\.0"),
        T("8Jx19 ET55", "235/35 ZR19 91Y", variantes=r"^Performance"),
    ]),
    G(PN, "Elantra N", "CN7 N", F5, source=K + "elantra-n/2160/cn7-2021-2024/4413",
      remarques="Même monte sur la page 2024+ (" + K + "elantra-n/2160/cn7-2024-now/4414).", tailles=[
          T("8Jx19 ET55", "245/35 ZR19 93Y"),
      ]),
    G(PN, "Ioniq 5 N", "NE N", Fixation(5, "114.3", "67.1", "M14 x 1,5", "ECROUS", None),
      source=K + "ioniq-5-n/2180/ne-2023-now/4475", remarques="Déport non indiqué par la source.", tailles=[
          T("9.5Jx21", "275/35 ZR21 103Y"),
      ]),
]
