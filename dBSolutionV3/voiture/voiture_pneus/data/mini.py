# -*- coding: utf-8 -*-
"""
Pneus de la liste officielle MINI (monte d'origine) : dimension, indices, Standard / Runflat (RSC), manufacturier
et modèles MINI actuels.

Source (consultée en décembre 2026) : pages « Étiquette de pneus MINI » de mini.be
(www.mini.be/fr_BE/home/footer/tyrelabel/<modèle>.html), une par modèle : Cooper (F66), Cooper 5 portes (F65),
Cooper Cabrio (F67), Countryman (U25), versions John Cooper Works, Cooper / Aceman / Countryman 100 % électriques
(J01, J05, U25). La liste MINI donne la dimension, les indices, Standard ou RSC et le manufacturier, mais pas le nom
de la gamme ni le marquage du flanc : la gamme est donc enregistrée comme « Monte d'origine MINI ».
Les pneus d'origine MINI portent normalement l'étoile BMW (*) ; la liste MINI ne l'affiche pas, elle n'est donc pas
reprise comme marquage.
M+S : pneu toutes saisons ou hiver (la liste MINI ne précise pas) → enregistré en 4 saisons, gamme
« Monte d'origine MINI M+S » (distincte de la version été de même dimension et mêmes indices).
HL : High Load (charge renforcée) ; P / HP : variantes du manufacturier, reprises telles qu'affichées.
Générations précédentes (F54 Clubman, F55 5 portes, F56 3 portes, F57 Cabrio, F60 Countryman) : listes officielles
MINI « TYRE INFORMATION » au format PDF (mini.it / mini.co.uk, Footer/tyrelabel/F5x_Tyrelist.pdf ; F60 : mini.com.gr),
même présentation (jante, dimension, STD / RSC, manufacturier). Non trouvées : MINI Electric (F56 BEV) et Countryman
Plug-in Hybrid (F60 PHEV), ni les générations R50 à R61.
Format d'une ligne : "<jante> | <dimension et indices tels qu'affichés> | <STD / RSC> | <manufacturier>"
"""
import re

GAMME = "Monte d'origine MINI"

# Listes identiques sur mini.be pour Cooper 3 portes, 5 portes et Cabrio (et en partie JCW)
_COOPER_17_18 = """
17" | 195/50 R 17 89 H XL M+S | STD | Apollo Vredestein
17" | 195/50 R 17 89 H XL M+S | STD | Hankook
17" | 205/45 R 17 88 W XL RSC | RSC | Hankook
17" | 215/45 R 17 91 Y XL | STD | Hankook
17" | 215/45 R 17 91 Y XL | STD | MAXXIS
17" | 215/45 R 17 91 Y XL | STD | Nexen
17" | 215/45 R 17 91 H XL M+S | STD | Continental
18" | 215/40 R 18 89 Y XL | STD | Apollo Vredestein
18" | 215/40 R 18 89 Y XL | STD | Hankook
18" | 215/40 R 18 89 Y XL | STD | Pirelli
18" | 215/40 R 18 89 Y XL P | STD | Continental
"""
_COOPER_16 = """
16" | 185/60 R 16 90 H XL M+S | STD | Bridgestone
16" | 185/60 R 16 90 H XL M+S | STD | Goodyear
16" | 195/55 R 16 91 W XL | STD | Giti
16" | 195/55 R 16 91 W XL | STD | Hankook
16" | 195/55 R 16 91 H XL M+S | STD | Bridgestone
16" | 195/55 R 16 91 H XL M+S | STD | Continental
"""
_COOPER_E_17_18 = """
17" | 195/55 R 17 92 H XL M+S | STD | MAXXIS
17" | 195/55 R 17 92 H XL M+S | STD | Pirelli
17" | 205/50 R 17 93 H XL | STD | Giti
17" | 205/50 R 17 93 H XL | STD | Goodyear
17" | 205/50 R 17 93 H XL | STD | Hankook
17" | 205/50 R 17 93 H XL M+S | STD | Hankook
18" | 225/40 R 18 92 V XL | STD | Goodyear
18" | 225/40 R 18 92 V XL | STD | MAXXIS
18" | 225/40 R 18 92 V XL | STD | Michelin
18" | 225/40 R 18 92 Y XL P | STD | Hankook
"""
_ACEMAN_19 = """
19" | 225/40 R 19 93 V XL | STD | Goodyear
19" | 225/40 R 19 93 V XL | STD | Michelin
19" | 225/40 R 19 93 Y XL P | STD | Hankook
"""
_COUNTRYMAN_17_18 = """
17" | 205/65 R 17 100 Y XL | STD | Apollo Vredestein
17" | 205/65 R 17 100 Y XL | STD | Hankook
17" | 205/65 R 17 100 Y XL | STD | Nexen
17" | 205/65 R 17 100 H XL M+S | STD | Apollo Vredestein
17" | 205/65 R 17 100 H XL M+S | STD | Continental
17" | 205/65 R 17 100 H XL M+S | STD | Pirelli
18" | 205/60 R 18 99 H XL M+S | STD | Apollo Vredestein
18" | 205/60 R 18 99 H XL M+S | STD | Bridgestone
18" | 205/60 R 18 99 H XL M+S | STD | Continental
18" | 225/55 R 18 102 Y XL | STD | Apollo Vredestein
18" | 225/55 R 18 102 Y XL | STD | Bridgestone
18" | 225/55 R 18 102 Y XL | STD | Hankook
18" | 225/55 R 18 102 Y XL | STD | Nexen
18" | 225/55 R 18 102 H XL M+S | STD | Bridgestone
18" | 225/55 R 18 102 H XL M+S | STD | Continental
18" | 225/55 R 18 102 H XL M+S | STD | Goodyear
18" | 225/55 R 18 102 H XL M+S | STD | Pirelli
"""
_COUNTRYMAN_19_21 = """
19" | HL 195/55 R 19 97 H XL M+S | STD | Hankook
19" | 245/45 R 19 102 Y XL | STD | Continental
19" | 245/45 R 19 102 Y XL | STD | Hankook
19" | 245/45 R 19 102 Y XL | STD | Michelin
19" | 245/45 R 19 102 Y XL | STD | Nexen
19" | 245/45 R 19 102 Y XL | STD | Pirelli
19" | 245/45 R 19 102 Y XL HP | STD | Michelin
19" | 245/45 R 19 102 H XL M+S | STD | Continental
19" | 245/45 R 19 102 H XL M+S | STD | Hankook
19" | 245/45 R 19 102 H XL M+S | STD | Pirelli
19" | 245/45 R 19 98 Y RSC | RSC | Hankook
19" | 245/45 R 19 98 Y RSC | RSC | Pirelli
20" | 245/40 R 20 99 Y XL | STD | Bridgestone
20" | 245/40 R 20 99 Y XL | STD | Continental
20" | 245/40 R 20 99 Y XL | STD | Giti
20" | 245/40 R 20 99 Y XL | STD | Michelin
20" | 245/40 R 20 99 Y XL | STD | Nexen
20" | 245/40 R 20 99 Y XL | STD | Pirelli
20" | 245/40 R 20 99 Y XL HP | STD | Pirelli
20" | 245/40 R 20 99 V XL M+S | STD | Pirelli
21" | 245/35 R 21 96 Y XL | STD | Bridgestone
21" | 245/35 R 21 96 Y XL | STD | Continental
21" | 245/35 R 21 96 Y XL | STD | Pirelli
"""

# Modèle MINI → pneus de sa page mini.be
# --- Générations précédentes (listes officielles MINI au format PDF « TYRE INFORMATION », consultées en décembre 2026)
# MINI 3 portes (F56) et Cabrio (F57) : listes identiques, sauf le 205/45 R 17 88 Y XL Pirelli (absent de la F55)
_F55_F56_F57 = """
15" | 175/65 R 15 88 H XL | STD | Hankook
15" | 175/65 R 15 88 H XL | STD | Michelin
16" | 195/55 R 16 87 W | STD | Hankook
16" | 195/55 R 16 87 W | STD | Michelin
16" | 195/55 R 16 87 W RSC | RSC | Hankook
16" | 195/55 R 16 87 W RSC | RSC | Pirelli
16" | 195/55 R 16 87 H M+S RSC | RSC | Pirelli
17" | 205/45 R 17 88 W XL | STD | Goodyear
17" | 205/45 R 17 88 W XL | STD | Hankook
17" | 205/45 R 17 88 W XL | STD | Pirelli
17" | 205/45 R 17 88 W XL RSC | RSC | Goodyear
17" | 205/45 R 17 88 W XL RSC | RSC | Hankook
17" | 205/45 R 17 88 W XL RSC | RSC | Pirelli
18" | 205/40 R 18 86 W XL RSC | RSC | Goodyear
18" | 205/40 R 18 86 W XL RSC | RSC | Pirelli
"""
_F56_F57_Y = """
17" | 205/45 R 17 88 Y XL | STD | Pirelli
"""
# MINI Clubman (F54)
_F54 = """
16" | 195/60 R 16 89 H M+S | STD | Nokian
16" | 195/60 R 16 89 H M+S | STD | Pirelli
16" | 205/55 R 16 91 W | STD | Bridgestone
16" | 205/55 R 16 91 W | STD | Continental
16" | 205/55 R 16 91 W | STD | Michelin
16" | 205/55 R 16 91 W | RSC | Bridgestone
16" | 205/55 R 16 91 W | RSC | Continental
16" | 205/55 R 16 91 W | RSC | Hankook
17" | 195/55 R 17 92 H XL M+S | STD | Pirelli
17" | 225/45 R 17 94 Y XL | STD | Bridgestone
17" | 225/45 R 17 94 Y XL | STD | Goodyear
17" | 225/45 R 17 94 Y XL | STD | Michelin
17" | 225/45 R 17 94 Y XL | STD | Pirelli
17" | 225/45 R 17 94 Y XL | RSC | Bridgestone
17" | 225/45 R 17 94 Y XL | RSC | Hankook
18" | 225/40 R 18 92 Y XL | STD | Bridgestone
18" | 225/40 R 18 92 Y XL | STD | Continental
18" | 225/40 R 18 92 Y XL | STD | Goodyear
18" | 225/40 R 18 92 Y XL HP | STD | Michelin
18" | 225/40 R 18 92 Y XL HP | STD | Pirelli
18" | 225/40 R 18 92 Y XL | RSC | Bridgestone
18" | 225/40 R 18 92 Y XL | RSC | Continental
19" | 235/35 R 19 91 Y XL | STD | Bridgestone
19" | 235/35 R 19 91 Y XL | STD | Continental
19" | 235/35 R 19 91 Y XL | STD | Pirelli
"""
# MINI Countryman (F60)
_F60 = """
16" | 205/65 R 16 95 W | STD | Bridgestone
17" | 205/60 R 17 93 H M+S | STD | Bridgestone
17" | 205/60 R 17 93 H M+S | STD | Pirelli
17" | 225/55 R 17 97 W | STD | Bridgestone
17" | 225/55 R 17 97 W | STD | Continental
17" | 225/55 R 17 97 W | STD | Goodyear
17" | 225/55 R 17 97 W | STD | Pirelli
17" | 225/55 R 17 97 W RSC | RSC | Bridgestone
17" | 225/55 R 17 97 W RSC | RSC | Continental
17" | 225/55 R 17 97 W RSC | RSC | Michelin
17" | 225/55 R 17 97 W RSC | RSC | Pirelli
18" | 225/50 R 18 99 W XL | STD | Bridgestone
18" | 225/50 R 18 99 W XL | STD | Continental
18" | 225/50 R 18 99 W XL | STD | Michelin
18" | 225/50 R 18 99 W XL | STD | Pirelli
18" | 225/50 R 18 95 W RSC | RSC | Bridgestone
18" | 225/50 R 18 95 W RSC | RSC | Continental
18" | 225/50 R 18 95 W RSC | RSC | Hankook
18" | 225/50 R 18 95 W RSC | RSC | Pirelli
18" | 225/50 R 18 99 W XL RSC | RSC | Bridgestone
19" | 225/45 R 19 96 W XL | STD | Goodyear
19" | 225/45 R 19 96 W XL | STD | Michelin
19" | 225/45 R 19 96 Y XL | STD | Pirelli
19" | 225/45 R 19 96 W XL RSC | RSC | Continental
19" | 225/45 R 19 96 W XL RSC | RSC | Goodyear
19" | 225/45 R 19 96 W XL RSC | RSC | Pirelli
"""

MODELES = {
    "MINI Cooper (F66)": _COOPER_16 + _COOPER_17_18,
    "MINI Cooper 5 portes (F65)": _COOPER_16 + _COOPER_17_18,
    "MINI Cooper Cabrio (F67)": _COOPER_16 + _COOPER_17_18,
    "MINI John Cooper Works (F66)": _COOPER_17_18,
    "MINI John Cooper Works Cabrio (F67)": _COOPER_17_18,
    "MINI Countryman (U25)": _COUNTRYMAN_17_18 + _COUNTRYMAN_19_21,
    "MINI John Cooper Works Countryman (U25)": _COUNTRYMAN_19_21,
    "MINI Countryman 100 % électrique (U25)": _COUNTRYMAN_17_18 + _COUNTRYMAN_19_21,
    "MINI Cooper 100 % électrique (J01)": """
16" | 195/60 R 16 93 H XL | STD | Continental
16" | 195/60 R 16 93 H XL | STD | Giti
16" | 195/60 R 16 93 H XL | STD | Goodyear
16" | 195/60 R 16 93 H XL M+S | STD | Continental
""" + _COOPER_E_17_18,
    "MINI John Cooper Works 100 % électrique (J01)": _COOPER_E_17_18,
    "MINI Aceman 100 % électrique (J05)": """
17" | 195/60 R 17 94 H XL M+S | STD | Hankook
17" | 205/55 R 17 95 H XL | STD | Continental
17" | 205/55 R 17 95 H XL | STD | Giti
17" | 205/55 R 17 95 H XL | STD | Goodyear
17" | 205/55 R 17 95 H XL M+S | STD | Bridgestone
17" | 205/55 R 17 95 H XL M+S | STD | Goodyear
18" | 225/45 R 18 95 H XL | STD | Hankook
18" | 225/45 R 18 95 H XL | STD | Pirelli
18" | 225/45 R 18 95 V XL M+S | STD | Bridgestone
18" | 225/45 R 18 95 V XL M+S | STD | Goodyear
""" + _ACEMAN_19,
    "MINI John Cooper Works Aceman 100 % électrique (J05)": _ACEMAN_19,
    # Générations précédentes
    "MINI 3 portes (F56, 2014-2024)": _F55_F56_F57 + _F56_F57_Y,
    "MINI 5 portes (F55, 2014-2024)": _F55_F56_F57,
    "MINI Cabrio (F57, 2016-2024)": _F55_F56_F57 + _F56_F57_Y,
    "MINI Clubman (F54, 2015-2024)": _F54,
    "MINI Countryman (F60, 2017-2024)": _F60,
}

RE_PNEU = re.compile(r"^(HL\s+)?(\d{3})/(\d{2})\s*R\s*(\d{2})\s+(\d{2,3})\s*([A-Z])\b\s*(.*)$")
MANUFACTURIERS = {"Apollo Vredestein": "VREDESTEIN", "MAXXIS": "MAXXIS"}


def analyser_mini(dimension):
    """'HL 195/55 R 19 97 H XL M+S' → champs du référentiel ; None si la dimension n'est pas reconnue."""
    m = RE_PNEU.match(dimension.strip())
    if not m:
        return None
    hl, largeur, serie, jante, charge, vitesse, reste = m.groups()
    marquages = [t for t in reste.split() if t != "RSC"]
    if hl:
        marquages.insert(0, "HL")
    return {
        "pneus_largeur": largeur, "pneus_hauteur": serie, "pneus_jante": jante,
        "indice_charge": charge, "indice_vitesse": vitesse,
        "numero_oem": "", "homologation": "Liste MINI (monte d'origine)",
        "marquages": " ".join(dict.fromkeys(marquages)),
        "_runflat": "RSC" in reste.split(),
    }


def pneus_mini():
    """Pneus de la liste MINI au format du référentiel (+ « vehicules » : modèles MINI)."""
    res = {}
    for modele, bloc in MODELES.items():
        for ligne in bloc.strip().splitlines():
            champs = [c.strip() for c in ligne.split("|")]
            if len(champs) != 4:
                continue
            _jante, dimension, std_rsc, fabricant = champs
            if std_rsc == "RSC" and "RSC" not in dimension.split():
                dimension += " RSC"   # listes PDF : runflat indiqué seulement dans la colonne STD/RSC
            d = analyser_mini(dimension)
            if not d:
                continue
            runflat = d.pop("_runflat")
            variante = [t for t in d["marquages"].split() if t in ("P", "HP")]
            m_s = "M+S" in d["marquages"].split()
            nom = (GAMME + (" M+S" if m_s else "") + (f" ({variante[0]})" if variante else "")
                   + (" Run Flat" if runflat else ""))
            manufacturier = MANUFACTURIERS.get(fabricant, fabricant.upper())
            cle = (manufacturier, nom, d["pneus_largeur"], d["pneus_hauteur"], d["pneus_jante"], d["indice_charge"],
                   d["indice_vitesse"], d["marquages"])
            if cle in res:
                if modele not in res[cle]["vehicules"].split(" ; "):
                    res[cle]["vehicules"] += f" ; {modele}"
                continue
            res[cle] = {"manufacturier": manufacturier, "nom_type": nom,
                        "type_pneus": "4saisons" if m_s else "ete",
                        **d, "vehicules": modele}
    return list(res.values())
