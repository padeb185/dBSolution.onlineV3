"""
Jantes d'origine — BMW, lot 2 : Série 5, Série 6 (dont Gran Turismo G32), Série 7, Série 8, X5, X6, X7.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / bmw »), une page par génération et par phase :
fixation (entraxe, alésage, filetage, type, couple) et montes marquées « OEM », avec les puissances (kW) des
versions qui les reçoivent. Montes décalées (avant / arrière) reprises telles quelles. Matière non indiquée.
Non repris : montes réservées aux versions xDrive / xi quand la puissance est partagée avec une propulsion
(Série 5 E60 7.5Jx17 ET43), Série 7 L7 (8Jx16 ET23), Série 6 F12 LCI et X5 G65 (absents des versions CarsCosts
ou de la source), générations anciennes (E12, E28, E34, E24, E23, E32, E31).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/bmw/"


def m12(couple=120, alesage="72.6"):
    return Fixation(5, "120", alesage, "M12 x 1,5", "VIS", couple)


def m14_15(alesage="72.6"):
    return Fixation(5, "120", alesage, "M14 x 1,5", "VIS", 140)


def m14(alesage="72.6"):
    return Fixation(5, "120", alesage, "M14 x 1,25", "VIS", 140)


def u112():
    return Fixation(5, "112", "66.6", "M14 x 1,25", "VIS", 140)


S5, S6, S7, S8 = K + "5-series/250/", K + "6-series/282/", K + "7-series/252/", K + "8-series/253/"
X5, X6, X7 = K + "x5/273/", K + "x6/275/", K + "x7/277/"

JANTES = [
    # ------------------------------------------------------------------ SÉRIE 5
    G("BMW", "Série 5", "E39", m12(115, "74.1"), source=S5 + "e39-1995-2004/502", tailles=[
        T("6.5Jx15 ET18", "205/65 R15 94V", kw=(100, 120, 125)),
        T("7Jx15 ET20", "225/60 R15 96V ; 225/60 R15 94V ; 205/65 R15 94V",
          kw=(85, 100, 105, 110, 120, 125, 135, 141, 142)),
        T("7Jx16 ET20", "225/55 R16 94V ; 225/55 R16 95V", kw=(142, 170, 173, 180, 210)),
        T("8Jx17 ET20", "235/45 ZR17 94W", jante_ar="9Jx17 ET26", pneu_ar="255/40 ZR17 94W", kw=(170,)),
    ]),
    G("BMW", "Série 5", "E60", m12(120), annees=(None, 2006), source=S5 + "e60-e61-2003-2007/503", tailles=[
        T("7Jx16 ET20", "225/55 ZR16 93W ; 225/55 ZR16 95W (Touring)", kw=(110, 120, 125, 130, 141, 160, 170, 190)),
        T("7.5Jx17 ET20", "225/50 ZR17 94W", kw=(200, 225, 245, 270)),
    ]),
    G("BMW", "Série 5", "E60", m12(120), annees=(2007, None), libelle="LCI", source=S5 + "e60-e61-2007-2010/504",
      tailles=[
          T("7Jx16 ET20", "225/55 ZR16 93W ; 225/55 ZR16 95W (Touring)", kw=(120, 125, 130, 140, 145, 160)),
          T("7.5Jx17 ET20", "225/50 ZR17 94W", kw=(173, 200, 210, 225, 270)),
          T("8Jx17 ET20", "225/50 ZR17 94W", kw=(270,)),
      ]),
    G("BMW", "Série 5", "F10", m14(), annees=(None, 2012), source=S5 + "f10-f11-2009-2013/505", tailles=[
        T("8Jx17 ET30", "225/55 ZR17 97W", kw=(135, 150, 160, 180, 190, 200, 220, 225, 230, 250)),
        T("8Jx18 ET30", "245/45 ZR18 96Y", kw=(300,)),
        T("8.5Jx19 ET33", "245/40 ZR19 94Y", jante_ar="9Jx19 ET44", pneu_ar="275/35 ZR19 96Y", kw=(280,)),
        T("8.5Jx19 ET33", "245/40 ZR19 98Y (Touring)", kw=(280,)),
    ]),
    G("BMW", "Série 5", "F10", m14(), annees=(2013, None), libelle="LCI", source=S5 + "f10-f11-2013-2017/506",
      tailles=[
          T("8Jx17 ET30", "225/55 ZR17 97W", kw=(105, 110, 135, 140, 160, 180, 190, 225, 230, 250)),
          T("8Jx18 ET30", "245/45 ZR18 96Y", kw=(330,)),
          T("8.5Jx19 ET33", "245/40 ZR19 94Y", jante_ar="9Jx19 ET44", pneu_ar="275/35 ZR19 96Y", kw=(280,)),
          T("8.5Jx19 ET33", "245/40 ZR19 98Y (Touring)", kw=(280,)),
      ]),
    G("BMW", "Série 5", "G30", u112(), annees=(None, 2019), source=S5 + "g30-g31-g38-2016-2020/507", tailles=[
        T("7.5Jx17 ET27", "225/55 R17 97H ; 225/55 ZR17 97Y", kw=(110, 135, 140, 170, 185, 195, 235, 250)),
        T("8Jx19 ET30", "245/40 ZR19 98Y", jante_ar="9Jx19 ET44", pneu_ar="275/35 ZR19 100Y", kw=(294, 340, 390)),
    ]),
    G("BMW", "Série 5", "G30", u112(), annees=(2020, None), libelle="LCI", source=S5 + "g30-g31-g38-2020-2024/508",
      tailles=[
          T("7.5Jx17 ET27", "225/55 ZR17 97Y ; 225/55 ZR17 101Y",
            kw=(110, 135, 140, 150, 180, 185, 210, 215, 245, 250, 290)),
          T("8Jx18 ET30", "245/45 R18 100V ; 245/45 R18 100H ; 245/45 ZR18 100Y", kw=(180, 185, 215, 250)),
          T("8Jx18 ET30", "245/45 ZR18 100Y", jante_ar="9Jx18 ET44", pneu_ar="275/40 ZR18 103Y", kw=(140,)),
          T("8Jx19 ET30", "245/40 ZR19 98Y", jante_ar="9Jx19 ET44", pneu_ar="275/35 ZR19 100Y", kw=(215, 390)),
      ]),
    G("BMW", "Série 5", "G60", u112(), source=S5 + "g60-g61-g68-2023-now/509", tailles=[
        T("7.5Jx18 ET23", "225/55 ZR18 102Y", kw=(153, 220)),
        T("8.5Jx19 ET29", "245/45 ZR19 102Y", kw=(145, 153, 220, 223, 280, 360)),
    ]),
    # ------------------------------------------------------------------ SÉRIE 6
    G("BMW", "Série 6", "E63", m12(115), annees=(None, 2006), source=S6 + "e63-e64-2003-2007/619", tailles=[
        T("7.5Jx17 ET14", "245/50 ZR17 99W", kw=(190,)),
        T("8Jx18 ET14", "245/45 ZR18 96W", kw=(245, 270)),
    ]),
    G("BMW", "Série 6", "E63", m12(115), annees=(2007, None), libelle="LCI", source=S6 + "e63-e64-2007-2010/620",
      tailles=[
          T("7.5Jx17 ET14", "245/50 ZR17 99W", kw=(200, 210)),
          T("8Jx18 ET14", "245/45 ZR18 96W", kw=(270,)),
      ]),
    G("BMW", "Série 6", "F12", m14(), source=S6 + "f06-f12-f13-2011-2015/621", tailles=[
        T("8Jx17 ET30", "225/55 ZR17 97Y", kw=(230, 235)),
        T("8Jx18 ET30", "245/45 ZR18 96Y", kw=(300, 330)),
    ]),
    G("BMW", "Série 6", "G32", u112(), source=K + "6-series-gran-turismo/251/g32-2017-2020/510", tailles=[
        T("7.5Jx17 ET27", "225/60 ZR17 99Y", kw=(140, 190, 195, 235, 250)),
    ]),
    # ------------------------------------------------------------------ SÉRIE 7
    G("BMW", "Série 7", "E38", m12(115), annees=(None, 1997), source=S7 + "e38-1994-1998/514", tailles=[
        T("7.5Jx16 ET20", "235/60 ZR16 100W", kw=(105, 142, 160, 173, 210, 240)),
    ]),
    G("BMW", "Série 7", "E38", m12(115), annees=(1998, None), libelle="LCI", source=S7 + "e38-1998-2001/515",
      tailles=[
          T("7.5Jx16 ET20", "235/60 ZR16 100W", kw=(105, 135, 142, 175, 180, 210, 240)),
      ]),
    G("BMW", "Série 7", "E65", m14_15(), annees=(None, 2004), source=S7 + "e65-e66-e67-e68-2001-2005/516", tailles=[
        T("8Jx17 ET24", "245/55 ZR17 102W", kw=(160, 170, 190, 200, 245)),
        T("8Jx18 ET24", "245/50 ZR18 100W", kw=(327,)),
    ]),
    G("BMW", "Série 7", "E65", m14_15(), annees=(2005, None), libelle="LCI",
      source=S7 + "e65-e66-e67-e68-2005-2008/517", tailles=[
          T("8Jx17 ET24", "245/55 ZR17 102W", kw=(170, 190, 225, 270)),
          T("8Jx18 ET24", "245/50 ZR18 100W", kw=(220, 242, 327)),
      ]),
    G("BMW", "Série 7", "F01", m14(), annees=(None, 2011), source=S7 + "f01-f02-f03-f04-2008-2012/518", tailles=[
        T("8Jx17 ET30", "245/55 ZR17 102W", kw=(180, 190)),
        T("8Jx18 ET30", "245/50 ZR18 100Y", kw=(225, 240, 300)),
        T("8.5Jx19 ET25", "245/45 ZR19 98Y", jante_ar="9.5Jx19 ET39", pneu_ar="275/40 ZR19 101Y", kw=(342, 400)),
    ]),
    G("BMW", "Série 7", "F01", m14(), annees=(2012, None), libelle="LCI", source=S7 + "f01-f02-f03-f04-2012-2015/519",
      tailles=[
          T("8Jx17 ET30", "245/55 ZR17 102W", kw=(190,)),
          T("8Jx18 ET30", "245/50 ZR18 100Y", kw=(230, 235, 280, 330)),
          T("8.5Jx19 ET25", "245/45 ZR19 98Y", jante_ar="9.5Jx19 ET39", pneu_ar="275/40 ZR19 101Y", kw=(260, 400)),
      ]),
    G("BMW", "Série 7", "G11", u112(), annees=(None, 2018), source=S7 + "g11-g12-2015-2019/520", tailles=[
        T("7.5Jx17 ET27", "225/60 ZR17 99Y", kw=(195, 235, 240, 330)),
        T("8Jx18 ET30", "245/50 ZR18 100Y", kw=(170, 190, 195, 235, 240, 294, 330)),
        T("8.5Jx20 ET25", "245/40 ZR20 99Y", jante_ar="10Jx20 ET41", pneu_ar="275/35 ZR20 102Y", kw=(448,)),
    ]),
    G("BMW", "Série 7", "G11", u112(), annees=(2019, None), libelle="LCI", source=S7 + "g11-g12-2019-2022/521",
      tailles=[
          T("7.5Jx17 ET27", "225/60 ZR17 99Y", kw=(195, 210, 235, 250)),
          T("8Jx18 ET30", "245/50 ZR18 100Y", kw=(195, 210, 235, 250, 290, 294, 390)),
          T("8.5Jx20 ET25", "245/40 ZR20 99Y", jante_ar="10Jx20 ET41", pneu_ar="275/35 ZR20 102Y", kw=(390, 430)),
      ]),
    G("BMW", "Série 7", "G70", u112(), source=S7 + "g70-2022-now/522", tailles=[
        T("8.5Jx19 ET26", "245/50 ZR19 105Y", kw=(220, 360)),
        T("9Jx20 ET24", "255/45 ZR20 105Y", jante_ar="10.5Jx20 ET44", pneu_ar="285/40 ZR20 108Y", kw=(220, 360)),
        T("9Jx21 ET24", "255/40 ZR21 102Y", jante_ar="10.5Jx21 ET44", pneu_ar="285/35 ZR21 105Y",
          kw=(220, 360, 420)),
    ]),
    # ------------------------------------------------------------------ SÉRIE 8
    G("BMW", "Série 8", "G15", u112(), source=S8 + "g14-g15-g16-2018-2022/524", tailles=[
        T("8Jx18 ET30", "245/45 ZR18 100Y", jante_ar="9Jx18 ET41", pneu_ar="275/40 ZR18 103Y", kw=(235, 250)),
        T("8Jx19 ET26", "245/40 ZR19 98Y", jante_ar="9Jx19 ET41", pneu_ar="275/35 ZR19 100Y", kw=(235, 245, 250)),
        T("8Jx20 ET26", "245/35 ZR20 95Y", jante_ar="9Jx20 ET41", pneu_ar="275/30 ZR20 97Y", kw=(390,)),
    ]),
    # ------------------------------------------------------------------ X5
    G("BMW", "X5", "E53", m14_15(), annees=(None, 2002), source=X5 + "e53-1999-2003/585", tailles=[
        T("7.5Jx17 ET40", "235/65 R17 104H", kw=(135, 170, 210, 255)),
    ]),
    G("BMW", "X5", "E53", m14_15(), annees=(2003, None), libelle="LCI", source=X5 + "e53-2003-2006/586", tailles=[
        T("7.5Jx17 ET40", "235/65 R17 104H", kw=(160, 170)),
        T("8.5Jx18 ET48", "255/55 R18 105V", kw=(235,)),
        T("9.5Jx20 ET45", "275/40 ZR20 102W", jante_ar="10.5Jx20 ET30", pneu_ar="315/35 ZR20 106W", kw=(265,)),
    ]),
    G("BMW", "X5", "E70", m14("74.1"), annees=(None, 2009), source=X5 + "e70-2006-2010/587", tailles=[
        T("8.5Jx18 ET46", "255/55 R18 109V", kw=(173, 200, 210, 261)),
    ]),
    G("BMW", "X5", "E70", m14("74.1"), annees=(2010, None), libelle="LCI", source=X5 + "e70-2010-2013/588", tailles=[
        T("8.5Jx18 ET46", "255/55 R18 109V", kw=(180, 225)),
        T("9Jx19 ET48", "255/50 R19 107V", kw=(300,)),
        T("9Jx19 ET37", "255/50 R19 107V", jante_ar="10Jx19 ET20", pneu_ar="285/45 R19 111V", kw=(280,)),
    ]),
    G("BMW", "X5", "F15", m14("74.1"), source=X5 + "f15-2013-2018/589", tailles=[
        T("8.5Jx18 ET46", "255/55 R18 109V", kw=(160, 170, 190, 225, 230)),
        T("9Jx19 ET48", "255/50 ZR19 107W", kw=(330,)),
        T("9Jx19 ET48", "255/50 ZR19 107W", jante_ar="10Jx19 ET53", pneu_ar="285/45 ZR19 111W", kw=(280,)),
    ]),
    G("BMW", "X5", "G05", u112(), annees=(None, 2022), source=X5 + "g05-g18-2018-2023/590", tailles=[
        T("8.5Jx18 ET44", "255/55 ZR18 109W", kw=(170, 195, 210, 245, 250)),
        T("9Jx19 ET38", "265/50 ZR19 110W", kw=(250, 290, 340)),
        T("9Jx20 ET35", "275/45 ZR20 110W", kw=(390,)),
        T("9.5Jx21 ET37", "275/40 ZR21 107Y", jante_ar="10.5Jx21 ET43", pneu_ar="315/35 ZR21 111Y", kw=(294, 390)),
    ]),
    G("BMW", "X5", "G05", u112(), annees=(2023, None), libelle="LCI", source=X5 + "g05-g18-2023-now/591", tailles=[
        T("8.5Jx18 ET44", "255/55 ZR18 109W", kw=(219, 280, 360)),
        T("9Jx19 ET38", "265/50 ZR19 110W", kw=(259,)),
        T("9Jx20 ET35", "275/45 ZR20 110W ; 275/45 R20 110V", kw=(280, 390)),
        T("9.5Jx21 ET37", "275/40 ZR21 107Y", jante_ar="10.5Jx21 ET43", pneu_ar="315/35 ZR21 111Y", kw=(390,)),
    ]),
    # ------------------------------------------------------------------ X6
    G("BMW", "X6", "E71", m14("74.1"), annees=(None, 2011), source=X6 + "e71-2008-2012/596",
      remarques="Alésage indiqué par la source : 74,1 mm à l'avant, 72,6 mm à l'arrière.", tailles=[
          T("9Jx19 ET48", "255/50 R19 107V", jante_ar="9Jx19 ET18", pneu_ar="255/50 R19 107V",
            kw=(173, 180, 210, 225, 300)),
          T("10Jx20 ET40", "275/40 ZR20 106W", jante_ar="11Jx20 ET37", pneu_ar="315/35 ZR20 110W", kw=(357,)),
      ]),
    G("BMW", "X6", "E71", m14("74.1"), annees=(2012, None), libelle="LCI", source=X6 + "e71-2012-2014/597",
      remarques="Alésage indiqué par la source : 74,1 mm à l'avant, 72,6 mm à l'arrière.", tailles=[
          T("9Jx19 ET48", "255/50 R19 107V", jante_ar="9Jx19 ET18", pneu_ar="255/50 R19 107V", kw=(180, 225, 300)),
          T("10Jx20 ET40", "275/40 ZR20 106W", jante_ar="11Jx20 ET37", pneu_ar="315/35 ZR20 110W", kw=(280,)),
      ]),
    G("BMW", "X6", "F16", m14("74.1"), source=X6 + "f16-2014-2019/598", tailles=[
        T("9Jx19 ET48", "255/50 ZR19 107W", jante_ar="9Jx19 ET18", pneu_ar="255/50 ZR19 107W",
          kw=(190, 225, 230, 330)),
        T("9Jx19 ET48", "255/50 ZR19 107W", jante_ar="10Jx19 ET21", pneu_ar="285/45 ZR19 111W", kw=(280,)),
    ]),
    G("BMW", "X6", "G06", u112(), annees=(None, 2022), source=X6 + "g06-2019-2023/599", tailles=[
        T("9Jx19 ET38", "265/50 ZR19 110W", kw=(195, 210, 250)),
        T("9.5Jx21 ET37", "275/40 ZR21 107Y", jante_ar="10.5Jx21 ET43", pneu_ar="315/35 ZR21 111Y", kw=(294,)),
    ]),
    G("BMW", "X6", "G06", u112(), annees=(2023, None), libelle="LCI", source=X6 + "g06-2023-now/600", tailles=[
        T("9Jx19 ET38", "265/50 ZR19 110W", kw=(219, 280)),
        T("9Jx20 ET35", "275/45 ZR20 110Y", jante_ar="10.5Jx20 ET40", pneu_ar="305/40 ZR20 112Y",
          kw=(219, 259, 280)),
        T("9.5Jx21 ET37", "275/40 ZR21 107Y", jante_ar="10.5Jx21 ET43", pneu_ar="315/35 ZR21 111Y", kw=(390,)),
    ]),
    # ------------------------------------------------------------------ X7
    G("BMW", "X7", "G07", u112(), annees=(None, 2021), source=X7 + "g07-2018-2022/605", tailles=[
        T("8.5Jx20 ET35", "275/50 ZR20 113W", kw=(195, 245, 250)),
        T("9.5Jx21 ET36", "285/45 ZR21 113Y", kw=(294, 390)),
    ]),
    G("BMW", "X7", "G07", u112(), annees=(2022, None), libelle="LCI", source=X7 + "g07-2022-now/606", tailles=[
        T("8.5Jx20 ET35", "275/50 ZR20 113W", kw=(259, 280)),
        T("9.5Jx21 ET36", "285/45 ZR21 113Y", kw=(390,)),
    ]),
]
