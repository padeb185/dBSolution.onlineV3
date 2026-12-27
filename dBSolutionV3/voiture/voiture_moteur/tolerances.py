"""
Tolérances constructeur de métrologie moteur, par constructeur et par moteur (ToleranceMoteur).

Deux niveaux, du plus général au plus précis :
  1. constructeur seul (code moteur vide) : règles générales du motoriste (ex. jeu à la coupe des segments) ;
  2. constructeur + code moteur (ex. Volkswagen EA888) : données du manuel de réparation de ce moteur.
Le niveau moteur complète / remplace le niveau constructeur, champ par champ. Le code moteur est comparé
sans tenir compte de la casse, des espaces et des tirets (« EA888 », « ea 888 », « EA-888 »).

À la création d'une métrologie, ces tolérances sont reprises pour le moteur monté sur le véhicule ;
une métrologie peut aussi enregistrer ses tolérances comme données constructeur du moteur.

    from voiture.voiture_moteur.tolerances import tolerances_pour, enregistrer_tolerances
    valeurs, sources = tolerances_pour("Volkswagen", "EA888")

Un référentiel sourcé est livré pour quelques moteurs (data/tolerances_ref.py : manuels d'atelier Ford et
Renault) ; il sert de base et est complété / remplacé par les tolérances saisies dans l'application (manuels
RTA, ETAI, Elsa, WIS, TIS…), importées d'un CSV (commande recuperer_tolerances_moteurs) ou reprises des
métrologies. Priorité, champ par champ : référentiel livré < règles générales du constructeur < code moteur.
"""
import re

from django.utils.translation import gettext_lazy as _

# (champ, libellé, groupe) – mêmes noms que les champs tol_* de MetrologieMoteur
CHAMPS_TOLERANCES = [
    ("tol_chemise_diametre_min", _("Chemise : diamètre mini"), "chemise"),
    ("tol_chemise_diametre_max", _("Chemise : diamètre maxi (usure)"), "chemise"),
    ("tol_chemise_ovalisation_max", _("Chemise : ovalisation maxi"), "chemise"),
    ("tol_chemise_conicite_max", _("Chemise : conicité maxi"), "chemise"),
    ("tol_jeu_piston_min", _("Jeu piston / chemise mini"), "chemise"),
    ("tol_jeu_piston_max", _("Jeu piston / chemise maxi"), "chemise"),
    ("tol_segment_feu_min", _("Segment de feu : jeu à la coupe mini"), "segments"),
    ("tol_segment_feu_max", _("Segment de feu : jeu à la coupe maxi"), "segments"),
    ("tol_segment_etancheite_min", _("Segment d'étanchéité : jeu à la coupe mini"), "segments"),
    ("tol_segment_etancheite_max", _("Segment d'étanchéité : jeu à la coupe maxi"), "segments"),
    ("tol_segment_racleur_min", _("Segment racleur : jeu à la coupe mini"), "segments"),
    ("tol_segment_racleur_max", _("Segment racleur : jeu à la coupe maxi"), "segments"),
    ("tol_maneton_diametre_min", _("Maneton : diamètre mini"), "vilebrequin"),
    ("tol_maneton_diametre_max", _("Maneton : diamètre maxi"), "vilebrequin"),
    ("tol_maneton_ovalisation_max", _("Maneton : ovalisation maxi"), "vilebrequin"),
    ("tol_maneton_conicite_max", _("Maneton : conicité maxi"), "vilebrequin"),
    ("tol_tourillon_diametre_min", _("Tourillon : diamètre mini"), "vilebrequin"),
    ("tol_tourillon_diametre_max", _("Tourillon : diamètre maxi"), "vilebrequin"),
    ("tol_tourillon_ovalisation_max", _("Tourillon : ovalisation maxi"), "vilebrequin"),
    ("tol_tourillon_conicite_max", _("Tourillon : conicité maxi"), "vilebrequin"),
    ("tol_jeu_maneton_min", _("Jeu coussinets de bielle / maneton mini"), "coussinets"),
    ("tol_jeu_maneton_max", _("Jeu coussinets de bielle / maneton maxi"), "coussinets"),
    ("tol_jeu_tourillon_min", _("Jeu coussinets de palier / tourillon mini"), "coussinets"),
    ("tol_jeu_tourillon_max", _("Jeu coussinets de palier / tourillon maxi"), "coussinets"),
    ("tol_pied_bielle_ovalisation_max", _("Pied de bielle : ovalisation maxi"), "bielle"),
    ("tol_jeu_pied_bielle_min", _("Jeu axe / pied de bielle mini"), "bielle"),
    ("tol_jeu_pied_bielle_max", _("Jeu axe / pied de bielle maxi"), "bielle"),
]
# Moteur rotatif (Wankel) : stator (trochoïde), flasques, rotor et segments d'étanchéité
CHAMPS_TOLERANCES_WANKEL = [
    ("tol_stator_largeur_min", _("Stator : largeur mini"), "wankel"),
    ("tol_stator_largeur_max", _("Stator : largeur maxi"), "wankel"),
    ("tol_stator_largeur_ecart_max", _("Stator : écart de largeur maxi"), "wankel"),
    ("tol_trochoide_usure_max", _("Trochoïde : usure maxi"), "wankel"),
    ("tol_flasque_usure_max", _("Flasques : usure maxi"), "wankel"),
    ("tol_flasque_planeite_max", _("Flasques : défaut de planéité maxi"), "wankel"),
    ("tol_jeu_lateral_rotor_min", _("Jeu latéral rotor / flasques mini"), "wankel"),
    ("tol_jeu_lateral_rotor_max", _("Jeu latéral rotor / flasques maxi"), "wankel"),
    ("tol_apex_hauteur_min", _("Segment d'apex : hauteur mini"), "wankel"),
    ("tol_jeu_apex_gorge_max", _("Segment d'apex : jeu dans la gorge maxi"), "wankel"),
    ("tol_jeu_apex_longueur_max", _("Segment d'apex : jeu en longueur maxi"), "wankel"),
    ("tol_jeu_segment_lateral_gorge_max", _("Segment latéral : jeu dans la gorge maxi"), "wankel"),
    ("tol_jeu_segment_lateral_coin_max", _("Segment latéral / segment de coin : jeu maxi"), "wankel"),
    ("tol_jeu_segment_coin_max", _("Segment de coin : jeu dans son logement maxi"), "wankel"),
]
CHAMPS_TOLERANCES = CHAMPS_TOLERANCES + CHAMPS_TOLERANCES_WANKEL
# Données constructeur complémentaires (chambre de combustion)
CHAMPS_CHAMBRE = [
    ("volume_chambre_nominal_cm3", _("Volume de la chambre de combustion constructeur (cm³)"), "chambre"),
    ("volume_complementaire_cm3", _("Volume joint de culasse + piston (cm³)"), "chambre"),
]
CHAMPS = [c for c, _l, _g in CHAMPS_TOLERANCES + CHAMPS_CHAMBRE]

GROUPES = [
    ("chemise", _("Chemises et pistons")),
    ("segments", _("Segments – jeu à la coupe")),
    ("vilebrequin", _("Vilebrequin – manetons et tourillons")),
    ("coussinets", _("Coussinets – jeux de fonctionnement")),
    ("bielle", _("Pied de bielle")),
    ("chambre", _("Chambre de combustion")),
    ("wankel", _("Moteur rotatif (Wankel) – stator, flasques, rotor et segments")),
]


def normaliser_code(code):
    """« EA-888 » / « ea 888 » → « EA888 » (comparaison des codes moteur)."""
    return re.sub(r"[\s\-_./]", "", str(code or "")).upper()


def normaliser_motoriste(motoriste):
    return " ".join(str(motoriste or "").split()).casefold()


def fusionner(generale=None, specifique=None, livree=None):
    """
    Valeurs du référentiel livré, complétées / remplacées par celles du niveau constructeur, puis du niveau moteur.
    generale, specifique, livree : dict {champ: valeur} (ou None).
    Retourne (valeurs, origine {champ: "moteur"|"constructeur"|"referentiel"}).
    """
    valeurs, origine = {}, {}
    for niveau, donnees in (("referentiel", livree or {}), ("constructeur", generale or {}),
                            ("moteur", specifique or {})):
        for champ in CHAMPS:
            v = donnees.get(champ)
            if v not in (None, ""):
                valeurs[champ] = v
                origine[champ] = niveau
    return valeurs, origine


def _valeurs_objet(obj):
    return {c: getattr(obj, c) for c in CHAMPS} if obj is not None else {}


STANDARD = "standard"


def references(motoriste, code_moteur="", preparation=STANDARD):
    """(référence constructeur, référence moteur) de la préparation : objets ToleranceMoteur ou None."""
    from .models import ToleranceMoteur
    preparation = preparation or STANDARD
    cle_m = normaliser_motoriste(motoriste)
    if not cle_m:
        return None, None
    cle_c = normaliser_code(code_moteur)
    generale = specifique = None
    for t in ToleranceMoteur.objects.filter(motoriste__iexact=" ".join(str(motoriste).split()),
                                            preparation=preparation):
        if normaliser_motoriste(t.motoriste) != cle_m:
            continue
        code = normaliser_code(t.code_moteur)
        if not code:
            generale = t
        elif cle_c and code == cle_c:
            specifique = t
    return generale, specifique


def tolerances_pour(motoriste, code_moteur="", preparation=STANDARD):
    """
    Tolérances constructeur d'un moteur : (valeurs {champ: Decimal}, sources [ToleranceMoteur | ToleranceLivree]).
    Les valeurs du code moteur priment sur celles du constructeur, qui priment sur le référentiel livré.
    Préparation sport / rallye / compétition : ses jeux (constructeur puis code moteur) remplacent, champ par
    champ, ceux du standard ; un champ vide garde la valeur standard.
    """
    from .data.tolerances_ref import reference_livree
    generale, specifique = references(motoriste, code_moteur)
    livree = reference_livree(motoriste, code_moteur)
    valeurs, origine = fusionner(_valeurs_objet(generale), _valeurs_objet(specifique),
                                 livree.valeurs if livree else None)
    sources = [t for t in (specifique, generale) if t is not None]
    if livree is not None and "referentiel" in origine.values():
        sources.append(livree)
    if preparation and preparation != STANDARD:
        gen_p, spe_p = references(motoriste, code_moteur, preparation)
        for t in (gen_p, spe_p):
            for champ, v in _valeurs_objet(t).items():
                if v not in (None, ""):
                    valeurs[champ] = v
        sources = [t for t in (spe_p, gen_p) if t is not None] + sources
    return valeurs, sources


def tolerances_moteur(moteur, preparation=STANDARD):
    """Raccourci pour une fiche MoteurVoiture."""
    if moteur is None:
        return {}, []
    return tolerances_pour(moteur.motoriste, moteur.code_moteur, preparation)


def enregistrer_tolerances(motoriste, code_moteur, valeurs, source="", ecraser=False, preparation=STANDARD):
    """
    Crée ou complète la référence (motoriste, code moteur) avec les valeurs non vides.
    ecraser=False : seuls les champs vides de la référence sont remplis.
    Retourne (référence, nombre de champs modifiés).
    """
    from .models import ToleranceMoteur
    motoriste = " ".join(str(motoriste or "").split())
    if not motoriste:
        return None, 0
    preparation = preparation or STANDARD
    _generale, specifique = references(motoriste, code_moteur, preparation)
    if not normaliser_code(code_moteur):
        specifique = _generale
    ref = specifique or ToleranceMoteur(motoriste=motoriste, code_moteur=str(code_moteur or "").strip(),
                                        preparation=preparation)
    modifies = 0
    for champ in CHAMPS:
        v = valeurs.get(champ)
        if v in (None, ""):
            continue
        if ecraser or getattr(ref, champ) in (None, ""):
            if getattr(ref, champ) != v:
                setattr(ref, champ, v)
                modifies += 1
    if source and (ecraser or not ref.source):
        ref.source = source[:120]
    if modifies or ref.pk is None:
        if any(getattr(ref, c) not in (None, "") for c in CHAMPS):
            ref.save()
        else:
            return None, 0
    return ref, modifies
