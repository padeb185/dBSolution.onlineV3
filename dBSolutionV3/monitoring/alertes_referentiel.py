# -*- coding: utf-8 -*-
"""
Alertes du référentiel pour les administrateurs de la plateforme.

Quand un utilisateur d'un tenant crée une marque, un modèle (ou une génération, une variante), un moteur, une boîte,
un embrayage, des freins avant / arrière ou à tambour, saisit une couleur absente des couleurs d'origine du modèle,
ou entre des tolérances de métrologie, une ligne AlerteReferentiel est écrite dans le schéma public.
Ces lignes ne sont lisibles que par les administrateurs de la plateforme (settings.ADMINS_PLATEFORME) :
le tenant n'en voit rien.

Ne sont pas signalés : les chargements par commande (pas d'utilisateur de requête), les saisies des administrateurs
de la plateforme eux-mêmes et le schéma public. Une erreur ici n'empêche jamais l'enregistrement du tenant.
"""
import logging
from decimal import Decimal

from django.apps import apps
from django.conf import settings
from django.db import connection, transaction
from django.db.models.signals import post_init, post_save

logger = logging.getLogger(__name__)

# (app_label, modèle) → type d'alerte ; VoitureModele : modèle / génération / variante selon les existants
MODELES_SURVEILLES = {
    ("voiture_marque", "VoitureMarque"): "marque",
    ("voiture_modele", "VoitureModele"): None,
    ("voiture_moteur", "MoteurVoiture"): "moteur",
    ("voiture_boite", "VoitureBoite"): "boite",
    ("voiture_embrayage", "VoitureEmbrayage"): "embrayage",
    ("voiture_freins_av", "VoitureFreinsAV"): "freins_av",
    ("voiture_freins_ar", "VoitureFreinsAR"): "freins_ar",
    ("voiture_freins_tambours", "VoitureFreinsTambour"): "tambours",
}
CHAMPS_IGNORES = {"id", "societe", "created_at", "updated_at", "cree_le", "modifie_le"}
MAX_DETAILS = 40


# ------------------------------------------------------------------
# Qui voit / qui déclenche
# ------------------------------------------------------------------
def est_admin_plateforme(user):
    """Administrateur de la plateforme : is_staff + is_superuser ET e-mail dans settings.ADMINS_PLATEFORME
    (les administrateurs des tenants ont aussi is_staff + is_superuser)."""
    if user is None or not getattr(user, "is_authenticated", False):
        return False
    if not (user.is_staff and user.is_superuser):
        return False
    admins = getattr(settings, "ADMINS_PLATEFORME", [])
    return (getattr(user, "email", "") or "").strip().lower() in admins


def _contexte():
    """(schéma, utilisateur) si l'enregistrement vient d'un utilisateur de tenant dans une requête, sinon None."""
    schema = getattr(connection, "schema_name", None)
    from django_tenants.utils import get_public_schema_name
    if not schema or schema == get_public_schema_name():
        return None
    try:
        from notifications.middleware import utilisateur_courant
        user = utilisateur_courant()
    except Exception:
        user = None
    if user is None or est_admin_plateforme(user):
        return None
    return schema, user


# ------------------------------------------------------------------
# Écriture (après validation de la transaction, dans le schéma public)
# ------------------------------------------------------------------
def _texte(v):
    if v is None or v == "":
        return None
    if isinstance(v, bool):
        return "oui" if v else "non"
    if isinstance(v, Decimal):
        return format(v.normalize(), "f")
    return str(v)[:200]


def _details(instance, champs=None):
    """[[libellé, valeur]] des champs renseignés (ou des seuls champs donnés)."""
    lignes = []
    for f in instance._meta.concrete_fields:
        if f.name in CHAMPS_IGNORES or (champs is not None and f.name not in champs):
            continue
        if f.is_relation:
            try:
                v = getattr(instance, f.name)
            except Exception:
                v = None
        else:
            v = getattr(instance, f.attname, None)
            if f.choices and v not in (None, ""):
                try:
                    v = getattr(instance, f"get_{f.name}_display")()
                except Exception:
                    pass
        t = _texte(v)
        if t is not None:
            lignes.append([str(f.verbose_name), t])
        if len(lignes) >= MAX_DETAILS:
            break
    return lignes


def _nom_tenant(schema):
    from django_tenants.utils import get_public_schema_name, schema_context
    try:
        from societe.models import Societe
        with schema_context(get_public_schema_name()):
            s = Societe.objects.filter(schema_name=schema).only("nom").first()
        return (s.nom if s else "")[:200]
    except Exception:
        return ""


def alerter(type_, instance, details, action="creation", objet=None):
    ctx = _contexte()
    if ctx is None:
        return
    schema, user = ctx
    valeurs = {
        "schema_name": schema,
        "type": type_,
        "action": action,
        "objet": (objet if objet is not None else str(instance))[:255],
        "objet_id": str(getattr(instance, "pk", "") or "")[:64],
        "auteur_email": (getattr(user, "email", "") or "")[:254],
        "auteur_nom": (" ".join(p for p in (getattr(user, "prenom", ""), getattr(user, "nom", "")) if p)
                       or str(user))[:200],
        "details": details,
    }

    def ecrire():
        from django_tenants.utils import get_public_schema_name, schema_context
        try:
            from .models import AlerteReferentiel
            nom = _nom_tenant(schema)
            with schema_context(get_public_schema_name()):
                AlerteReferentiel.objects.create(tenant_nom=nom, **valeurs)
        except Exception:
            logger.exception("Alerte référentiel non enregistrée (%s, %s)", schema, type_)

    try:
        transaction.on_commit(ecrire)
    except Exception:
        logger.exception("Alerte référentiel : on_commit impossible")


# ------------------------------------------------------------------
# Référentiel : créations
# ------------------------------------------------------------------
def _type_modele(instance):
    """Modèle nouveau pour la marque, génération nouvelle pour le modèle, sinon variante."""
    M = instance.__class__
    freres = M.objects.filter(voiture_marque_id=instance.voiture_marque_id,
                              nom_modele__iexact=instance.nom_modele or "").exclude(pk=instance.pk)
    if not freres.exists():
        return "modele"
    gen = (instance.generation or "").strip()
    from django.db.models import Q
    meme_gen = (freres.filter(generation__iexact=gen) if gen
                else freres.filter(Q(generation__isnull=True) | Q(generation="")))
    return "variante" if meme_gen.exists() else "generation"


def _sur_creation(sender, instance, created, raw=False, **kwargs):
    if not created or raw:
        return
    try:
        if _contexte() is None:
            return
        type_ = MODELES_SURVEILLES.get((sender._meta.app_label, sender.__name__))
        if type_ is None:
            type_ = _type_modele(instance)
        objet = str(instance)
        if type_ in ("modele", "generation", "variante"):
            marque = getattr(instance, "voiture_marque", None)
            objet = f"{marque} {instance}" if marque else objet
        alerter(type_, instance, _details(instance), objet=objet)
    except Exception:
        logger.exception("Alerte référentiel : création %s", sender.__name__)


# ------------------------------------------------------------------
# Couleur d'un véhicule absente des couleurs d'origine du modèle
# ------------------------------------------------------------------
def _norm(x):
    return " ".join(str(x or "").lower().replace("-", " ").split())


def _couleur_connue(modele, couleur, code):
    from voiture.voiture_exemplaire import couleurs as ref
    c_nom, c_code = _norm(couleur), _norm(code).replace(" ", "")
    for c in ref.chercher(modele):
        if c_code and c_code == _norm(c.code).replace(" ", ""):
            return True
        noms = {_norm(c.nom)} | {_norm(n) for n in str(getattr(c, "autres_noms", "") or "").split(",") if n.strip()}
        if c_nom and c_nom in noms:
            return True
    return False


def _init_exemplaire(sender, instance, **kwargs):
    instance._alerte_couleur = (instance.__dict__.get("couleur"), instance.__dict__.get("code_couleur"))


def _sur_exemplaire(sender, instance, created, raw=False, **kwargs):
    if raw:
        return
    try:
        couleur, code = instance.couleur, instance.code_couleur
        avant = getattr(instance, "_alerte_couleur", (None, None))
        instance._alerte_couleur = (couleur, code)
        if not (couleur or code) or (not created and (couleur, code) == avant):
            return
        if _contexte() is None:
            return
        modele = instance.voiture_modele
        if _couleur_connue(modele, couleur, code):
            return
        objet = " – ".join(p for p in (couleur, code) if p)
        alerter("couleur", instance, [
            [str(instance._meta.get_field("couleur").verbose_name), couleur or ""],
            [str(instance._meta.get_field("code_couleur").verbose_name), code or ""],
            ["Marque / modèle", f"{instance.voiture_marque} {modele}"],
            ["Véhicule", str(instance)],
        ], action="creation" if created else "modification",
            objet=f"{objet} ({instance.voiture_marque} {modele})")
    except Exception:
        logger.exception("Alerte référentiel : couleur")


# ------------------------------------------------------------------
# Tolérances de métrologie
# ------------------------------------------------------------------
def _champs_tol(instance):
    return [f.attname for f in instance._meta.concrete_fields
            if f.name.startswith("tol_") or f.name.startswith("volume_")]


def _init_tol(sender, instance, **kwargs):
    instance._alerte_tol = {c: instance.__dict__.get(c) for c in _champs_tol(instance)}


def _modifies(instance):
    avant = getattr(instance, "_alerte_tol", {})
    return [c for c in _champs_tol(instance) if getattr(instance, c) != avant.get(c)
            and getattr(instance, c) not in (None, "")]


def _sur_tolerance(sender, instance, created, raw=False, **kwargs):
    """Référentiel des tolérances constructeur (ToleranceMoteur) : création ou valeurs modifiées."""
    if raw:
        return
    try:
        champs = _modifies(instance)
        instance._alerte_tol = {c: getattr(instance, c) for c in _champs_tol(instance)}
        if not champs or _contexte() is None:
            return
        alerter("tolerances", instance, _details(instance, set(champs) | {"source"}),
                action="creation" if created else "modification")
    except Exception:
        logger.exception("Alerte référentiel : tolérances")


def _sur_metrologie(sender, instance, created, raw=False, **kwargs):
    """Métrologie moteur : tolérances saisies qui diffèrent des tolérances constructeur du moteur."""
    if raw:
        return
    try:
        champs = _modifies(instance)
        instance._alerte_tol = {c: getattr(instance, c) for c in _champs_tol(instance)}
        if not champs or _contexte() is None:
            return
        try:
            from voiture.voiture_moteur.tolerances import tolerances_moteur
            ref = tolerances_moteur(instance.moteur_lie, getattr(instance, "preparation", "standard"))[0]
        except Exception:
            ref = {}
        differents = [c for c in champs if ref.get(c) != getattr(instance, c)]
        if not differents:
            return
        moteur = instance.moteur_lie
        lignes = _details(instance, set(differents))
        for l, c in zip(lignes, [c for c in _champs_tol(instance) if c in differents]):
            if ref.get(c) is not None:
                l[1] = f"{l[1]} (constructeur : {_texte(ref[c])})"
        lignes.insert(0, ["Moteur", str(moteur) if moteur else "—"])
        alerter("tolerances_metro", instance, lignes, action="creation" if created else "modification",
                objet=f"{moteur or ''} – {instance.voiture_exemplaire or ''}".strip(" –"))
    except Exception:
        logger.exception("Alerte référentiel : métrologie")


# ------------------------------------------------------------------
def brancher():
    for (app_label, nom), _t in MODELES_SURVEILLES.items():
        try:
            m = apps.get_model(app_label, nom)
        except LookupError:
            continue
        post_save.connect(_sur_creation, sender=m, dispatch_uid=f"alerte_ref_{app_label}_{nom}")
    branchements = [
        ("voiture_exemplaire", "VoitureExemplaire", _init_exemplaire, _sur_exemplaire),
        ("voiture_moteur", "ToleranceMoteur", _init_tol, _sur_tolerance),
        ("metrologie_moteur", "MetrologieMoteur", _init_tol, _sur_metrologie),
    ]
    for app_label, nom, init, save in branchements:
        try:
            m = apps.get_model(app_label, nom)
        except LookupError:
            continue
        post_init.connect(init, sender=m, dispatch_uid=f"alerte_ref_init_{app_label}_{nom}")
        post_save.connect(save, sender=m, dispatch_uid=f"alerte_ref_{app_label}_{nom}")
