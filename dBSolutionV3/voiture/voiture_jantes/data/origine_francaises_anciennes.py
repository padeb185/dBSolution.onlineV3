"""
Jantes d'origine — françaises anciennes (Peugeot 504 et 604, Renault Trafic I et Master I, Alpine A110 Berlinette).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / peugeot », « renault », « alpine ») : fixation (entraxe,
alésage, filetage, écrous, couple quand donné) et montes marquées « OEM ». Quand plusieurs pneus d'origine partagent la même
jante, un seul est saisi et les autres sont notés en remarque.
Non repris : Fuego (aucune monte OEM), Alpine A310 (jantes sans déport) ; les autres modèles français d'avant 1990
(Renault 4 à 25, Citroën 2CV à Visa, Talbot, Simca, Matra) ne figurent pas ou n'ont pas de monte OEM dans la source.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/"
F_PEU = Fixation(4, "140", "63.5", "M12 x 1,25", "ECROUS", None)
PEU = [T("5.5Jx14 ET25", "175 SR14 88S"), T("6Jx15 ET19", "190/65 HR15 89H")]
R_TRX = "Monte 15 pouces : pneus Michelin TRX (190/65 R 390 en cote millimétrique)."
TRAFIC = [T("6Jx14 ET43", "195 SR14"), T("5.5Jx14 ET36", "185/75 SR14"), T("5.5Jx15 ET36", "6.70 R15 LT")]

JANTES = [
    G("Peugeot", "504", "504", F_PEU, phase="1", libelle="berline", source=K + "peugeot/504/3738/1968-1984/7542",
      remarques=R_TRX + " Pick-up 1.9 D : 5x140, voir la source.", tailles=PEU),
    G("Peugeot", "504 Coupé / Cabriolet", "504", F_PEU, phase="C", libelle="coupé", source=K + "peugeot/504/3738/1968-1984/7542",
      remarques="Page commune à toute la gamme 504 ; " + R_TRX, tailles=PEU),
    G("Peugeot", "604", "604", Fixation(4, "140", "63.5", "M14 x 1,5", "ECROUS", None), source=K + "peugeot/604/3741/1977-1987/7546",
      remarques=R_TRX, tailles=[T("5.5Jx14 ET25", "175 HR14 88H"), T("6Jx15 ET19", "190/65 HR15 89H")]),
    G("Renault", "Trafic", "T1", Fixation(4, "160", "100", "M14 x 1,5", "ECROUS", 120), source=K + "renault/trafic/3905/tx-1980-2001/7876",
      remarques="Autres montes d'origine : 205 SR14 sur 6Jx14 ET43 ; 175 SR14 et 165 SR14 sur 5.5Jx14 ET36.", tailles=TRAFIC),
    G("Renault", "Master", "T35", Fixation(5, "190", "141.5", "M14 x 1,5", "ECROUS", None), source=K + "renault/master/3895/t-p-1980-1997/7853",
      remarques="Autres pneus d'origine sur la même jante : LT175, LT185, LT205 et LT215 SR16 C.",
      tailles=[T("5.5JKx16 ET65", "LT195 SR16 C")]),
    G("Alpine", "A110", "A110 Berlinette", Fixation(3, "150", "60.1", "M12 x 1,25", "ECROUS", None), source=K + "alpine/a110/65/1961-1977/113",
      remarques="1600 SC / SX (1973) : 4x140, jante 5Jx13 ET10 et pneu 165 HR13 selon la source.",
      tailles=[T("4.5Jx13 ET10", "145 HR13", jante_ar="5Jx13 ET3", pneu_ar="155 HR13", variantes=r"^A110 (956|1100|1300|1600 S )")]),
]
