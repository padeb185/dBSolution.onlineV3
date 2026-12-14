"""
Jantes d'origine — Renault, modèles manquants (lot 2) : Fluence, Master III, Vel Satis, Avantime, Latitude.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / renault »), une page par génération et par phase.
Montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/renault/"
R = "Renault"


def c108(filetage="M14 x 1,5", couple=None):
    return Fixation(5, "108", "60.1", filetage, "VIS", couple)


def c114(filetage, couple):
    return Fixation(5, "114.3", "66.1", filetage, "VIS", couple)


JANTES = [
    G(R, "Fluence", "L38", c114("M12 x 1,5", 110), source=K + "fluence/3914/l30-2009-2013/7896", tailles=[
        T("6Jx15 ET43", "195/65 R15 91T", kw=(66, 70, 78, 81, 103)),
        T("6.5Jx15 ET43", "205/65 R15 94H", kw=(66, 70, 78, 81, 103)),
    ]),
    G(R, "Master", "X62", Fixation(6, "200", "142.1", "M14 x 1,5", "ECROUS", 235), libelle="roues jumelées 6x200",
      source=K + "master/3895/fv-jv-2010-2022/7856",
      remarques="Fixation des versions propulsion (roues arrière jumelées) ; les tractions sont en 5x130.", tailles=[
          T("5.5Jx16 ET110", "LT195/75 R16 105R ; LT195/75 R16 107/105R", kw=(92, 96, 100, 107, 110, 120)),
      ]),
    G(R, "Master", "X62", Fixation(5, "130", "89.1", "M14 x 1,5", "VIS", 172), libelle="traction 5x130",
      source=K + "master/3895/fv-jv-2010-2022/7856", remarques="Couple non indiqué pour certaines versions dans la source.",
      tailles=[
          T("6.5Jx16 ET66", "LT215/65 R16 109/107R ; LT225/65 R16 112/110R", kw=(57, 81, 92, 96, 100, 107, 110, 120)),
      ]),
    G(R, "Vel Satis", "BJ0", c108(couple=110), source=K + "vel-satis/3933/bj0-2002-2004/7945",
      remarques="Même monte sur les pages 2002-2004 et 2005-2009 (bj0-2005-2009/7946).", tailles=[
          T("7Jx17 ET50", "225/55 ZR17 101W", kw=(102, 110, 120, 125, 130, 133, 177)),
      ]),
    G(R, "Avantime", "DE0", c108("M12 x 1,5"), source=K + "avantime/3910/de0-2001-2004/7891", tailles=[
        T("7Jx16 ET42", "225/55 R16 95H", kw=(110, 123, 156)),
    ]),
    G(R, "Latitude", "L70", c114("M14 x 1,5", 130), source=K + "latitude/3920/l70-2010-2018/7914", tailles=[
        T("7Jx16 ET47", "205/60 R16 92H ; 215/60 R16 95V", kw=(81, 103, 130)),
        T("7Jx17 ET47", "215/60 R17 95V ; 225/50 ZR17 95W", kw=(103, 130, 177, 179)),
    ]),
]
