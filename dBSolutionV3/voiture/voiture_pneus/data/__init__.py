"""Référentiels pneus : un fichier par origine (michelin.py, pirelli.py, europeens.py, us.py, autres.py)
complétés par les relevés par dimension (releves.py) et les tailles des relevés de prix (prix.py) ;
les pneus Michelin et Pirelli homologués Porsche (porsche_michelin.py, porsche_pirelli.py), Ferrari (ferrari.py) et groupe Volkswagen – Audi, VW, SEAT, Cupra, Skoda (vag.py), Lamborghini et Bentley (lamborghini_bentley.py), listes officielles MINI (mini.py) et BMW (bmw.py), monte d'origine sourcée Abarth, Peugeot, Renault, Mercedes, Cupra, BYD, Toyota, Chrysler, Cadillac, Ford, Chevrolet, Dodge, GMC, Honda, Aston Martin, Hyundai, Mazda, Polestar, Lucid, Rivian et Alfa Romeo (dodge.py, gmc.py, honda.py, aston_martin.py, marques_diverses.py, abarth.py, peugeot.py, renault.py, mercedes.py, cupra.py, byd.py, toyota.py, chrysler.py, cadillac.py, ford.py, chevrolet.py), pneus des véhicules anciens (ancetres.py : Pirelli Collezione, Michelin Classic, montes d'époque), applications par véhicule du sélecteur Michelin Classic (michelin_classic.py, fichier généré), liste officielle Tesla (tesla.py) passent en premier (modèles indiqués), précédés des pneus ZR « (Y) » > 300 km/h (zr.py). Les doublons entre sources sont fusionnés."""


def tous_les_pneus():
    from .autres import pneus_autres
    from .europeens import pneus_europeens
    from .ferrari import pneus_ferrari
    from .lamborghini_bentley import pneus_lamborghini_bentley
    from .michelin import pneus_michelin
    from .pirelli import pneus_pirelli
    from .porsche_michelin import pneus_porsche
    from .porsche_pirelli import pneus_porsche_pirelli
    from .porsche_autres import pneus_porsche_autres
    from .prix import pneus_prix
    from .releves import pneus_releves
    from .us import pneus_us
    from .vag import pneus_vag
    from .mini import pneus_mini
    from .bmw import pneus_bmw
    from .abarth import pneus_abarth
    from .peugeot import pneus_peugeot
    from .renault import pneus_renault
    from .mercedes import pneus_mercedes
    from .cupra import pneus_cupra
    from .byd import pneus_byd
    from .tesla import pneus_tesla
    from .toyota import pneus_toyota
    from .chrysler import pneus_chrysler
    from .cadillac import pneus_cadillac
    from .ford import pneus_ford
    from .chevrolet import pneus_chevrolet
    from .ancetres import pneus_ancetres
    from .michelin_classic import pneus_michelin_classic
    from .dodge import pneus_dodge
    from .gmc import pneus_gmc
    from .honda import pneus_honda
    from .aston_martin import pneus_aston_martin
    from .marques_diverses import pneus_marques_diverses
    from .marques_a import pneus_marques_a
    from .marques_b import pneus_marques_b
    from .marques_d import pneus_marques_d
    from .marques_i import pneus_marques_i
    from .marques_m import pneus_marques_m
    from .marques_n import pneus_marques_n
    from .marques_p import pneus_marques_p
    from .marques_t import pneus_marques_t
    from .marques_complements import pneus_marques_complements
    from .kumho_oe import pneus_kumho_oe
    from .zr import pneus_zr
    from .allopneus_2 import pneus_allopneus_2
    from .allopneus_3 import pneus_allopneus_3
    from .allopneus_4 import pneus_allopneus_4
    from .allopneus_5 import pneus_allopneus_5
    from .allopneus_6 import pneus_allopneus_6
    from .allopneus_7 import pneus_allopneus_7
    from .allopneus_8 import pneus_allopneus_8
    from .allopneus_9 import pneus_allopneus_9
    from .allopneus_10 import pneus_allopneus_10
    from .allopneus_11 import pneus_allopneus_11
    from .allopneus_12 import pneus_allopneus_12
    from .allopneus_13 import pneus_allopneus_13
    from .allopneus_14 import pneus_allopneus_14
    from .allopneus_15 import pneus_allopneus_15
    from .michelin_dimensions import pneus_michelin_dimensions
    from .dimensions_variantes import pneus_dimensions_variantes
    from .semi_slicks import pneus_semi_slicks
    from .semi_slicks_2 import pneus_semi_slicks_2
    from .semi_slicks_3 import pneus_semi_slicks_3
    from .semi_slicks_4 import pneus_semi_slicks_4
    from .semi_slicks_5 import pneus_semi_slicks_5
    from .semi_slicks_6 import pneus_semi_slicks_6
    from .semi_slicks_7 import pneus_semi_slicks_7
    from .pluie import pneus_pluie
    from .slicks import pneus_slicks
    zr = pneus_zr()
    # une taille documentée « (Y) » (> 300 km/h) fait passer les « Y » identiques des autres sources en « ZR Y »
    cles_zr = {(d["manufacturier"], d["nom_type"].casefold(), d["pneus_largeur"], d["pneus_hauteur"], d["pneus_jante"],
                d["indice_charge"]) for d in zr}
    vus, res = {}, []
    for d in (zr + pneus_porsche() + pneus_porsche_pirelli() + pneus_porsche_autres() + pneus_ferrari() + pneus_lamborghini_bentley() + pneus_vag() + pneus_mini() + pneus_bmw() + pneus_abarth() + pneus_peugeot() + pneus_renault() + pneus_mercedes() + pneus_cupra() + pneus_byd() + pneus_tesla() + pneus_toyota() + pneus_chrysler() + pneus_cadillac() + pneus_ford() + pneus_chevrolet() + pneus_ancetres() + pneus_michelin_classic() + pneus_dodge() + pneus_gmc() + pneus_honda() + pneus_aston_martin() + pneus_marques_diverses() + pneus_marques_a() + pneus_marques_b() + pneus_marques_d() + pneus_marques_i() + pneus_marques_m() + pneus_marques_n() + pneus_marques_p() + pneus_marques_t() + pneus_marques_complements() + pneus_kumho_oe() + pneus_allopneus_2() + pneus_allopneus_3() + pneus_allopneus_4() + pneus_allopneus_5() + pneus_allopneus_6() + pneus_allopneus_7() + pneus_allopneus_8() + pneus_allopneus_9() + pneus_allopneus_10() + pneus_allopneus_11() + pneus_allopneus_12() + pneus_allopneus_13() + pneus_allopneus_14() + pneus_allopneus_15() + pneus_semi_slicks() + pneus_semi_slicks_2() + pneus_semi_slicks_3() + pneus_semi_slicks_4() + pneus_semi_slicks_5() + pneus_semi_slicks_6() + pneus_semi_slicks_7() + pneus_pluie() + pneus_slicks() + pneus_michelin() + pneus_michelin_dimensions() + pneus_dimensions_variantes() + pneus_pirelli() + pneus_europeens() + pneus_us() + pneus_autres()
              + pneus_releves() + pneus_prix()):
        if d["indice_vitesse"] == "Y" and (d["manufacturier"], d["nom_type"].casefold(), d["pneus_largeur"],
                                           d["pneus_hauteur"], d["pneus_jante"], d["indice_charge"]) in cles_zr:
            d = {**d, "indice_vitesse": "ZR Y"}
        cle = (d["manufacturier"], d["nom_type"].casefold(), d["pneus_largeur"], d["pneus_hauteur"],
               d["pneus_jante"], d["indice_charge"], d["indice_vitesse"], d["numero_oem"])
        if cle not in vus:
            vus[cle] = d
            res.append(d)
        elif d.get("vehicules"):
            # même pneu cité par plusieurs sources (ex. une liste de monte d'origine d'une autre marque) :
            # on garde la première fiche et on y ajoute les véhicules de la suivante
            garde = vus[cle]
            deja = [v for v in (garde.get("vehicules") or "").split(" ; ") if v]
            nouveaux = [v for v in d["vehicules"].split(" ; ") if v and v not in deja]
            if nouveaux:
                i = res.index(garde)
                garde = res[i] = vus[cle] = {**garde, "vehicules": " ; ".join(deja + nouveaux)}
    return _meme_dimension(res)


# Rang des indices de vitesse (du plus lent au plus rapide) pour comparer deux pneus de même dimension
_RANG_VITESSE = {v: i for i, v in enumerate(
    ["L", "M", "N", "P", "Q", "R", "S", "T", "U", "H", "V", "ZR", "W", "ZR W", "Y", "ZR Y"])}
_TYPES_ROUTE = {"ete", "hiver", "4saisons", "4_saisons", "toutes_saisons"}
LIMITE_VEHICULES_DIMENSION = 30


def _charge(indice):
    import re
    m = re.match(r"\s*(\d+)", str(indice or ""))
    return int(m.group(1)) if m else None


def _de_route(d):
    nom = d["nom_type"].casefold()
    return ("racing" not in nom and "slick" not in nom
            and str(d.get("type_pneus", "")).casefold() not in ("slick", "semi_slick", "pluie"))


def _cle_dimension(d):
    """Dimension comparable : un radial métrique sans série (165 R 15) vaut la série 80 (165/80 R 15)."""
    diagonal = "DIAGONAL" in (d.get("marquages") or "")
    hauteur = d["pneus_hauteur"]
    if not hauteur and not diagonal and d["pneus_largeur"].isdigit() and int(d["pneus_largeur"]) >= 100:
        hauteur = "80"
    return d["pneus_largeur"], hauteur, d["pneus_jante"], diagonal


def _convient(cible, source):
    """La cible peut remplacer la source : indices de charge et de vitesse au moins égaux (quand ils sont connus)."""
    cc, cs = _charge(cible["indice_charge"]), _charge(source["indice_charge"])
    if cc is not None and cs is not None and cc < cs:
        return False
    vc, vs = _RANG_VITESSE.get(cible["indice_vitesse"]), _RANG_VITESSE.get(source["indice_vitesse"])
    return not (vc is not None and vs is not None and vc < vs)


def _meme_dimension(pneus):
    """
    Un véhicule cité pour un pneu doit pouvoir monter le même pneu chez un autre manufacturier (ou dans une autre
    gamme) : chaque pneu reçoit dans « vehicules_dimension » les véhicules des AUTRES pneus de même dimension
    (largeur, hauteur, jante), de même construction (diagonal / radial) et d'indices au moins égaux.
    « vehicules » (monte citée par la source) n'est pas modifié. Pneus de course et slicks exclus des deux côtés.
    """
    groupes = {}
    for d in pneus:
        if d.get("vehicules") and _de_route(d):
            cle = _cle_dimension(d)
            groupes.setdefault(cle, []).append(d)
    res = []
    for d in pneus:
        cle = _cle_dimension(d)
        sources = groupes.get(cle)
        if not sources or not _de_route(d):
            res.append(d)
            continue
        propres = {v for v in (d.get("vehicules") or "").split(" ; ") if v}
        autres = []
        for s in sources:
            if s is d or (s["manufacturier"], s["nom_type"].casefold()) == (d["manufacturier"], d["nom_type"].casefold()):
                continue
            if not _convient(d, s):
                continue
            for v in s["vehicules"].split(" ; "):
                if v and v not in propres and v not in autres:
                    autres.append(v)
        if autres:
            reste = len(autres) - LIMITE_VEHICULES_DIMENSION
            texte = " ; ".join(autres[:LIMITE_VEHICULES_DIMENSION]) + (f" ; … (+{reste})" if reste > 0 else "")
            d = {**d, "vehicules_dimension": texte}
        res.append(d)
    return res
