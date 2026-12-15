"""
Jantes d'origine — Rivian (R1T, R1S).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / rivian »), une page par modèle (2021 / 2022 à
aujourd'hui) : fixation (entraxe, alésage, filetage, écrous, couple) et montes marquées « OEM », identiques pour toutes
les motorisations. Page source sans distinction de génération : montes appliquées aux Gen 1 et Gen 2 du référentiel.
Non repris : R2 et EDV (absents de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/rivian/"
P = "Rivian"
F = Fixation(5, "139.7", "64.1", "M14 x 1,5", "ECROUS", 190)
R = "Page source unique 2021-… (sans distinction Gen 1 / Gen 2)."


def _montes():
    return [
        T("8.5Jx20 ET48", "275/65 R20 118H"),
        T("8.5Jx21 ET48", "275/55 R21 116H"),
        T("8.5Jx22 ET48", "275/50 R22 115H"),
    ]


JANTES = [
    G(P, "R1T", "R1T Gen 1", F, source=K + "r1t/3944/2021-now/7969", tailles=_montes()),
    G(P, "R1T", "R1T Gen 2", F, source=K + "r1t/3944/2021-now/7969", remarques=R, tailles=_montes()),
    G(P, "R1S", "R1S Gen 1", F, source=K + "r1s/3943/2022-now/7968", tailles=_montes()),
    G(P, "R1S", "R1S Gen 2", F, source=K + "r1s/3943/2022-now/7968", remarques=R, tailles=_montes()),
]
