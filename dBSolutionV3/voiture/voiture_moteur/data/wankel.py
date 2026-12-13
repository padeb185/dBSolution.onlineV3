# -*- coding: utf-8 -*-
"""
Cotes de référence des moteurs rotatifs (Wankel) : l'alésage × course n'existe pas sur un moteur à piston rotatif.
Un Wankel se décrit par sa « trochoïde » :
  R = rayon générateur (centre du rotor → sommet / apex), en mm ;
  e = excentricité (axe de l'arbre excentrique → centre du rotor), en mm ;
  b = largeur du rotor / de la chambre (largeur du stator), en mm ;
  a = « équidistante » (écart entre la trochoïde théorique et la piste réelle), en mm — 0 si non publiée.

Volume d'une chambre (cylindrée unitaire, convention constructeur) :  Vh = 3·√3 · e · b · (R + a)
Cylindrée = Vh × nombre de rotors (une face de rotor par tour d'arbre excentrique).
  Mazda 13B : 3·√3 × 15 × 80 × 105 = 654,7 cm³ → 2 rotors = 1 309 cm³ (1 308 annoncés) (convention Mazda, a non comptée) ;
  NSU KKM 502 : 3·√3 × 14 × 67 × (100 + 2) = 497,1 cm³ (497,5 cm³ annoncés).

Aucune cote estimée : chaque entrée est sourcée ; une famille dont les cotes ne sont pas publiées n'est pas listée.
Le nombre de rotors est celui du moteur (une fiche moteur dont le nombre de cylindres est faux n'est pas corrigée ici :
c'est le nombre de rotors de la donnée de référence qui sert au contrôle de cylindrée).
"""
import math
import re
from decimal import Decimal

# (motoriste en minuscules, motif du code moteur) -> (R, e, b, a, rotors, famille, source)
_MAZDA_B = "Mazda Gihō n°40 (2023), tableau « B Dimension » e = 15, R = 105, b = 80 ; motor-fan.jp (10A/12A/13B/20B : e 15, R 105)"
REFERENCES = [
    # --- Mazda, trochoïde « B » : R 105, e 15 ; la largeur b fait la cylindrée (10A 60, 12A 70, 13B/20B/26B 80 mm)
    ("mazda", r"^R-10A-", (105, 15, 60, 0, 2), "Mazda 10A (2 × 491 cm³)",
     "Wikipedia « Mazda Wankel engine » : R 105, e 15, profondeur 60 mm ; motor-fan.jp (10A : 491 cm³ par chambre)"),
    ("mazda", r"^R-12A-", (105, 15, 70, 0, 2), "Mazda 12A (2 × 573 cm³)",
     "Wikipedia « Mazda Wankel engine » : 12A = 10A élargi de 10 mm à 70 mm ; motor-fan.jp (573 cm³ par chambre)"),
    ("mazda", r"^(R-13B-|R-RENESIS-|RX8-1\.3-ROTARY$|MZ-R13B-)", (105, 15, 80, 0, 2), "Mazda 13B / Renesis (2 × 654 cm³)",
     _MAZDA_B + " ; 13B-MSP (Renesis) : 654 cm³ × 2"),
    ("mazda", r"^COSMO-2\.0-ROTARY$", (105, 15, 80, 0, 3), "Mazda 20B (3 × 654 cm³, Eunos Cosmo)",
     "motor-fan.jp (20B : 654 cm³ par chambre, e 15, R 105) ; Haltech (20B 3 rotors, 1 962 cm³)"),
    ("mazda", r"^MZ-R26B-", (105, 15, 80, 0, 4), "Mazda 26B (4 × 654 cm³, 787B)",
     "Haltech (26B 4 rotors, 2 616 cm³) ; trochoïde 13B (Wikipedia « Mazda Wankel engine »)"),
    # --- Mazda, trochoïde « C » : 8C (MX-30 e-Skyactiv R-EV)
    ("mazda", r"^R-8C-", (120, 17.5, 76, 0, 1), "Mazda 8C (1 × 830 cm³)",
     "Mazda Gihō n°40 (2023), tableau « C Dimension » e = 17,5, R = 120, b = 76 ; 830 cm³ × 1"),
    # --- NSU
    ("nsu", r"^KKM502-", (100, 14, 67, 2, 1), "NSU KKM 502 (Wankel Spider, 497,5 cm³)",
     "de.wikipedia / austria-forum « Wankelmotor » : KKM 502 R = 100, e = 14, b = 67, équidistante a = 2"),
    # KKM 612 (Ro 80) : deux chambres de 497,5 cm³ (Auto Bild) ; trochoïde du KKM 502 — à confirmer
    ("nsu", r"^KKM612-", (100, 14, 67, 2, 2), "NSU KKM 612 (Ro 80, 2 × 497,5 cm³)",
     "Auto Bild (Ro 80 : chambre de 497,5 cm³, 2 rotors) ; trochoïde reprise du KKM 502 — à confirmer"),
]
_REFS = [(m, re.compile(p, re.I), v, f, s) for m, p, v, f, s in REFERENCES]


def wankel_pour(motoriste, code):
    """(R, e, b, a, rotors, famille, source) d'un moteur rotatif connu, sinon None."""
    mot = (motoriste or "").strip().casefold()
    code = (code or "").strip().upper()
    for m, motif, v, famille, source in _REFS:
        if m == mot and motif.search(code):
            return tuple(v) + (famille, source)
    return None


def volume_chambre_cm3(rayon, excentricite, largeur, equidistante=0):
    """Vh = 3·√3 · e · b · (R + a) / 1000, en cm³."""
    if not (rayon and excentricite and largeur):
        return None
    return 3 * math.sqrt(3) * float(excentricite) * float(largeur) * (float(rayon) + float(equidistante or 0)) / 1000


def cylindree_wankel_cm3(rayon, excentricite, largeur, rotors, equidistante=0):
    v = volume_chambre_cm3(rayon, excentricite, largeur, equidistante)
    return None if v is None or not rotors else v * int(rotors)


def dec(v):
    return None if v is None else Decimal(str(v)).quantize(Decimal("0.01"))
