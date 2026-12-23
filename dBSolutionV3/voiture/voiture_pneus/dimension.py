# -*- coding: utf-8 -*-
"""
Écriture d'une dimension de pneu, y compris les tailles anciennes (véhicules ancêtres) :

    225/45 R17       moderne (largeur / série R jante en pouces) ; « ZR17 » si demandé (indice ZR)
    125 R 15         radial sans série (hauteur vide), jante en pouces
    125 R 400        radial sans série sur jante métrique (jante en mm : 2CV, DS, Traction…)
    190/65 R390      TRX (série et jante en mm)
    300/680 R18      motorsport (pneus pluie de course) : largeur / diamètre extérieur en mm, jante en pouces
    5.60-15          diagonal : hauteur vide et aucun indice (tables de charge), ou marquage « DIAGONAL »
    895 x 135        à talons (beaded edge / clincher, avant 1925) : diamètre extérieur x section, en mm ;
    30 x 3 1/2       à talons en pouces. Stockage : largeur = section (« 135 », « 3 1/2 »), jante = diamètre
                     extérieur (« 895 », « 30 »), hauteur et indices vides.
"""
import re

_RE_SECTION_POUCES = re.compile(r"^\d(?: \d/\d)?$")      # « 3 », « 3 1/2 », « 4 »


def est_a_talons(largeur="", hauteur="", jante=""):
    """Pneu à talons : pas de série, diamètre extérieur en mm (≥ 600) ou section en pouces entiers / fraction."""
    l, h, j = (str(x or "").strip() for x in (largeur, hauteur, jante))
    if h or not l or not j.isdigit():
        return False
    return (l.isdigit() and int(j) >= 600) or bool(_RE_SECTION_POUCES.match(l) and 20 <= int(j) <= 40)


def est_diagonal(hauteur="", charge=None, vitesse=None, marquages=""):
    if "DIAGONAL" in str(marquages or "").upper().replace(",", " ").split():
        return True
    # pneu ancien sans série et sans aucun indice : diagonal
    return (not str(hauteur or "").strip() and charge is not None and vitesse is not None
            and not str(charge).strip() and not str(vitesse).strip())


def dimension(largeur, hauteur, jante, vitesse=None, charge=None, marquages="", zr=None):
    l, h, j = (str(x or "").strip() for x in (largeur, hauteur, jante))
    if zr is None:
        zr = str(vitesse or "").strip().startswith("ZR")
    if est_diagonal(h, charge, vitesse, marquages) and est_a_talons(l, h, j):
        return f"{j} x {l}"
    if est_diagonal(h, charge, vitesse, marquages):
        return f"{l}-{j}" if not h else f"{l}/{h}-{j}"
    if not h:
        return f"{l} R {j}"
    return f"{l}/{h} {'ZR' if zr else 'R'}{j}"
