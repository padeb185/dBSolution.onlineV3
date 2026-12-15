"""
Jantes d'origine — Alpina.

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / bmw-alpina » ; l'adresse « alpina » renvoie une erreur) :
fixation (entraxe, alésage, filetage, boulons, couple) et montes marquées « OEM ». Montes décalées avant / arrière.
Non repris : B4 Gran Coupé G26 et B8 Gran Coupé G16 (seuls les pneus sont donnés, sans jante ni déport).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/bmw-alpina/"
P = "Alpina"


def e(couple):
    return Fixation(5, "120", "72.6", "M12 x 1,5", "VIS", couple)


def f(couple, filetage="M14 x 1,25"):
    return Fixation(5, "120", "72.6", filetage, "VIS", couple)


def g(couple):
    return Fixation(5, "112", "66.6", "M14 x 1,25", "VIS", couple)


def d(av, pav, ar, par):
    return T(av, pav, jante_ar=ar, pneu_ar=par)


E36 = [d("8Jx17 ET46", "235/40 R17 90Z", "9Jx17 ET46", "265/35 R17 92Z")]
E46 = [d("8Jx18 ET47", "225/40 R18", "9Jx18 ET48", "255/35 R18")]
G0X = [d("8.5Jx20 ET25", "255/45 ZR20 105Y", "10Jx20 ET41", "285/40 ZR20 108Y")]
G20 = [d("8.5Jx20 ET28", "255/30 ZR20 92Y", "9.5Jx20 ET38", "265/30 ZR20 94Y")]
R19 = "Monte 19 pouces d'origine (255/35 R19 et 265/35 R19) : jantes non renseignées par la source."
M12 = "La source indique M12 x 1,5 alors que les autres Alpina F-Series sont en M14 x 1,25 : à vérifier."

JANTES = [
    G(P, "B3", "E36", e(110), source=K + "b3/291/e36-1993-1999/635", tailles=E36),
    G(P, "B8", "E36", e(115), source=K + "b8/294/e36-1995-1998/653", tailles=E36),
    G(P, "B12", "E38", e(115), source=K + "b12/303/e38-1995-2001/683",
      tailles=[d("8Jx20 ET20", "245/40 R20 95Z", "9Jx20 ET26", "275/35 R20 98Z")]),
    G(P, "B3", "E46", e(115), source=K + "b3/291/e46-1999-2002/636",
      remarques="Mêmes montes pour la B3 S (e46-2002-2006/637).", tailles=E46),
    G(P, "Roadster", "E85", e(115), source=K + "roadster/307/e52-2002-2003/697",
      remarques="Roadster V8 sur base Z8 (E52 dans la source).",
      tailles=[d("9Jx20 ET22", "255/35 ZR20 93Y", "10Jx20 ET20", "285/30 ZR20 99Y")]),
    G(P, "Roadster S", "E85 Z4", e(115), source=K + "roadster/307/e85-2003-2006/698", tailles=[
        d("8Jx18 ET45", "225/40 ZR18 88Y", "9Jx18 ET38", "255/35 ZR18 90Y"),
        d("8.5Jx19 ET47", "235/35 ZR19 91Y", "9.5Jx19 ET47", "265/30 ZR19 93Y"),
    ]),
    G(P, "B5", "E60", e(120), source=K + "b5/293/e60-e61-2005-2010/648",
      tailles=[d("8.5Jx19 ET20", "245/40 R19", "9.5Jx19 ET24", "275/35 R19")]),
    G(P, "B6", "E63", e(115), source=K + "b6/304/e63-e64-2005-2007/686",
      tailles=[d("9Jx20 ET20", "255/35 ZR20 97Y", "10Jx20 ET22", "285/30 ZR20 99Y")]),
    G(P, "B7", "E65", f(140, "M14 x 1,5"), source=K + "b7/305/e65-e66-2003-2005/690",
      tailles=[d("9Jx21 ET24", "245/35 ZR21 96Y", "10.5Jx21 ET26", "285/30 ZR21 100Y")]),
    G(P, "D3", "E90", e(115), source=K + "d3/295/e90-e91-e92-2007-2010/656",
      remarques="D3 Bi-Turbo : 245/40 R18 (AV) et 265/40 R18 (AR) sur les mêmes jantes.",
      tailles=[d("8Jx18 ET34", "225/40 ZR18 88W", "9Jx18 ET36", "255/35 ZR18 90W")]),
    G(P, "B7", "F01", f(140), source=K + "b7/305/f01-f02-2009-2012/692",
      tailles=[d("8.5Jx21 ET24", "245/35 ZR21 96Y", "10Jx21 ET26", "285/30 ZR21 100Y")]),
    G(P, "D5", "F10", f(120), source=K + "d5/297/f10-f11-2011-2015/666",
      tailles=[d("8.5Jx20 ET33", "255/35 R20", "9.5Jx20 ET44", "285/30 R20")]),
    G(P, "B6", "F12", f(120), source=K + "b6/304/f06-f12-f13-2011-2015/688",
      tailles=[d("8.5Jx20 ET33", "255/35 ZR20 93Y", "9.5Jx20 ET44", "285/30 ZR20 99Y")]),
    G(P, "B3", "F30", f(120, "M12 x 1,5"), source=K + "b3/291/f30-f31-2013-2019/640", remarques=M12,
      tailles=[d("8Jx20 ET36", "245/30 ZR20 90Y", "9Jx20 ET47", "265/30 ZR20 94Y")]),
    G(P, "D3", "F30", f(120, "M12 x 1,5"), source=K + "d3/295/f30-f31-2013-2019/658", remarques=M12,
      tailles=[d("8Jx19 ET36", "245/35 ZR19 93Y", "9Jx19 ET47", "265/35 ZR19 98Y")]),
    G(P, "B4", "F32", f(120), source=K + "b4/292/f32-f33-2014-2017/644",
      tailles=[d("8Jx20 ET36", "245/30 ZR20 90Y", "9Jx20 ET47", "265/30 ZR20 94Y")]),
    G(P, "D4", "F32", f(120), source=K + "d4/296/f32-f33-2017-2019/663",
      tailles=[d("8Jx19 ET36", "245/35 ZR19 93Y", "9Jx19 ET47", "265/35 ZR19 98Y")]),
    G(P, "B7", "G11", g(140), source=K + "b7/305/g12-2016-2019/694", tailles=[
        d("8.5Jx20 ET25", "255/40 ZR20 101Y", "10Jx20 ET41", "295/35 ZR20 105Y"),
        d("8.5Jx21 ET25", "255/35 ZR21 98Y", "10Jx21 ET41", "295/30 ZR21 102Y"),
    ]),
    G(P, "B5", "G30", g(120), source=K + "b5/293/g30-g31-2017-2020/651",
      tailles=[d("8.5Jx20 ET25", "255/35 ZR20 97Y", "10Jx20 ET41", "295/30 ZR20 101Y")]),
    G(P, "D5", "G30", g(120), source=K + "d5/297/g30-g31-2017-2020/668",
      tailles=[d("8.5Jx20 ET25", "255/35 ZR20 97Y", "10Jx20 ET41", "295/30 ZR20 101Y")]),
    G(P, "XD3", "G01", g(140), source=K + "xd3/299/g01-2018-2021/674", tailles=G0X),
    G(P, "XD4", "G02", g(140), source=K + "xd4/300/g02-2018-2021/676", tailles=G0X),
    G(P, "B3", "G20", g(None), phase="1", libelle="phase 1", source=K + "b3/291/g20-g21-2019-2022/641", remarques=R19, tailles=G20),
    G(P, "B3", "G20", g(None), phase="2", libelle="phase 2", source=K + "b3/291/g20-g21-2022-2024/642", remarques=R19, tailles=G20),
    G(P, "D3 S", "G20", g(None), source=K + "d3/295/g20-g21-2020-2022/659", remarques=R19, tailles=G20),
    G(P, "XB7", "G07", g(140), source=K + "xb7/298/g07-2020-2022/670",
      remarques="La source ne donne que la monte avant (pas de jante arrière).", tailles=[T("9.5Jx21 ET36", "285/45 ZR21 113Y")]),
]
