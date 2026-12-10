"""
Type d'embrayage d'un véhicule, déduit de son embrayage et de sa boîte du référentiel
(voiture_embrayage / voiture_boite) : décide des pièces proposées dans l'intervention « Embrayage ».

    MANUEL        disque, plateau, butée, fourchette, guide, volant, joints SPI, liquide (commande hydraulique)
    ROBOTISE      idem + actionneur d'embrayage et apprentissage (pas de commande au pied)
    DOUBLE_SEC    double embrayage K1/K2, butées et leviers K1/K2, actionneur / mécatronique, volant bi-masse,
                  joints SPI, apprentissage
    DOUBLE_HUILE  embrayages à bain d'huile, actionneur / mécatronique, huile et filtre de boîte, volant,
                  joints SPI, apprentissage
    SANS          convertisseur de couple, CVT, réducteur : pas d'embrayage (volant / tôle d'entraînement et
                  joints SPI seulement)
"""
from .models import TypeEmbrayageBoite as T

CLASSIQUES = ("disque_embrayage", "mecanisme_embrayage", "butee_embrayage", "fourchette_embrayage", "guide_butee")

# Préfixes de champs masqués selon le type
MASQUES = {
    T.MANUEL: ("double_embrayage", "butees_k1_k2", "actionneur_embrayage", "huile_boite_dct", "filtre_huile_dct",
               "apprentissage_embrayage"),
    T.ROBOTISE: ("double_embrayage", "butees_k1_k2", "huile_boite_dct", "filtre_huile_dct"),
    T.DOUBLE_SEC: CLASSIQUES + ("liquide_frein", "huile_boite_dct", "filtre_huile_dct"),
    T.DOUBLE_HUILE: CLASSIQUES + ("liquide_frein", "butees_k1_k2"),
    T.SANS: CLASSIQUES + ("liquide_frein", "double_embrayage", "butees_k1_k2", "actionneur_embrayage",
                          "huile_boite_dct", "filtre_huile_dct", "apprentissage_embrayage"),
}

# Boîtes à double embrayage à sec (le reste des doubles embrayages est à bain d'huile)
DCT_SEC = ("dq200", "edc", "powershift", "tct")


def champ_masque(nom, type_embrayage):
    """Vrai si le champ du formulaire n'a pas de sens pour ce type d'embrayage."""
    return any(nom == p or nom.startswith(p + "_") for p in MASQUES.get(type_embrayage, ()))


def type_embrayage_vehicule(exemplaire):
    """Type d'embrayage du véhicule ; MANUEL si rien n'est connu."""
    if exemplaire is None:
        return T.MANUEL
    emb = getattr(exemplaire, "voiture_embrayage", None)
    if emb is not None:
        nom = (emb.nom_du_type or "").casefold()
        if nom.startswith("double embrayage"):
            return T.DOUBLE_SEC if emb.type_lubrification == "SEC" else T.DOUBLE_HUILE
        if emb.type_lubrification == "BAIN_HUILE":
            return T.DOUBLE_HUILE                       # Multitronic : multi-disque à bain d'huile
        if emb.butee_embrayage == "AUTOMATIQUE" or emb.plateau_pression == "AUTOMATIQUE":
            return T.ROBOTISE
        return T.MANUEL

    boite = getattr(exemplaire, "voiture_boite", None)
    if boite is None:
        return T.MANUEL
    from voiture.voiture_embrayage.data.embrayages_auto import DCT
    nom = (boite.nom_du_type or "").casefold()
    type_boite = (boite.type_de_boite or "").upper()
    if nom.startswith(DCT) or nom.startswith("pdk"):
        return T.DOUBLE_SEC if any(s in nom for s in DCT_SEC) else T.DOUBLE_HUILE
    if type_boite == "SEMI-AUTOMATIQUE":
        return T.ROBOTISE
    if type_boite in ("AUTOMATIQUE", "ELECTRIQUE"):
        return T.SANS
    return T.MANUEL


def type_demande(request, defaut):
    """Type choisi par l'utilisateur (?type_embrayage=…) s'il est valide, sinon le type par défaut."""
    valeur = (request.GET.get("type_embrayage") or "").upper()
    return valeur if valeur in T.values else defaut
