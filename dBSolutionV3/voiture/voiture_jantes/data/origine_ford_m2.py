"""
Jantes d'origine — Ford, modèles manquants (lot 2) : Scorpio, Orion, Cougar, StreetKa, Transit (2000-2006 et 2014-2021).

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / ford »), une page par génération (marché européen).
Montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
Non repris : Explorer et Capri électriques (la source n'a que l'Explorer U625 thermique), GT, Bronco.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/ford/"
F = "Ford"


def q(type_fixation="ECROUS", couple=None):
    return Fixation(4, "108", "63.4", "M12 x 1,5", type_fixation, couple)


JANTES = [
    G(F, "Scorpio", "Scorpio", Fixation(5, "112", "63.4", "M12 x 1,5", "ECROUS", None),
      source=K + "scorpio/1565/1985-1994/3143", remarques="Pneus parfois sans indice dans la source.", tailles=[
          T("5.5Jx14 ET38", "175 R14", kw=(66,)),
          T("6Jx14 ET38", "185/70 R14 88H", kw=(85,)),
          T("6Jx15 ET38", "195/65 HR15 91H ; 195/65 R15 91H ; 205/60 VR15", kw=(51, 66, 68, 77, 85, 88, 92, 96, 110)),
      ]),
    G(F, "Orion", "Orion", q("VIS", 115), source=K + "orion/1561/afd-1983-1986/3133", tailles=[
        T("5.5Jx13 ET41", "175/70 SR13 78S", kw=(40, 51, 58, 77)),
    ]),
    G(F, "Cougar", "MC", q(), source=K + "cougar/1521/1998-2002/2985", tailles=[
        T("6Jx15 ET46", "195/60 R15 91V", kw=(96, 125)),
        T("7Jx17 ET49.5", "215/45 ZR17 87W", kw=(151,)),
    ]),
    G(F, "StreetKa", "StreetKa", q(), source=K + "streetka/1568/2003-2006/3148", tailles=[
        T("6Jx16 ET34", "195/45 R16 80V", kw=(70,)),
    ]),
    G(F, "Transit", "V184 / V347", Fixation(5, "160", "65.1", "M14 x 2,0", "ECROUS", None),
      source=K + "transit/1503/2000-2006/2944", tailles=[
          T("5.5Jx15 ET60", "195/70 R15 104R", kw=(63, 66, 74, 85, 92, 101, 107)),
          T("5.5Jx16 ET56", "195/65 R16 104R ; 205/65 R16 110R ; 215/75 R16 113R", kw=(63, 66, 74, 85, 92, 101, 107)),
      ]),
    G(F, "Transit", "V363", Fixation(5, "160", "65.1", "M14 x 1,5", "ECROUS", 204), libelle="5x160",
      source=K + "transit/1503/2014-2021/2946", tailles=[
          T("6.5Jx15 ET60", "215/65 R15", kw=(77, 96, 117, 125, 136)),
          T("6.5Jx16 ET60", "215/65 R16 ; 235/65 R16", kw=(77, 96, 117, 125, 136)),
      ]),
    G(F, "Transit", "V363", Fixation(6, "180", "138.8", "M14 x 2,0", "ECROUS", 204), libelle="6x180 (roues jumelées)",
      source=K + "transit/1503/2014-2021/2946", remarques="Fixation des versions à roues arrière jumelées.", tailles=[
          T("5Jx16 ET109", "185/75 R16", kw=(96, 117, 125)),
          T("5.5Jx16 ET109", "185/75 R16", kw=(96, 117, 125)),
      ]),
]
