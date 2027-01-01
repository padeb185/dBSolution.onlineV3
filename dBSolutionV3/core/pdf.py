"""
Documents PDF (WeasyPrint) : présentation commune à toute l'application.

- reponse_pdf(request, template, contexte, nom)   : rend un modèle qui étend « core/pdf/base.html » ;
- tableau_pdf(request, titre, sections, nom, …)   : états en tableau (journaux, listes, balances) sans modèle dédié.

Une section : {"titre", "colonnes", "lignes", "totaux", "vide"}
    colonnes : [(libellé, "g" | "d")]  (« d » = colonne de montants, alignée à droite)
    lignes   : [[cellule, …]] ; totaux : [[cellule, …]] (lignes en gras en fin de tableau)
Le texte des cellules est échappé par le modèle ; les montants se mettent en forme avec montant().
"""
import re

from django.http import HttpResponse
from django.template.defaultfilters import floatformat
from django.template.loader import render_to_string
from django.utils import timezone
from django.utils.http import content_disposition_header

# Au-delà, la mise en page dépasse une quinzaine de secondes : choisir une période plus courte
MAX_LIGNES = 2000


def montant(valeur, vide=""):
    """
    Montant à deux décimales avec séparateur de milliers, selon la langue.
    Montant nul : « vide » (cellule vide par défaut), ou « 0,00 » si vide vaut "0".
    """
    return floatformat(valeur or 0, "2g") if valeur or vide == "0" else vide


def nom_fichier(*parties):
    """Nom de fichier sûr : lettres, chiffres, « _ », « - » et « . » uniquement."""
    texte = "_".join(str(p) for p in parties if p not in (None, ""))
    return re.sub(r"[^\w.-]+", "_", texte).strip("_") + ".pdf"


def reponse_pdf(request, template, contexte, nom):
    from weasyprint import HTML
    contexte = {"societe": request.user.societe, "date_export": timezone.now(), **contexte}
    html = render_to_string(template, contexte, request=request)
    response = HttpResponse(HTML(string=html, base_url=request.build_absolute_uri()).write_pdf(),
                            content_type="application/pdf")
    response["Content-Disposition"] = content_disposition_header(False, nom)
    return response


def _avec_classes(section):
    """Associe à chaque cellule la classe d'alignement de sa colonne."""
    classes = ["r" if sens == "d" else "" for _libelle, sens in section["colonnes"]]
    return {**section, **{cle: [list(zip(classes, ligne)) for ligne in section.get(cle) or []]
                          for cle in ("lignes", "totaux")}}


def tableau_pdf(request, titre, sections, nom, sous_titre="", kpis=(), paysage=True, signatures=(),
                indicatif=False, note=""):
    return reponse_pdf(request, "core/pdf/tableau.html", {
        "titre": titre, "sous_titre": sous_titre, "sections": [_avec_classes(s) for s in sections], "kpis": kpis, "paysage": paysage,
        "signatures": signatures, "indicatif": indicatif, "note": note,
    }, nom)
