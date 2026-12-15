"""
Jantes d'origine — AM General (Hummer H1).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / hummer / h1 ») : fixation (entraxe, alésage, filetage,
écrous) et montes marquées « OEM » ; couple de serrage absent de la source.
Jante 8.25Jx16.5 saisie 8J (une seule décimale possible pour la largeur).
V8 essence 5.7 et Duramax 6.6 (2006) absents de la page source : jante 16,5" commune à toute la génération appliquée ;
jante 17" réservée aux 6.5 diesel / turbo diesel (seuls marqués OEM en 17").
Non repris : HMMWV (M998 / M1097 / M1114) et M35A2, véhicules militaires absents de la source.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/hummer/h1/2142/1992-2006/4356"
F_H1 = Fixation(8, "165.1", "117", '9/16" - 18 UNF', "ECROUS", None)
R825 = "Jante réelle 8.25Jx16.5 ET50 (largeur saisie 8J : une seule décimale possible)."

JANTES = [
    G("AM General", "Hummer H1", "H1", F_H1, source=K, remarques=R825, tailles=[
        T("8Jx16.5 ET50", "37x12.50 R16.5 LT 120Q"),
        T("8.5Jx17 ET50", "37x12.50 R17 LT 120Q", variantes=r"6\.5"),
    ]),
]
