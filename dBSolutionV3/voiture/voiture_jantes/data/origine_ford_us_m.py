"""
Jantes d'origine — Ford USA, modèles manquants : Transit V363 (marché nord-américain), E-Transit, F-150 1987-1991.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / ford » : Transit 250, E-Transit, F-150).
Montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
Non repris : F-450 (fixation 10x225 hors des limites du modèle CarsCosts), Thunderbird 1977-1988 (alésage non indiqué,
montes non marquées OEM, puissances différentes), LTD Panther, Tempo, Fairmont Fox, F-150 1980-1986 (absents de la
source ou pages australiennes), modèles d'avant 1977.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/ford/"
F = "Ford USA"
UNF = '1/2" - 20 UNF'


def c160(couple=204):
    return Fixation(5, "160", "65.1", "M14 x 1,5", "ECROUS", couple)


JANTES = [
    G(F, "Transit", "V363", c160(), phase="1", source=K + "transit-250/1505/2015-2019/2950", tailles=[
        T("6.5Jx16 ET60", "LT235/65 R16 121/119R", kw=(138, 205, 231)),
    ]),
    G(F, "Transit", "V363", c160(), phase="2", libelle="phase 2", source=K + "transit-250/1505/2020-now/2951", tailles=[
        T("6.5Jx16 ET60", "LT235/65 R16 121/119R", kw=(205, 231)),
    ]),
    G(F, "Transit", "V363", Fixation(6, "180", "138.1", "M14 x 2,0", "ECROUS", 204), phase="2", libelle="phase 2 HD 6x180",
      source=K + "transit-250/1505/2020-now/2951", remarques="Versions HD (roues arrière jumelées).", tailles=[
          T("6.5Jx16 ET101", "LT235/65 R16 121/119R", kw=(205, 231)),
      ]),
    G(F, "E-Transit", "V363 EV", c160(None), source=K + "e-transit/1460/2021-now/2698", tailles=[
        T("6.5Jx16 ET60", "LT235/65 R16 C 121/119R", kw=(135, 198)),
    ]),
    G(F, "F-150", "1980", Fixation(5, "139.7", "87.1", UNF, "ECROUS", 135), annees=(1987, None), libelle="1987-1991",
      source=K + "f-150/1474/1987-1991/2756", remarques="Page 1987-1991 ; la source n'a pas de page 1980-1986.", tailles=[
          T("6Jx15 ET0", "215/75 SR15", kw=(94, 108, 138, 157, 168)),
      ]),
]
