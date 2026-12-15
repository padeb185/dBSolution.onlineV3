"""
Jantes d'origine — Lucid (Air).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / lucid / air ») : fixation (entraxe, alésage,
filetage, écrous, couple) et montes marquées « OEM » (19" identique aux deux essieux, 20" et 21" décalées avant / arrière).
Répartition par finition selon la source : 19" (Pure, Touring, Grand Touring, Dream Edition Range), 20" (Pure, Touring,
Grand Touring), 21" (Touring, Grand Touring, Dream Edition Range et Performance).
Non repris : Sapphire (pneus d'origine 265/35 ZR20 / 295/30 ZR21 sans dimension de jante) ; Gravity (absent de la source).
"""
from ._outils import Fixation, G, T

F = Fixation(5, "120", "64.1", "M14 x 1,5", "ECROUS", 150)

JANTES = [
    G("Lucid", "Air", "Air", F, exclure=r"^Sapphire", source="https://koleso.ee/en/valuveljed/lucid/air/2921/2021-now/5812", tailles=[
        T("8Jx19 ET40", "245/45 ZR19 102Y", variantes=r"^(Pure|Touring|Grand Touring|Dream Edition Range)"),
        T("8.5Jx20 ET37", "245/40 ZR20 99Y", jante_ar="9.5Jx20 ET49.75", pneu_ar="265/40 ZR20 104Y",
          variantes=r"^(Pure|Touring|Grand Touring)"),
        T("8.5Jx21 ET37", "245/35 ZR21 99Y", jante_ar="9.5Jx21 ET49.75", pneu_ar="265/35 ZR21 103Y",
          variantes=r"^(Touring|Grand Touring|Dream Edition)"),
    ]),
]
