"""
Jantes d'origine — Renault (Twingo, Clio, Zoe, Captur, Mégane, Mégane E-Tech, Scénic, Scénic E-Tech, Laguna,
Talisman, Espace, Kadjar, Austral, Arkana, Koleos, Kangoo, Trafic).

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / renault »), une page par génération :
fixation (entraxe, alésage, filetage, type, couple quand il est indiqué) et couples jante / pneu marqués « OEM »,
puissances en kW. Matière non indiquée par la source.
Non repris :
  • Fluence (page de la source indisponible), 5 E-Tech (fixation « inconnue »), Rafale (pneus sans jante),
    Clio VI et 4 E-Tech (absents de la source) ;
  • Master : fixation différente selon la version (6x200 à écrous ou 5x130 à vis), non distinguée par les
    variantes CarsCosts ;
  • Mégane III R.S. (jante 8,25J, largeur non saisissable au dixième) ; Kangoo « Trekka » (non distinguée) ;
    Trafic II phase 2 (2006-2014), page non consultée.
À vérifier : Zoe phase 2 (2019-2024), la source indique 5x114.3 / 66,1, différent de la phase 1 (4x100 / 60,1).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/renault/"


def r4(couple=None):
    return Fixation(4, "100", "60.1", "M12 x 1,5", "VIS", couple)


def r5(couple=None, filetage="M12 x 1,5"):
    return Fixation(5, "114.3", "66.1", filetage, "VIS", couple)


def r108(couple=None, filetage="M12 x 1,5"):
    return Fixation(5, "108", "60.1", filetage, "VIS", couple)


JANTES = [
    # ------------------------------------------------------------------ TWINGO
    G("Renault", "Twingo", "C06", r4(), source=K + "twingo/3907/c06-1992-2007/7883", tailles=[
        T("5.5Jx14 ET36", "155/65 R14 75S", kw=(40, 43, 55)),
        T("4.5Bx13 ET36", "145/80 R13 75S", kw=(40,)),
    ]),
    G("Renault", "Twingo", "CN0", r4(), annees=(None, 2011), source=K + "twingo/3907/cn0-2007-2011/7884", tailles=[
        T("5.5Jx14 ET29", "175/65 R14 82T", kw=(56, 43, 47)),
    ]),
    G("Renault", "Twingo", "CN0", r4(), annees=(2012, None), libelle="phase 2",
      source=K + "twingo/3907/cn0-2012-2014/7885", tailles=[
          T("5.5Jx14 ET29", "175/65 R14 82T", kw=(56, 45, 63)),
      ]),
    G("Renault", "Twingo", "AH", r4(115), annees=(None, 2018), source=K + "twingo/3907/bcm-2014-2019/7886",
      remarques="Monte décalée : jantes et pneus arrière plus larges.", tailles=[
          T("5Jx15 ET38", "165/65 R15 81T", jante_ar="5.5Jx15 ET36", pneu_ar="185/60 R15 84T", kw=(66, 51, 52)),
          T("6Jx17 ET39", "185/45 R17 78H", jante_ar="7Jx17 ET40", pneu_ar="205/40 R17 80H", kw=(80,)),
      ]),
    G("Renault", "Twingo", "AH", r4(115), annees=(2019, None), libelle="phase 2",
      source=K + "twingo/3907/bcm-2019-2024/7887", remarques="Monte décalée : jantes et pneus arrière plus larges.",
      tailles=[
          T("5Jx15 ET38", "165/65 R15 81T / 81H", jante_ar="5.5Jx15 ET36", pneu_ar="185/60 R15 84T / 84H",
            kw=(68, 54, 48)),
          T("6Jx16 ET50", "185/50 R16 81H", jante_ar="7Jx16 ET37", pneu_ar="205/45 R16 83H", kw=(60,)),
      ]),
    # ------------------------------------------------------------------ CLIO
    G("Renault", "Clio", "B/C/S", r4(), annees=(None, 2000), source=K + "clio/3878/bb-cb-1998-2001/7802", tailles=[
        T("5Bx13 ET36", "165/70 R13", kw=(44, 55, 72, 74, 66, 59)),
        T("5.5Jx14 ET36", "165/65 R14", kw=(81,)),
        T("7Jx15 ET48.5", "195/50 R15", kw=(126,)),
    ]),
    G("Renault", "Clio", "B/C/S", r4(), annees=(2001, None), libelle="phase 2",
      source=K + "clio/3878/bb-cb-2001-2008/7803", tailles=[
          T("5.5Jx14 ET36", "175/65 R14", kw=(44, 55, 74, 48, 50, 60, 81, 59)),
          T("7Jx16 ET48.5", "195/45 R16", kw=(126,)),
          T("7Jx16 ET38.5", "195/45 R16", kw=(126,)),
          T("7Jx16 ET45", "205/45 R16", kw=(134,)),
      ]),
    G("Renault", "Clio", "R", r4(), annees=(None, 2008), exclure=r"^RS", source=K + "clio/3878/br-cr-2005-2009/7804",
      tailles=[
          T("5.5Jx15 ET43", "165/65 R15 81T", kw=(58, 55, 72, 50)),
          T("6Jx15 ET50", "175/65 R15 88T / 88H ; 185/60 R15 84H ; 185/65 R15 88V", kw=(58, 55, 72, 50, 78, 82, 102)),
      ]),
    G("Renault", "Clio", "R", r4(), annees=(2009, None), exclure=r"^RS", libelle="phase 2",
      source=K + "clio/3878/br-cr-2009-2014/7805", tailles=[
          T("5.5Jx15 ET43", "165/65 R15 81T", kw=(55, 58, 72, 50)),
          T("6Jx15 ET50", "175/65 R15 88H / 88T ; 185/60 R15 84H", kw=(55, 58, 72, 50, 78, 94, 82)),
      ]),
    G("Renault", "Clio", "X98", r4(105), annees=(None, 2015), exclure=r"^RS",
      source=K + "clio/3878/bh-kh-2012-2016/7806", tailles=[
          T("6Jx15 ET40", "185/65 R15 88H / 88T", kw=(67, 56, 54, 89, 81)),
      ]),
    G("Renault", "Clio", "X98", r4(105), annees=(2016, None), exclure=r"^RS", libelle="phase 2",
      source=K + "clio/3878/bh-kh-2016-2020/7807", tailles=[
          T("6Jx15 ET40", "185/65 R15 88H", kw=(67, 88, 56, 81)),
      ]),
    G("Renault", "Clio", "X98", r5(105), variantes=r"^RS", libelle="R.S.",
      source=K + "clio/3878/bh-kh-2016-2020/7807", tailles=[
          T("7.5Jx17 ET55", "205/45 ZR17 88Y", kw=(147,)),
          T("7.5Jx18 ET55", "205/40 ZR18 86Y", kw=(162,)),
      ]),
    G("Renault", "Clio", "BF", r4(105), annees=(None, 2022), source=K + "clio/3878/bf-2019-2023/7808", tailles=[
        T("6Jx15 ET31", "185/65 R15 88H", kw=(48, 53, 67, 74, 63, 85)),
        T("6.5Jx16 ET37", "195/55 R16 87H", kw=(67, 74, 96, 103, 85, 105)),
        T("7Jx17 ET37", "205/45 R17 88H", kw=(96, 103, 105)),
    ]),
    G("Renault", "Clio", "BF", r4(105), annees=(2023, None), libelle="phase 2",
      source=K + "clio/3878/bf-2023-now/7809", tailles=[
          T("6.5Jx16 ET37", "195/55 R16 87H", kw=(49, 67, 74, 105)),
          T("6Jx15 ET31", "185/65 R15 88H", kw=(74,)),
      ]),
    # ------------------------------------------------------------------ ZOE
    G("Renault", "Zoe", "X10", r4(105), annees=(None, 2018), source=K + "zoe/3909/bfm-2012-2022/7889", tailles=[
        T("6Jx15 ET40", "185/65 R15 92T", kw=(65, 68)),
        T("6.5Jx16 ET44", "195/55 R16 91T", kw=(65, 68, 80)),
    ]),
    G("Renault", "Zoe", "X10", r5(115), annees=(2019, None), libelle="phase 2",
      source=K + "zoe/3909/bfm-2019-2024/7890",
      remarques="À vérifier : la source indique 5x114.3 / 66,1 pour la phase 2 (phase 1 : 4x100 / 60,1).", tailles=[
          T("6.5Jx16 ET44", "195/55 R16 91T", kw=(80, 100)),
      ]),
    # ------------------------------------------------------------------ CAPTUR
    G("Renault", "Captur", "J87", r4(105), annees=(None, 2016), source=K + "captur/3876/j87-2013-2020/7794", tailles=[
        T("5.5Jx15 ET40", "195/65 R15 95H", kw=(66, 87, 81)),
        T("6.5Jx16 ET40", "205/60 R16 92H", kw=(81,)),
    ]),
    G("Renault", "Captur", "J87", r4(105), annees=(2017, None), libelle="phase 2",
      source=K + "captur/3876/j87-2017-2020/7796", tailles=[
          T("6.5Jx16 ET40", "205/60 R16 92H", kw=(66, 87, 96, 115, 81)),
          T("6.5Jx17 ET40", "205/55 R17 91H", kw=(87, 96, 115)),
      ]),
    G("Renault", "Captur", "HJB", r5(105), annees=(None, 2023), source=K + "captur/3876/jb-je-2019-2025/7797", tailles=[
        T("6.5Jx16 ET32", "215/65 R16 98H", kw=(67, 74, 96, 116, 103, 70, 85)),
        T("7Jx17 ET35", "215/60 R17 96H", kw=(67, 74, 113, 96, 116, 103, 70, 85, 105, 118)),
        T("7Jx18 ET35", "215/55 R18 95H", kw=(67, 74, 113, 96, 116, 103, 70, 85, 105, 118)),
    ]),
    G("Renault", "Captur", "HJB", r5(105), annees=(2024, None), libelle="phase 2",
      source=K + "captur/3876/jb-je-2024-now/7799", tailles=[
          T("7Jx17 ET35", "215/60 R17 96H", kw=(67, 74, 103, 116, 105)),
          T("7Jx18 ET35", "215/55 R18 95H", kw=(67, 74, 103, 116, 105)),
      ]),
    # ------------------------------------------------------------------ MÉGANE
    G("Renault", "Mégane", "BA", r4(90), source=K + "megane/3896/x64-1995-2002/7859", tailles=[
        T("5.5Jx14 ET36", "175/65 R14 86T ; 175/70 R14 88T", kw=(70, 55, 66, 48, 69, 60)),
        T("6Jx15 ET43", "185/60 R15 88H ; 185/55 R15 86H ; 185/65 R15 88H", kw=(79, 85, 86, 75)),
    ]),
    G("Renault", "Mégane", "M", r4(105), exclure=r"^RS|2\.0 dCi", source=K + "megane/3896/m0-2002-2009/7860", tailles=[
        T("6.5Jx15 ET45", "195/65 R15", kw=(60, 72, 59, 63, 74, 78, 83, 88, 96)),
        T("6.5Jx16 ET49", "205/55 R16", kw=(74, 78, 83, 121, 99)),
    ]),
    G("Renault", "Mégane", "M", r108(105), variantes=r"2\.0 dCi", libelle="2.0 dCi",
      source=K + "megane/3896/m0-2002-2009/7860", tailles=[
          T("6.5Jx16 ET49", "205/55 R16", kw=(110,)),
          T("6.5Jx17 ET49", "205/50 R17", kw=(110,)),
      ]),
    G("Renault", "Mégane", "M", r108(105, "M14 x 1,5"), variantes=r"^RS", libelle="R.S.",
      source=K + "megane/3896/m0-2002-2009/7860", tailles=[
          T("7Jx17 ET68", "225/45 ZR17 91W", kw=(165,)),
          T("7.5Jx17 ET68", "225/45 ZR17 91W", kw=(165,)),
          T("7.5Jx18 ET68", "225/40 ZR18 92W", kw=(165,)),
          T("8Jx18 ET68", "225/40 ZR18 92W / 92Y ; 235/40 ZR18 91W / 95Y", kw=(165, 169)),
      ]),
    G("Renault", "Mégane", "Z", r5(110), annees=(None, 2011), exclure=r"^RS", source=K + "megane/3896/z0-2008-2012/7861",
      tailles=[
          T("6.5Jx15 ET43", "195/65 R15 91H / 91T ; 205/65 R15 94H", kw=(85, 96, 63, 77, 84, 74, 81, 103, 110)),
          T("6.5Jx16 ET47", "205/55 R16 91H ; 205/60 R16 92H", kw=(103, 132, 140, 110, 118)),
          T("7Jx17 ET49", "205/55 R17 91V / 91H", kw=(132, 140)),
      ]),
    G("Renault", "Mégane", "Z", r5(110), annees=(2012, None), exclure=r"^RS", libelle="phase 2",
      source=K + "megane/3896/z0-2013-2016/7862", tailles=[
          T("6.5Jx15 ET43", "195/65 R15 91H / 91T ; 205/65 R15 94H", kw=(85, 96, 81, 66, 84, 105, 110)),
          T("6.5Jx16 ET47", "205/55 R16 91H ; 205/60 R16 92H", kw=(96, 81, 105, 162, 110, 118)),
          T("7Jx17 ET49", "205/55 R17 91V", kw=(162,)),
      ]),
    G("Renault", "Mégane", "B9A", r5(110), annees=(None, 2019), exclure=r"^RS",
      source=K + "megane/3896/9a-2016-2021/7863", tailles=[
          T("6Jx15 ET35", "195/65 R15 91H", kw=(74,)),
          T("6.5Jx16 ET41", "205/55 R16 91H ; 205/60 R16 92H", kw=(97, 120, 85, 103, 117, 110)),
          T("7Jx17 ET43", "225/45 R17 91V", kw=(151, 121, 120)),
      ]),
    G("Renault", "Mégane", "B9A", r5(110), annees=(2020, None), exclure=r"^RS", libelle="phase 2",
      source=K + "megane/3896/9a-2020-2025/7864", tailles=[
          T("6.5Jx16 ET41", "205/55 R16 91H / 91V ; 205/60 R16 92H", kw=(84, 103, 116, 110, 85)),
          T("7Jx17 ET43", "205/50 R17 93V", kw=(116,)),
      ]),
    G("Renault", "Mégane", "B9A", r5(130), variantes=r"^RS", libelle="R.S.",
      source=K + "megane/3896/9a-2016-2021/7863", tailles=[
          T("8Jx18 ET48", "235/40 ZR18 91Y", kw=(205, 221)),
          T("8.5Jx19 ET54", "245/35 ZR19 93Y", kw=(221,)),
      ]),
    G("Renault", "Mégane E-Tech", "BCB", r5(), source=K + "megane-e-tech/3897/2022-now/7865", tailles=[
        T("6.5Jx18 ET38", "195/60 R18 96H", kw=(96, 160)),
        T("7Jx18 ET34", "195/60 R18 96H", kw=(96, 160)),
        T("7Jx20 ET34", "215/45 R20 95T", kw=(96, 160)),
    ]),
    # ------------------------------------------------------------------ SCÉNIC
    G("Renault", "Scénic", "JM", r4(105), exclure=r"2\.0 dCi|2\.0 T", source=K + "scenic/3928/jm-2003-2009/7930",
      tailles=[
          T("6Jx15 ET45", "195/65 R15 91T", kw=(72, 63, 78, 83)),
          T("6.5Jx16 ET49", "205/55 R16 91H / 91V ; 205/60 R16 94H", kw=(72, 63, 78, 83, 85, 96, 99)),
          T("6.5Jx17 ET49", "205/55 R17 92V", kw=(85, 96, 99)),
      ]),
    G("Renault", "Scénic", "JM", r108(105), variantes=r"2\.0 dCi|2\.0 T", libelle="2.0 dCi / 2.0 T",
      source=K + "scenic/3928/jm-2003-2009/7930", tailles=[
          T("6.5Jx16 ET49", "205/60 R16 94V", kw=(110, 120)),
          T("6.5Jx17 ET49", "205/55 R17 92V", kw=(110, 120)),
      ]),
    G("Renault", "Scénic", "JZ", r5(105), annees=(None, 2011), source=K + "scenic/3928/jz-2009-2012/7931", tailles=[
        T("6.5Jx15 ET43", "195/65 R15 91H ; 205/65 R15 94H", kw=(96, 81)),
        T("6.5Jx16 ET47", "205/60 R16 92H / 92V", kw=(96, 118, 103)),
        T("6.5Jx17 ET47", "205/55 R17 92V / 91V", kw=(118, 103)),
    ]),
    G("Renault", "Scénic", "JZ", r5(105), annees=(2012, None), libelle="phase 2",
      source=K + "scenic/3928/jz-2012-2016/7932", tailles=[
          T("6.5Jx15 ET43", "195/65 R15 91T ; 205/65 R15 94H", kw=(85, 96, 81)),
          T("6.5Jx15 ET47", "205/65 R15 94H", kw=(96,)),
          T("6.5Jx16 ET47", "205/60 R16 92H", kw=(96, 118, 103)),
          T("6.5Jx17 ET47", "205/55 R17 94V", kw=(118, 103)),
      ]),
    G("Renault", "Scénic", "JFA", r5(), source=K + "scenic/3928/j9-2016-2020/7933", tailles=[
        T("6.5Jx20 ET33", "195/55 R20 95H", kw=(85, 97, 103, 116, 81, 70, 96, 118, 88, 110)),
    ]),
    G("Renault", "Scénic E-Tech", "RHN", r5(), source=K + "scenic-e-tech/3901/2023-now/7872", tailles=[
        T("7.5Jx19 ET46", "205/55 R19 97H", kw=(125, 160)),
        T("8Jx20 ET50", "235/45 R20 96V", kw=(125, 160)),
    ]),
    # ------------------------------------------------------------------ LAGUNA / TALISMAN / ESPACE
    G("Renault", "Laguna", "G", r108(105), source=K + "laguna/3919/x74-2001-2008/7911", tailles=[
        T("6.5Jx15 ET50", "195/65 R15 94H", kw=(82, 79, 88, 74, 96, 77, 120, 103, 99)),
        T("6.5Jx16 ET50", "205/55 R16 94V", kw=(110, 125, 152)),
    ]),
    G("Renault", "Laguna", "T", r5(130, "M14 x 1,5"), source=K + "laguna/3919/x91-2007-2010/7912", tailles=[
        T("6Jx16 ET42", "195/60 R16 89H", kw=(81, 103)),
        T("7Jx16 ET47", "205/60 R16 92H ; 215/60 R16 95V ; 215/55 R16 93V", kw=(81, 96, 110, 127, 131, 125, 150, 103)),
        T("7Jx17 ET47", "215/50 ZR17 95W", kw=(173, 175)),
        T("7.5Jx18 ET47", "225/45 ZR18 95W", kw=(173, 175)),
    ]),
    G("Renault", "Talisman", "L2M", r5(), annees=(None, 2019), source=K + "talisman/3930/2015-2020/7940", tailles=[
        T("6.5Jx16 ET41", "215/60 R16 95H", kw=(103, 81, 110, 96, 88)),
        T("7Jx17 ET43", "225/55 ZR17 97W", kw=(103, 81, 110, 147, 96, 118, 88, 165)),
        T("7.5Jx18 ET46", "245/45 ZR18 100W", kw=(147, 118, 110, 165)),
    ]),
    G("Renault", "Talisman", "L2M", r5(), annees=(2020, None), libelle="phase 2",
      source=K + "talisman/3930/2020-2022/7941", tailles=[
          T("7Jx17 ET43", "225/55 ZR17 97W", kw=(103, 117, 118, 139)),
          T("7.5Jx18 ET46", "245/45 ZR18 100W", kw=(103, 117, 118, 139)),
      ]),
    G("Renault", "Espace", "JK", r108(None, "M14 x 1,5"), source=K + "espace/3880/j81-2002-2014/7816", tailles=[
        T("6.5Jx16 ET50", "225/60 R16 97V", kw=(88, 96, 110, 120, 125, 100)),
        T("7Jx17 ET50", "225/55 ZR17 100W / 97W ; 225/55 R17 97V", kw=(127, 110, 102, 120, 133, 177)),
    ]),
    G("Renault", "Espace", "RFC", r5(None, "M14 x 1,5"), annees=(None, 2019), source=K + "espace/3880/jfc-2015-2020/7817",
      tailles=[
          T("7Jx17 ET37", "235/65 R17 104V", kw=(147, 118, 96)),
          T("7.5Jx18 ET39", "235/60 R18 103V", kw=(165, 118, 147, 139)),
      ]),
    G("Renault", "Espace", "RFC", r5(None, "M14 x 1,5"), annees=(2020, None), libelle="phase 2",
      source=K + "espace/3880/jfc-2020-2023/7818", tailles=[
          T("7.5Jx18 ET39", "235/60 R18 103V", kw=(165, 118, 139)),
      ]),
    G("Renault", "Espace", "RHN", r5(110), source=K + "espace/3880/2023-now/7819", tailles=[
        T("7Jx19 ET32", "205/55 R19", kw=(146,)),
        T("8Jx20 ET40", "235/45 R20", kw=(146,)),
    ]),
    # ------------------------------------------------------------------ SUV
    G("Renault", "Kadjar", "HA", r5(), annees=(None, 2017), source=K + "kadjar/3883/ha-hl-2015-2018/7822", tailles=[
        T("6.5Jx16 ET40", "215/65 R16 98H", kw=(96, 81, 120)),
    ]),
    G("Renault", "Kadjar", "HA", r5(), annees=(2018, None), libelle="phase 2",
      source=K + "kadjar/3883/ha-hl-2018-2024/7823", tailles=[
          T("6.5Jx16 ET40", "215/65 R16 98H", kw=(103, 85, 81)),
          T("7Jx17 ET40", "215/60 R17 96H", kw=(118, 110)),
      ]),
    G("Renault", "Austral", "HCB", r5(110), source=K + "austral/3875/2022-now/7793", tailles=[
        T("7Jx17 ET35", "215/65 R17 99V", kw=(96, 103)),
        T("7.5Jx18 ET45", "235/55 R18 100V", kw=(96, 116, 103)),
        T("7Jx19 ET32", "205/55 R19 97V", kw=(147, 96, 116)),
        T("8Jx20 ET40", "235/45 R20", kw=(147,)),
    ]),
    G("Renault", "Arkana", "LJL", Fixation(5, "114.3", "66.1", "M12 x 1,25", "ECROUS", None),
      source=K + "arkana/3874/cmf-b-2019-2024/7791", tailles=[
          T("7Jx17 ET35", "215/60 R17 96H", kw=(103, 116, 105)),
          T("7Jx18 ET35", "215/55 R18 95H", kw=(103, 116, 105)),
      ]),
    G("Renault", "Koleos", "HY", Fixation(5, "114.3", "66.1", "M12 x 1,25", "ECROUS", 108),
      source=K + "koleos/3891/hy-2007-2011/7837", tailles=[
          T("6.5Jx17 ET40", "225/60 R17 99H", kw=(127, 110, 126)),
          T("7Jx18 ET40", "225/55 R18 98H", kw=(127, 110, 126)),
      ]),
    G("Renault", "Koleos", "HZG", Fixation(5, "114.3", "66.1", "M12 x 1,25", "ECROUS", None), annees=(None, 2018),
      source=K + "koleos/3891/hc-2016-2020/7839", tailles=[
          T("7Jx17 ET35", "225/65 R17 102H", kw=(96, 130, 128)),
          T("7Jx18 ET35", "225/60 R18 100H", kw=(130, 128)),
      ]),
    G("Renault", "Koleos", "HZG", Fixation(5, "114.3", "66.1", "M12 x 1,25", "ECROUS", None), annees=(2019, None),
      libelle="phase 2", source=K + "koleos/3891/hc-2019-2024/7840", tailles=[
          T("7Jx17 ET35", "225/65 R17 102H", kw=(116, 110, 140, 135)),
          T("7Jx18 ET35", "225/60 R18 100H", kw=(116, 110, 140, 135)),
      ]),
    # ------------------------------------------------------------------ UTILITAIRES
    G("Renault", "Kangoo", "KC", r4(90), annees=(None, 2002), source=K + "kangoo/3884/kc-kw-1997-2003/7824", tailles=[
        T("5Bx13 ET36", "LT165/70 R13 88/86S ; 165/70 R13 83S", kw=(43, 55, 63, 48, 70, 60, 59, 41)),
        T("5.5Jx14 ET36", "165/70 R14 81S", kw=(43, 55, 63, 48, 70, 60, 59, 41)),
    ]),
    G("Renault", "Kangoo", "KC", r4(90), annees=(2003, None), libelle="phase 2",
      source=K + "kangoo/3884/kc-kw-2003-2007/7825", tailles=[
          T("5Bx13 ET36", "LT165/70 R13 88/86S ; 165/70 R13 83S", kw=(55, 63, 48, 70)),
          T("5Jx13 ET36", "165/70 R13 83S ; LT165/70 R13 88/86S", kw=(66, 52, 63)),
          T("5.5Jx14 ET36", "165/70 R14 81S", kw=(55, 63, 66, 48, 52, 70)),
      ]),
    G("Renault", "Kangoo", "KW", r108(110), annees=(None, 2012), source=K + "kangoo/3884/fc-fw-2008-2013/7826", tailles=[
        T("5.5Jx14 ET44", "185/70 R14 88T", kw=(84, 63, 74, 64, 78)),
        T("6Jx15 ET44", "195/65 R15 91T", kw=(84, 63, 74, 64, 78)),
    ]),
    G("Renault", "Kangoo", "KW", r108(110), annees=(2013, None), libelle="phase 2",
      source=K + "kangoo/3884/fc-fw-2013-2022/7827", tailles=[
          T("5.5Jx14 ET44", "185/70 R14 88T", kw=(84, 81, 66, 55)),
          T("6Jx15 ET44", "195/65 R15 91T", kw=(84, 81, 66, 55)),
      ]),
    G("Renault", "Kangoo", "KFB", r5(105), source=K + "kangoo/3884/xfk-2021-now/7830", tailles=[
        T("6.5Jx16 ET40", "205/60 R16 96H", kw=(75, 96, 55, 70, 85, 90)),
    ]),
    G("Renault", "Trafic", "X83", Fixation(5, "118", "71.1", "M14 x 1,5", "VIS", None), annees=(None, 2005),
      source=K + "trafic/3905/x83-2001-2006/7877", tailles=[
          T("6Jx16 ET50", "LT195/65 R16 100S", kw=(58, 74, 88, 99)),
      ]),
    G("Renault", "Trafic", "X82", r5(160, "M14 x 1,5"), annees=(None, 2018), source=K + "trafic/3905/x82-2014-2019/7879",
      tailles=[
          T("6Jx16 ET50", "LT215/65 R16 106/104T ; LT205/65 R16 107/105T", kw=(103, 70, 88, 92, 107, 66, 85)),
      ]),
    G("Renault", "Trafic", "X82", r5(160, "M14 x 1,5"), annees=(2019, 2020), libelle="phase 2",
      source=K + "trafic/3905/x82-2019-2021/7880", tailles=[
          T("6Jx16 ET50", "LT205/65 R16 107/105T ; 195/75 R16 ; LT215/65 R16 106/104T", kw=(70, 85, 103, 88, 107, 125)),
      ]),
    G("Renault", "Trafic", "X82", r5(160, "M14 x 1,5"), annees=(2021, None), libelle="phase 3",
      source=K + "trafic/3905/x82-2021-now/7881", tailles=[
          T("6Jx16 ET50", "LT215/65 R16 106/104T ; LT205/65 R16 107/105T", kw=(110, 81, 125, 96)),
          T("6Jx17 ET50", "LT215/60 R17 109/107T", kw=(125,)),
      ]),
]
