"""
Compléments « jante arrière » des montes décalées.

Sur koleso.ee / wheel-size, la mention « OEM » est souvent portée par la seule ligne avant ; la ligne arrière de même
diamètre, listée pour la même version, n'est pas marquée. Ces montes avaient été saisies comme non décalées.
Chaque ligne ci-dessous complète une monte (repérée par sa jante avant) avec la jante et le pneu arrière que la même
page source donne pour les mêmes versions. Si une monte décalée identique existe déjà, les puissances sont fusionnées.

Format : (marque, modèle, génération, libellé, jante avant, jante arrière, pneu arrière)
"""

COMPLEMENTS = [
    # Porsche 928 S (4.7) : arrière 8Jx16 ET52.3 245/45 VR16 (page 928 1977-1995)
    ("Porsche", "928", "928", "", "7Jx16 ET65", "8Jx16 ET52.3", "245/45 VR16"),
    # BMW Série 2 F22 220i : arrière 18" 8Jx18 ET52 245/35 ZR18 92Y
    ("BMW", "Série 2", "F22", "", "7.5Jx18 ET45", "8Jx18 ET52", "245/35 ZR18 92Y"),
    # BMW Série 4 G22 M440i Gran Coupé : arrière 9Jx18 ET42 255/45 ZR18 103Y
    ("BMW", "Série 4", "G22", "", "8.5Jx18 ET36", "9Jx18 ET42", "255/45 ZR18 103Y"),
    # BMW Série 5 G30 LCI 530i / 530e / 540i / 540d : arrière 9Jx18 ET44 275/40 ZR18 103Y
    ("BMW", "Série 5", "G30", "LCI", "8Jx18 ET30", "9Jx18 ET44", "275/40 ZR18 103Y"),
    # BMW X5 F15 xDrive50i : arrière 10Jx19 ET53 285/45 ZR19 111W
    ("BMW", "X5", "F15", "", "9Jx19 ET48", "10Jx19 ET53", "285/45 ZR19 111W"),
    # BMW Z4 E89 (et LCI) : arrière 8.5Jx17 ET40 255/40 ZR17 94W
    ("BMW", "Z4", "E89", "", "8Jx17 ET29", "8.5Jx17 ET40", "255/40 ZR17 94W"),
    ("BMW", "Z4", "E89", "LCI", "8Jx17 ET29", "8.5Jx17 ET40", "255/40 ZR17 94W"),
    # BMW i3 (et LCI) : arrière 5.5Jx19 ET53 175/60 R19 86Q
    ("BMW", "i3", "I01", "", "5Jx19 ET43", "5.5Jx19 ET53", "175/60 R19 86Q"),
    ("BMW", "i3", "I01", "LCI", "5Jx19 ET43", "5.5Jx19 ET53", "175/60 R19 86Q"),
]


def _fusionner(cible, t):
    cible.kw = tuple(sorted(set(cible.kw) | set(t.kw)))
    cible.hp = tuple(sorted(set(cible.hp) | set(t.hp)))
    cible.ch = tuple(sorted(set(cible.ch) | set(t.ch)))
    if t.variantes and t.variantes != cible.variantes:
        cible.variantes = f"{cible.variantes}|{t.variantes}" if cible.variantes else t.variantes
    for attr in ("pneu", "pneu_ar"):
        deja = [p.strip() for p in getattr(cible, attr).split(";") if p.strip()]
        for p in getattr(t, attr).split(";"):
            if p.strip() and p.strip() not in deja:
                deja.append(p.strip())
        setattr(cible, attr, " ; ".join(deja))


def completer_arrieres(jantes):
    """Applique COMPLEMENTS sur la liste des générations (modifiée sur place). Renvoie les compléments inutilisés."""
    inutilises = []
    for marque, modele, generation, libelle, av, ar, pneu_ar in COMPLEMENTS:
        trouve = False
        for g in jantes:
            if (g.marque, g.modele, g.generation, g.libelle) != (marque, modele, generation, libelle):
                continue
            for t in [t for t in g.tailles if t.jante == av and not t.jante_ar]:
                trouve = True
                t.jante_ar, t.pneu_ar = ar, pneu_ar
                existante = next((x for x in g.tailles if x is not t and x.jante == av and x.jante_ar == ar), None)
                if existante:
                    _fusionner(existante, t)
                    g.tailles.remove(t)
        if not trouve:
            inutilises.append((marque, modele, generation, libelle, av))
    return inutilises
