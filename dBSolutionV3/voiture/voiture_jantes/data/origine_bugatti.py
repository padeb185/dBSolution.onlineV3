"""
Jantes d'origine — Bugatti (Veyron 16.4, Chiron).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / bugatti »), une page par modèle : fixation (entraxe,
alésage, filetage, vis ; couple absent de la source) et montes marquées « OEM », décalées avant / arrière.
Veyron : même monte pour la 16.4 et la Super Sport dans la source ; appliquée aussi aux Grand Sport / Vitesse (même génération).
Chiron : même monte pour la Chiron et la Super Sport ; Pur Sport exclue (jantes et aérodynamique propres, absente de la source).
Non repris : Divo, Centodieci, W16 Mistral, La Voiture Noire, Bolide, Brouillard, Tourbillon, EB110 et types d'avant-guerre
(pages non consultées ou absentes de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/bugatti/"
P = "Bugatti"
F = Fixation(5, "130", "71.6", "M14 x 1,5", "VIS", None)

JANTES = [
    G(P, "Veyron", "16.4", F, source=K + "veyron/341/2005-2015/735", tailles=[
        T("10Jx20 ET40", "265/35 ZR20 99Y", jante_ar="14Jx21 ET60", pneu_ar="365/25 ZR21 108Y"),
    ]),
    G(P, "Chiron", "Chiron", F, phase="1", exclure=r"Pur Sport", source=K + "chiron/336/2015-2022/730", tailles=[
        T("10Jx20 ET55", "285/30 ZR20 99Y", jante_ar="13.5Jx21 ET72", pneu_ar="355/25 ZR21 107Y"),
    ]),
]
