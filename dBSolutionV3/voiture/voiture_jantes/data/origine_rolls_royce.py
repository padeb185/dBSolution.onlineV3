"""
Jantes d'origine — Rolls-Royce (Phantom VII / VIII, Ghost I, Wraith, Dawn, Cullinan, Spectre).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / rolls-royce »), une page par génération : fixation
(entraxe, alésage, filetage, vis) et montes avant / arrière marquées « OEM ». Couple absent de la source.
Non repris : Ghost II (largeur et déport de jante absents de la source) ; modèles antérieurs à 2003 (absents de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/rolls-royce/"
P = "Rolls-Royce"
F120 = Fixation(5, "120", "72.6", "M14 x 1,25", "VIS", None)
F112 = Fixation(5, "112", "66.6", "M14 x 1,25", "VIS", None)

JANTES = [
    G(P, "Phantom", "Phantom VII", Fixation(5, "120", "72.6", "M14 x 1,5", "VIS", None), source=K + "phantom/3976/2002-2016/8011",
      tailles=[
          T("8Jx21 ET30", "255/50 ZR21 106W", jante_ar="9.5Jx21 ET30", pneu_ar="285/45 ZR21 109W"),
      ]),
    G(P, "Phantom", "Phantom VIII", F112, source=K + "phantom/3976/2017-now/8012", tailles=[
        T("8.5Jx21 ET35", "255/50 ZR21 109Y", jante_ar="9.5Jx21 ET35", pneu_ar="285/45 ZR21 113Y"),
        T("8.5Jx22 ET35", "255/45 ZR22 107Y", jante_ar="9.5Jx22 ET35", pneu_ar="285/40 ZR22 110Y"),
    ]),
    G(P, "Ghost", "Ghost I", F120, source=K + "ghost/3975/2009-2014/8008",
      remarques="Page du restylage 2014 (rr04-2014-2020/8009) non consultée. 19 pouces : seule la monte avant est indiquée.",
      tailles=[
          T("8.5Jx19 ET25", "255/50 ZR19 103Y"),
          T("8.5Jx20 ET25", "255/45 ZR20 105Y", jante_ar="9.5Jx20 ET33", pneu_ar="285/40 ZR20 104Y"),
      ]),
    G(P, "Wraith", "Wraith", F120, source=K + "wraith/3979/2013-now/8015", remarques="Seule la monte avant est indiquée.", tailles=[
        T("8.5Jx19 ET25", "255/50 ZR19 103Y"),
    ]),
    G(P, "Dawn", "Dawn", F120, source=K + "dawn/3978/2015-2022/8014", tailles=[
        T("8.5Jx20 ET25", "255/45 ZR20 101Y", jante_ar="9.5Jx20 ET33", pneu_ar="285/40 ZR20 104Y"),
    ]),
    G(P, "Cullinan", "Cullinan", F112, source=K + "cullinan/3974/rr31-2018-now/8007", tailles=[
        T("8Jx21 ET35", "255/50 ZR21 109Y", jante_ar="9.5Jx21 ET35", pneu_ar="285/45 ZR21 113Y", variantes=r"^6\.75"),
        T("8.5Jx22 ET35", "255/45 ZR22 107Y", jante_ar="9.5Jx22 ET35", pneu_ar="285/40 ZR22 110Y"),
    ]),
    G(P, "Spectre", "Spectre", F120, source=K + "spectre/3977/2023-now/8013",
      remarques="Fixation 5x120 / 72.6 mm telle qu'indiquée par la source : à vérifier. Montes 23 pouces sans jante indiquée.",
      tailles=[
          T("8.5Jx22 ET35", "255/45 ZR22 107Y", jante_ar="9.5Jx22 ET35", pneu_ar="285/40 ZR22 110Y"),
      ]),
]
