# -*- coding: utf-8 -*-
"""Aide de page : bouton « ? » en bas de chaque page (gabarit base.html).

Pour chaque page, l'aide explique :
  1. à quoi sert la page ;
  2. comment l'utiliser (étapes) ;
  3. le formulaire, champ par champ (lu directement sur le formulaire Django affiché).

Les textes rédigés à la main se trouvent dans un module « aide.py » de chaque application :

    from django.utils.translation import gettext_lazy as _
    AIDE = {
        "voiture_exemplaire:couleurs_origine": {
            "but": _("…"),
            "etapes": [_("…"), _("…")],
            "champs": {"marque": _("…")},       # complète l'aide d'un champ
        },
    }

Une page sans texte rédigé reçoit une aide générée d'après son type (liste, ajout, modification,
suppression, détail, tableau de bord) et le modèle concerné.
"""
import importlib
from functools import lru_cache

from django import forms
from django.apps import apps
from django.forms.formsets import BaseFormSet
from django.utils.text import capfirst
from django.utils.translation import gettext as _

# ---------------------------------------------------------------------------
# Textes rédigés (modules <app>/aide.py)
# ---------------------------------------------------------------------------


@lru_cache(maxsize=1)
def registre():
    res = {}
    for cfg in apps.get_app_configs():
        try:
            mod = importlib.import_module(f"{cfg.name}.aide")
        except ModuleNotFoundError as e:
            if e.name != f"{cfg.name}.aide":
                raise
            continue
        res.update(getattr(mod, "AIDE", {}))
    return res


# ---------------------------------------------------------------------------
# Type de page
# ---------------------------------------------------------------------------
_MOTS = (
    ("suppression", ("supprimer", "delete", "suppression", "effacer")),
    ("ajout", ("ajouter", "creer", "create", "new", "nouveau", "nouvelle", "add", "ajout", "creation")),
    ("modification", ("modifier", "edit", "update", "modification", "editer")),
    ("liste", ("list", "liste", "index", "historique")),
    ("detail", ("detail", "fiche", "voir", "view")),
    ("tableau", ("dashboard", "tableau", "accueil", "home", "stats", "statistiques", "synthese", "pilotage")),
)


def type_page(nom_url, context):
    mots = set((nom_url or "").replace("-", "_").split("_"))
    for genre, cles in _MOTS:
        if mots & set(cles):
            return genre
    form = context.get("form")
    if isinstance(form, forms.BaseForm):
        inst = getattr(form, "instance", None)
        return "modification" if getattr(inst, "pk", None) else "ajout"
    if context.get("object_list") is not None or context.get("page_obj") is not None:
        return "liste"
    if context.get("object") is not None:
        return "detail"
    return "page"


def _modele(context):
    form = context.get("form")
    for cand in (getattr(getattr(form, "_meta", None), "model", None),
                 getattr(context.get("object"), "_meta", None) and type(context.get("object")),
                 getattr(context.get("object_list"), "model", None),
                 getattr(context.get("view"), "model", None)):
        if cand is not None and hasattr(cand, "_meta"):
            return cand
    return None


def _noms_modele(modele):
    if modele is None:
        return "", ""
    return str(modele._meta.verbose_name), str(modele._meta.verbose_name_plural)


def texte_auto(genre, modele):
    nom, noms = _noms_modele(modele)
    if genre == "liste":
        but = (_("Cette page affiche la liste des %(noms)s enregistrés.") % {"noms": noms} if noms
               else _("Cette page affiche une liste d'enregistrements."))
        etapes = [_("Parcourez la liste ; utilisez la recherche et les filtres en haut de page pour la réduire."),
                  _("Cliquez sur une ligne (ou sur son bouton) pour l'ouvrir, la modifier ou la supprimer."),
                  _("Utilisez le bouton d'ajout pour créer un nouvel enregistrement.")]
    elif genre == "ajout":
        but = (_("Cette page sert à ajouter un %(nom)s.") % {"nom": nom} if nom
               else _("Cette page sert à saisir un nouvel enregistrement."))
        etapes = [_("Remplissez les champs du formulaire ; les champs obligatoires sont signalés ci-dessous."),
                  _("Cliquez sur « Enregistrer » : la fiche est créée et vous êtes redirigé."),
                  _("Pour abandonner, quittez la page ou cliquez sur « Annuler » : rien n'est enregistré.")]
    elif genre == "modification":
        but = (_("Cette page sert à modifier un %(nom)s existant.") % {"nom": nom} if nom
               else _("Cette page sert à modifier un enregistrement existant."))
        etapes = [_("Les champs sont pré-remplis avec les valeurs actuelles : changez seulement ce qui doit l'être."),
                  _("Cliquez sur « Enregistrer » pour valider les changements."),
                  _("Pour abandonner, quittez la page : les valeurs d'origine sont conservées.")]
    elif genre == "suppression":
        but = (_("Cette page demande la confirmation avant de supprimer un %(nom)s.") % {"nom": nom} if nom
               else _("Cette page demande la confirmation avant une suppression."))
        etapes = [_("Vérifiez que l'élément affiché est bien celui à supprimer."),
                  _("Confirmez pour supprimer définitivement, ou revenez en arrière pour annuler.")]
    elif genre == "detail":
        but = (_("Cette page présente la fiche complète d'un %(nom)s.") % {"nom": nom} if nom
               else _("Cette page présente le détail d'un enregistrement."))
        etapes = [_("Consultez les informations ; les boutons de la page permettent de modifier, imprimer ou supprimer."),
                  _("Les liens mènent aux éléments liés (véhicule, facture, intervention…).")]
    elif genre == "tableau":
        but = _("Ce tableau de bord résume les chiffres et les éléments importants.")
        etapes = [_("Lisez les indicateurs ; cliquez sur un bloc pour ouvrir le détail correspondant."),
                  _("Changez la période ou les filtres quand la page en propose.")]
    else:
        but = _("Cette page fait partie de CarsCosts.")
        etapes = [_("Suivez les indications à l'écran ; les boutons en haut de page donnent accès aux actions possibles.")]
    return but, etapes


# ---------------------------------------------------------------------------
# Formulaire : description des champs
# ---------------------------------------------------------------------------


def _type_champ(champ):
    w = champ.field.widget
    if isinstance(w, forms.CheckboxInput):
        return _("Case à cocher")
    if isinstance(w, (forms.CheckboxSelectMultiple, forms.SelectMultiple)):
        return _("Choix multiple")
    if isinstance(w, (forms.Select, forms.RadioSelect)):
        return _("Choix dans une liste")
    if isinstance(w, forms.ClearableFileInput) or isinstance(w, forms.FileInput):
        return _("Fichier à joindre")
    if isinstance(champ.field, forms.DateTimeField):
        return _("Date et heure")
    if isinstance(champ.field, forms.DateField):
        return _("Date")
    if isinstance(champ.field, forms.TimeField):
        return _("Heure")
    if isinstance(champ.field, (forms.IntegerField, forms.DecimalField, forms.FloatField)):
        return _("Nombre")
    if isinstance(champ.field, forms.EmailField):
        return _("Adresse e-mail")
    if isinstance(w, forms.Textarea):
        return _("Texte libre (plusieurs lignes)")
    return _("Texte")


def _formulaires(context):
    vus = []
    for cle in ("form",):
        f = context.get(cle)
        if isinstance(f, forms.BaseForm):
            vus.append(f)
    for d in context.dicts if hasattr(context, "dicts") else [context]:
        for v in (d.values() if isinstance(d, dict) else []):
            if isinstance(v, forms.BaseForm) and v not in vus:
                vus.append(v)
            elif isinstance(v, BaseFormSet) and v.forms:
                f = v.forms[0]
                if f not in vus:
                    vus.append(f)
    return vus


def champs(context, precisions=None):
    precisions = precisions or {}
    out, deja = [], set()
    for f in _formulaires(context):
        for c in f.visible_fields():
            if c.name in deja or c.name in ("DELETE", "ORDER"):
                continue
            deja.add(c.name)
            aide = str(precisions.get(c.name) or "")
            ht = str(c.help_text or "")
            out.append({
                "nom": capfirst(str(c.label or c.name)),
                "type": _type_champ(c),
                "obligatoire": c.field.required,
                "aide": " ".join(x for x in (aide, ht) if x),
            })
    return out


def aide_page(context):
    request = context.get("request")
    match = getattr(request, "resolver_match", None)
    nom_url = getattr(match, "url_name", "") or ""
    cle = getattr(match, "view_name", "") or ""
    redige = registre().get(cle, {})
    genre = type_page(nom_url, context)
    but, etapes = texte_auto(genre, _modele(context))
    return {
        "aide_but": redige.get("but") or but,
        "aide_etapes": redige.get("etapes") or etapes,
        "aide_champs": champs(context, redige.get("champs")),
        "aide_redigee": bool(redige),
        "aide_cle": cle,
    }


# ---------------------------------------------------------------------------
# Aides types pour les registres (clients, fournisseurs, catalogues…)
# ---------------------------------------------------------------------------
from django.utils.text import format_lazy as _fl  # noqa: E402
from django.utils.translation import gettext_lazy as _l  # noqa: E402


def registre_liste(noms):
    return {"but": _fl(_l("Liste des fiches « {noms} » : cliquez sur une ligne pour ouvrir la fiche."), noms=noms),
            "etapes": [_l("Le bouton d'ajout en haut de page crée une nouvelle fiche."),
                       _l("Utilisez la recherche ou les filtres quand la page en propose.")]}


def registre_saisie(nom, quoi):
    return {"but": _fl(_l("Création ou modification d'une fiche « {nom} » : {quoi}."), nom=nom, quoi=quoi),
            "etapes": [_l("Remplissez les champs ; les champs obligatoires sont listés dans la partie « Le formulaire » ci-dessous."),
                       _l("Cliquez sur « Enregistrer », ou sur « Annuler » pour revenir sans rien changer.")]}


def registre_fiche(nom, quoi):
    return {"but": _fl(_l("Fiche « {nom} » : {quoi}."), nom=nom, quoi=quoi),
            "etapes": [_l("« Modifier » corrige la fiche ; « Supprimer » la retire si elle n'est plus utilisée.")]}


def registre_suppr(nom):
    return {"but": _fl(_l("Suppression d'une fiche « {nom} »."), nom=nom),
            "etapes": [_l("La page indique ce qui empêche la suppression et ce qui serait supprimé ou délié ; confirmez ou annulez.")]}


def registre_tdb(nom):
    return {"but": _fl(_l("Tableau de bord « {nom} » : nombre de fiches et accès rapides."), nom=nom),
            "etapes": [_l("Cliquez sur un bloc pour ouvrir la liste correspondante.")]}


def registre_crud(prefixe, noms, nom, quoi, cles):
    """Construit les aides d'un registre. cles : dict type -> nom d'URL (liste, saisie, modif, fiche, suppr, tdb)."""
    f = {"liste": lambda: registre_liste(noms), "saisie": lambda: registre_saisie(nom, quoi),
         "modif": lambda: registre_saisie(nom, quoi), "fiche": lambda: registre_fiche(nom, quoi),
         "suppr": lambda: registre_suppr(nom), "tdb": lambda: registre_tdb(noms)}
    res = {}
    for t, urls in cles.items():
        for u in ([urls] if isinstance(urls, str) else urls):
            res[f"{prefixe}:{u}"] = f[t]()
    return res
