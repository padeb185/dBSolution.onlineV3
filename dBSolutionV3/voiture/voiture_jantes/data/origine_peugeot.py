"""
Jantes d'origine — Peugeot (107, 108, 205, 206, 207, 208, 2008, 308, 3008, 5008, 408, 508, Partner, Rifter,
Expert, Traveller).

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / peugeot »), une page par génération :
fixation (entraxe, alésage, filetage, type, couple quand il est indiqué) et couples jante / pneu marqués « OEM »,
puissances en kW. Matière non indiquée par la source.
Non repris :
  • 206+ (page de la source indisponible) ;
  • 3008 III (P64) et 5008 III (P67) : fixation « inconnue » sur la source ;
  • e-408 : pneu seul, sans jante ; 508 PSE (265 kW) : pneu seul ;
  • Boxer : entraxe, alésage et filetage différents selon la version (fourgon léger 5x118 / M14, « Heavy » et
    e-Boxer 5x130 / M16), que les variantes CarsCosts ne distinguent pas.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/peugeot/"


def p4(couple=None, type_fixation="VIS"):
    return Fixation(4, "108", "65.1", "M12 x 1,25", type_fixation, couple)


def p5(couple=None):
    return Fixation(5, "108", "65.1", "M12 x 1,25", "VIS", couple)


JANTES = [
    # ------------------------------------------------------------------ 107 / 108
    G("Peugeot", "107", "PN", Fixation(4, "100", "54.1", "M12 x 1,5", "VIS", 100), exclure=r"HDi",
      source=K + "107/3720/ab10-2005-2014/7520", tailles=[
          T("4.5Jx14 ET39", "155/65 R14 75T", kw=(50,)),
      ]),
    G("Peugeot", "107", "PN", Fixation(4, "100", "54.1", "M12 x 1,5", "ECROUS", 100), variantes=r"HDi",
      libelle="HDi", source=K + "107/3720/ab10-2005-2014/7520", tailles=[
          T("4.5Jx14 ET39", "155/65 R14 75T", kw=(40,)),
      ]),
    G("Peugeot", "108", "P1", Fixation(4, "100", "54.1", "M12 x 1,5", "VIS", 115),
      source=K + "108/3721/ab10-2014-2022/7521", tailles=[
          T("4.5Jx14 ET35", "165/65 R14 83T", kw=(50, 53, 60)),
          T("4.5Jx15 ET35", "165/60 R15 81H", kw=(50, 53, 60)),
      ]),
    # ------------------------------------------------------------------ 205 / 206 / 207
    G("Peugeot", "205", "205", p4(85), source=K + "205/3723/1983-1998/7523",
      remarques="Vis ou écrous selon la motorisation (source). 1.6 GTI 115 (1987+) : absent de la source ; monte 14\" "
                "du 1.6 GTI 105 (77 kW) reprise — À vérifier.", tailles=[
          T("4.5Bx13 ET24", "135 SR13 ; 145 SR13", kw=(32, 40, 48, 44)),
          T("4.5Jx13 ET24", "145 SR13", kw=(57,)),
          T("5Jx13 ET28", "165/70 SR13", kw=(55, 65, 57)),
          T("4.5Jx14 ET24", "145 SR14", kw=(55,)),
          T("5.5Jx14 ET24", "185/60 HR14", kw=(65, 77), variantes=r"^1\.6 GTI 115$"),
          T("6Jx15 ET19", "185/55 VR15", kw=(96,)),
      ]),
    G("Peugeot", "206", "206", p4(85), source=K + "206/3724/jm-1998-2010/7524", tailles=[
        T("5Jx13 ET28", "175/70 R13 82S", kw=(44,)),
        T("5.5Jx14 ET34", "175/65 R14 82T ; 185/65 R14 86T / 86H", kw=(44, 50, 55, 65, 80, 51, 66)),
        T("6Jx15 ET27", "195/55 R15 85H", kw=(80, 65, 66, 100)),
        T("6.5Jx16 ET28", "205/45 R16 83V", kw=(100, 130)),
    ]),
    G("Peugeot", "207", "A7", p4(100), source=K + "207/3726/pf1-2006-2009/7526",
      remarques="1.6 THP 156 (2009+) : absent de la source ; jante 17\" des 1.6 THP 150 et 175 reprise — À vérifier.",
      tailles=[
        T("6Jx15 ET23", "185/65 R15 88T / 88H", kw=(50, 71, 65, 54, 67, 82)),
        T("6Jx16 ET27", "195/55 R16 87H / 88H", kw=(50, 71, 65, 54, 67, 82, 88)),
        T("7Jx17 ET26", "205/45 R17 88V", kw=(110, 128), variantes=r"THP 156"),
    ]),
    # ------------------------------------------------------------------ 208
    G("Peugeot", "208", "A9", p4(95), source=K + "208/3700/a9-2012-2021/7460", tailles=[
        T("6Jx15 ET23", "185/65 R15 88T", kw=(50, 60, 81, 51, 71, 75, 73, 55, 68)),
        T("6Jx16 ET23", "195/55 R16 87H / 87T", kw=(50, 60, 81, 51, 71, 75, 88, 73, 55, 82, 68)),
        T("7Jx17 ET20", "205/45 R17 88V", kw=(121, 153, 115)),
        T("7Jx17 ET25", "205/45 R17 88V", kw=(121, 153, 115, 147)),
    ]),
    G("Peugeot", "208", "P21", p4(), annees=(2019, 2022), source=K + "208/3700/p21-2019-2024/7461", tailles=[
        T("6Jx15 ET32", "185/65 R15 88T", kw=(55,)),
        T("6.5Jx16 ET32", "195/55 R16 87H", kw=(55, 74, 96, 75, 100, 115)),
        T("7Jx17 ET32", "205/45 R17 88V", kw=(74, 96, 75, 100, 115)),
    ]),
    G("Peugeot", "208", "P21", p4(), annees=(2023, None), libelle="phase 2",
      source=K + "208/3700/p21-2023-now/7462", tailles=[
          T("6.5Jx16 ET32", "195/55 R16 87H", kw=(55, 74, 100, 115)),
          T("7Jx17 ET32", "205/45 R17 88V", kw=(74, 100, 115)),
      ]),
    # ------------------------------------------------------------------ 2008
    G("Peugeot", "2008", "A94", p4(), annees=(2013, 2015), source=K + "2008/3699/a94-2013-2019/7456", tailles=[
        T("6.5Jx15 ET20", "195/65 R15 93H", kw=(60, 50)),
        T("6.5Jx16 ET20", "195/60 R16 91H ; 205/55 R16 91V / 91H", kw=(81, 60, 50, 84, 88)),
        T("6.5Jx17 ET20", "205/50 R17 89V", kw=(81, 88)),
    ]),
    G("Peugeot", "2008", "A94", p4(), annees=(2016, None), libelle="phase 2",
      source=K + "2008/3699/a94-2016-2022/7457", tailles=[
          T("6.5Jx15 ET20", "195/65 R15 91T / 93H", kw=(60, 55)),
          T("6.5Jx16 ET20", "195/60 R16 86T / 91H ; 205/55 R16 91V / 86T", kw=(96, 81, 60, 75, 88, 55, 73)),
          T("6.5Jx17 ET20", "205/50 R17 86V", kw=(96, 81, 75, 88, 73)),
      ]),
    G("Peugeot", "2008", "P24", p4(95), annees=(2019, 2022), source=K + "2008/3699/p24-2019-2024/7458", tailles=[
        T("6.5Jx16 ET32", "215/65 R16 98H", kw=(74, 96, 75, 81, 100)),
        T("6.5Jx17 ET32", "215/60 R17 96H", kw=(74, 96, 114, 75, 81, 100)),
        T("7Jx18 ET35", "215/55 R18 95H", kw=(96, 114, 100)),
    ]),
    G("Peugeot", "2008", "P24", p4(95), annees=(2023, None), libelle="phase 2",
      source=K + "2008/3699/p24-2023-now/7459",
      remarques="Hybrid 145 : absent de la source ; mêmes pneus 215/65 R16, 215/60 R17 et 215/55 R18 que les autres "
                "moteurs d'après allopneus (https://www.allopneus.com/vehicule/peugeot/2008/2008-ii) — À vérifier.",
      tailles=[
          T("6.5Jx16 ET32", "215/65 R16 98H", kw=(74, 96, 100, 115), variantes=r"Hybrid 145"),
          T("6.5Jx17 ET32", "215/60 R17 96H", kw=(74, 96, 100, 115), variantes=r"Hybrid 145"),
          T("7Jx18 ET35", "215/55 R18 95H", kw=(74, 96, 100, 115), variantes=r"Hybrid 145"),
      ]),
    # ------------------------------------------------------------------ 308
    G("Peugeot", "308", "T7", p4(95), source=K + "308/3702/t7-2007-2015/7470", tailles=[
        T("6.5Jx15 ET27", "195/65 R15 91T / 91H", kw=(70, 72, 80, 82, 88)),
        T("7Jx16 ET32", "205/55 R16 91H / 91V ; 215/55 R16 93V / 93H",
          kw=(70, 72, 80, 82, 110, 115, 88, 103, 120, 100)),
        T("7.5Jx17 ET32", "225/45 R17 91V ; 225/45 ZR17 94W", kw=(147, 110, 115, 103, 120, 100)),
        T("8Jx18 ET34", "225/40 ZR18 92W", kw=(147, 152, 120)),
    ]),
    G("Peugeot", "308", "T9", p5(95), annees=(2013, 2016), source=K + "308/3702/t9-2013-2018/7471", tailles=[
        T("6.5Jx15 ET42", "195/65 R15 91H", kw=(60, 81, 96, 88, 73, 68, 85)),
        T("7Jx16 ET44", "205/55 R16 91V", kw=(60, 81, 96, 88, 73, 68, 115, 92, 85, 110)),
        T("7.5Jx17 ET44", "225/45 R17 91V ; 225/45 ZR17 91W", kw=(96, 184, 115, 92, 110)),
        T("8Jx18 ET48", "225/40 ZR18 92W", kw=(121, 184, 151, 133)),
        T("8Jx19 ET42", "235/35 ZR19 91Y", kw=(200,)),
    ]),
    G("Peugeot", "308", "T9", p5(95), annees=(2017, None), libelle="phase 2",
      source=K + "308/3702/t9-2017-2022/7472", tailles=[
          T("6.5Jx15 ET42", "195/65 R15 91H", kw=(81, 75, 73, 68)),
          T("7Jx16 ET44", "205/55 R16 91V", kw=(81, 96, 75, 88, 73, 68, 99, 110)),
          T("7.5Jx17 ET44", "225/45 R17 91V", kw=(96, 88, 99, 110)),
          T("8Jx18 ET48", "225/40 ZR18 92W", kw=(165, 151, 130)),
          T("8Jx19 ET42", "235/35 ZR19 91Y", kw=(193, 201, 200)),
      ]),
    G("Peugeot", "308", "P5", p5(115), source=K + "308/3702/p5-2021-now/7473",
      remarques="e-308 GT : seule la e-308 115 kW figure dans la source ; sa monte 18\" est reprise. Phase 2 (2025) : "
                "Hybrid 145 = montes 16/17\" du 1.2 48V 100 kW (Hybrid 136) ; Plug-in Hybrid 195 = montes 17/18\" du PHEV "
                "133 kW ; versions GT = 18\" — À vérifier.",
      tailles=[
        T("7Jx16 ET44", "205/55 R16 91V ; 205/60 R16 96H", kw=(96, 81, 100), variantes=r"^1\.2 Hybrid 145"),
        T("7.5Jx17 ET44", "225/45 R17 94V", kw=(96, 100, 133), variantes=r"^1\.2 Hybrid 145|^Plug-in Hybrid 195"),
        T("7.5Jx18 ET44", "225/40 ZR18 92Y ; 215/45 R18 93V", kw=(96, 133, 165, 115),
          variantes=r"^e-308|^Plug-in Hybrid 195|^GT (Plug-in )?Hybrid"),
    ]),
    # ------------------------------------------------------------------ 3008 / 5008
    G("Peugeot", "3008", "T84", p4(95), annees=(2009, 2012), source=K + "3008/3701/t8-2009-2013/7463", tailles=[
        T("7Jx16 ET32", "215/60 R16 95H", kw=(80, 82, 84, 88, 110)),
        T("7.5Jx17 ET29", "225/50 R17 98V", kw=(80, 82, 84, 115, 110, 88, 120)),
        T("7.5Jx18 ET29", "235/45 ZR18 98W", kw=(80, 82, 84, 115, 120)),
    ]),
    G("Peugeot", "3008", "T84", p4(95), annees=(2013, None), libelle="phase 2",
      source=K + "3008/3701/t8-2013-2017/7465", tailles=[
          T("7Jx16 ET32", "215/60 R16 95H", kw=(96, 88, 84, 110)),
          T("7.5Jx17 ET29", "225/50 R17 98V", kw=(96, 88, 84, 115, 121, 110, 120)),
          T("7.5Jx18 ET29", "235/45 ZR18 98W", kw=(88, 84, 115, 121, 120)),
      ]),
    G("Peugeot", "3008", "P84", p5(115), phase="1", source=K + "3008/3701/p84-2016-2021/7467",
      remarques="2.0 BlueHDi 150 : absent de la page phase 1 ; montes 17/18\" du 2.0 HDi 110 kW de la page phase 2 "
                "(" + K + "3008/3701/p84-2021-2024/7468) reprises — À vérifier.", tailles=[
        T("7Jx17 ET42", "215/65 R17 99V / 99H", kw=(96, 88, 73, 133), variantes=r"2\.0 BlueHDi 150"),
        T("7.5Jx18 ET49", "225/55 R18 98V", kw=(96, 88, 73, 165, 133, 121, 130), variantes=r"2\.0 BlueHDi 150"),
        T("7Jx19 ET42", "205/55 R19 97V", kw=(165, 220, 130)),
        T("7Jx19 ET38", "205/55 R19 97V", kw=(121,)),
        T("7.5Jx19 ET42", "235/50 R19 99V", kw=(220, 133)),
    ]),
    G("Peugeot", "3008", "P84", p5(115), phase="2", libelle="phase 2",
      source=K + "3008/3701/p84-2021-2024/7468",
      remarques="Hybrid 136 (2023) : absent de la source ; montes 17/18\" du 1.2 PureTech 96 kW reprises — À vérifier.",
      tailles=[
          T("7Jx17 ET42", "215/65 R17 99H", kw=(96, 133, 132, 110), variantes=r"^Hybrid 136"),
          T("7.5Jx18 ET49", "225/55 R18 98V ; 215/55 R18 98V", kw=(96, 133, 165, 132, 130, 110), variantes=r"^Hybrid 136"),
          T("7Jx19 ET42", "205/55 R19 97V", kw=(165, 220, 130)),
          T("7.5Jx19 ET42", "235/50 R19 99V", kw=(220,)),
      ]),
    G("Peugeot", "5008", "T87", p4(), source=K + "5008/3706/t8-2009-2016/7484", tailles=[
        T("7Jx16 ET29", "215/55 R16 93V ; 215/55 ZR16 93W", kw=(96, 81, 88, 84, 115, 121, 110, 120, 103)),
    ]),
    G("Peugeot", "5008", "P87", p5(115), annees=(2017, 2019), source=K + "5008/3706/t87-2017-2020/7485", tailles=[
        T("7Jx17 ET42", "215/65 R17 99H / 99V", kw=(96, 88, 110)),
        T("7.5Jx18 ET49", "225/55 R18 102H / 102V / 99V", kw=(96, 133, 121, 110, 130)),
    ]),
    G("Peugeot", "5008", "P87", p5(115), annees=(2020, None), libelle="phase 2",
      source=K + "5008/3706/t87-2020-2024/7486", tailles=[
          T("7Jx17 ET42", "215/65 R17 99H", kw=(96, 100)),
          T("7.5Jx18 ET49", "225/55 R18 102V", kw=(96, 133, 130)),
      ]),
    # ------------------------------------------------------------------ 408 / 508
    G("Peugeot", "408", "P54", p5(), source=K + "408/3704/p54-2022-now/7481",
      remarques="Hybrid 145 : absent de la source ; pneus 215/65 R17, 205/55 R19 et 245/40 R20 d'après allopneus "
                "(https://www.allopneus.com/vehicule/peugeot/408/408-ii), jantes des mêmes pneus — À vérifier.",
      tailles=[
        T("7Jx17 ET42", "215/65 R17 99V", kw=(96, 100, 132), variantes=r"Hybrid 145"),
        T("7Jx19 ET41", "205/55 R19 97V", kw=(96, 100, 132, 165), variantes=r"Hybrid 145"),
        T("8Jx20 ET50", "245/40 ZR20 99W", kw=(132, 165), variantes=r"Hybrid 145"),
    ]),
    G("Peugeot", "508", "W2", p5(95), annees=(None, 2013), source=K + "508/3707/w23-2010-2014/7488", tailles=[
        T("7Jx16 ET46", "215/60 R16 95H", kw=(82, 88)),
        T("7Jx17 ET46", "215/55 ZR17 94W", kw=(82, 115, 88, 120, 100)),
        T("7.5Jx18 ET49", "235/45 ZR18 98W", kw=(115, 120, 100)),
        T("7.5Jx17 ET40", "225/55 R17 98V", kw=(150,)),
        T("8Jx18 ET42", "235/45 ZR18 98W", kw=(150,)),
    ]),
    G("Peugeot", "508", "W2", p5(95), annees=(2014, None), libelle="phase 2",
      source=K + "508/3707/w23-2014-2018/7489", tailles=[
          T("7Jx16 ET46", "215/60 R16 95H", kw=(88,)),
          T("7Jx17 ET46", "215/55 ZR17 94W", kw=(88, 121, 110, 133, 100)),
          T("7.5Jx18 ET49", "235/45 ZR18 98W", kw=(121, 110, 133, 100)),
          T("7.5Jx17 ET40", "225/55 R17 98V", kw=(150,)),
      ]),
    G("Peugeot", "508", "R8", p5(130), source=K + "508/3707/r83-2018-2023/7490", tailles=[
        T("7Jx16 ET40", "215/60 R16 95V", kw=(96, 133)),
        T("7Jx17 ET40", "215/55 ZR17 98W", kw=(96, 133, 160, 165, 120, 130, 132)),
        T("8Jx18 ET44", "235/45 ZR18 98W", kw=(165, 160, 120, 130, 132)),
    ]),
    # ------------------------------------------------------------------ utilitaires et ludospaces
    G("Peugeot", "Partner", "M59", p4(), source=K + "partner/3713/m49-m59-1996-2008/7504", tailles=[
        T("5.5Jx14 ET24", "165/70 R14 89R ; 175/70 R14 84T ; 175/65 R14 86T / 90T", kw=(55, 66, 51)),
        T("6Jx15 ET18", "185/65 R15 88H", kw=(80, 66)),
    ]),
    G("Peugeot", "Partner", "B9", p4(), annees=(2008, 2011), source=K + "partner/3713/b9-2008-2012/7505",
      remarques="Seule monte de la source (1.6 HDi 66 kW et 1.6i 80 kW), appliquée à tous les moteurs — À vérifier.", tailles=[
        T("6.5Jx15 ET27", "195/65 R15 91H"),
    ]),
    G("Peugeot", "Partner", "B9", p4(), annees=(2012, None), libelle="phase 2",
      source=K + "partner/3713/b9-2012-2015/7507",
      remarques="Seule monte de la source (1.6 HDi 66 kW et 1.6 VTi 80 kW), appliquée à tous les moteurs — À vérifier.",
      tailles=[
          T("6.5Jx15 ET27", "195/65 R15 91H"),
      ]),
    G("Peugeot", "Partner", "K9", p5(100), annees=(2018, 2023), source=K + "partner/3713/k9-2018-2024/7509", tailles=[
        T("6.5Jx15 ET42", "195/65 R15 91H", kw=(81, 75, 56, 74, 55, 68, 100)),
        T("6.5Jx16 ET47", "205/60 R16 92H ; 215/65 R16 C 98H", kw=(81, 96, 75, 56, 74, 55, 68, 100)),
        T("7Jx17 ET44", "215/60 R17 C 96H", kw=(96,)),
    ]),
    G("Peugeot", "Partner", "K9", p5(), annees=(2024, None), libelle="phase 2",
      source=K + "partner/3713/k9-2024-now/7510", tailles=[
          T("6.5Jx16 ET47", "205/60 R16 92H ; 215/65 R16 C 98H", kw=(75, 81, 96, 100)),
      ]),
    G("Peugeot", "Rifter", "K9", p5(100), annees=(2018, 2023), source=K + "rifter/3715/k9-2018-2024/7512", tailles=[
        T("6.5Jx16 ET47", "215/65 R16 C 98H", kw=(81, 96, 75, 55, 100)),
    ]),
    G("Peugeot", "Rifter", "K9", p5(100), annees=(2024, None), libelle="phase 2",
      source=K + "rifter/3715/k9-2024-now/7513", tailles=[
          T("6.5Jx16 ET47", "215/65 R16 98H", kw=(81, 96, 75, 100)),
          T("7Jx17 ET44", "215/60 R17 100V", kw=(96, 100)),
      ]),
    G("Peugeot", "Expert", "G9", p5(), source=K + "expert/3710/2007-2016/7499", tailles=[
        T("6.5Jx15 ET38", "LT215/65 R15 104/102T", kw=(66,)),
        T("7Jx16 ET42", "LT215/60 R16 103/101T", kw=(66, 88, 120, 94, 103)),
        T("7Jx16 ET39", "LT215/60 R16 103/101T", kw=(88, 120, 94, 103)),
    ]),
    G("Peugeot", "Expert", "K0", p5(115), annees=(2016, 2023), source=K + "expert/3710/k0-2016-2024/7500", tailles=[
        T("7Jx16 ET46", "215/65 R16 C 106T / 106R", kw=(75, 88, 70, 85, 106, 90, 110, 100)),
        T("7Jx17 ET46", "215/60 R17 C 104T ; 225/55 R17 101V", kw=(75, 88, 70, 85, 106, 130, 90, 110, 100)),
    ]),
    G("Peugeot", "Expert", "K0", p5(115), annees=(2024, None), libelle="phase 2",
      source=K + "expert/3710/k0-2024-now/7501", tailles=[
          T("7Jx16 ET46", "215/65 R16 C 106T", kw=(88, 73, 106, 100)),
          T("7Jx17 ET46", "215/60 R17 C 104T ; 225/55 R17 101V", kw=(88, 73, 106, 132, 100)),
      ]),
    G("Peugeot", "Traveller", "K0", p5(115), annees=(2016, 2023), source=K + "traveller/3716/k0-2016-2024/7514",
      tailles=[
          T("7Jx16 ET46", "215/65 R16 106T", kw=(88, 75, 85)),
          T("7Jx17 ET46", "215/60 R17 104T ; 225/55 R17 101V", kw=(88, 75, 85, 130, 110, 106, 100)),
      ]),
    G("Peugeot", "Traveller", "K0", p5(115), annees=(2024, None), libelle="phase 2",
      source=K + "traveller/3716/k0-2024-now/7515", tailles=[
          T("7Jx17 ET46", "225/55 R17 101V", kw=(132, 100)),
      ]),
]
