"""
Contrat de fourniture (CGV) : remplacement des variables, mise en forme HTML sûre, empreinte, acceptation.
"""
import hashlib
import html
import re
from datetime import date

from django.utils.formats import date_format
from django.utils.safestring import mark_safe

from .contrat_texte import VARIABLES

_VAR = re.compile(r"\{\{\s*([a-z_]+)\s*\}\}")
_GRAS = re.compile(r"\*\*(.+?)\*\*")


def _date(d):
    return date_format(d, "SHORT_DATE_FORMAT") if d else ""


def contexte(contrat, societe=None, jour=None):
    """Valeurs des variables du contrat (fournisseur, client, délais)."""
    from .models import TarifLicence
    tarif = TarifLicence.courant()
    adresse = getattr(societe, "adresse", None) if societe else None
    valeurs = {
        "fournisseur_nom": contrat.fournisseur_nom,
        "fournisseur_forme": contrat.fournisseur_forme,
        "fournisseur_bce": contrat.fournisseur_bce,
        "fournisseur_tva": contrat.fournisseur_tva,
        "fournisseur_adresse": contrat.fournisseur_adresse,
        "fournisseur_email": contrat.fournisseur_email,
        "fournisseur_site": contrat.fournisseur_site,
        "tribunal": contrat.tribunal,
        "client_nom": societe.nom if societe else "",
        "client_tva": (getattr(societe, "numero_tva", "") or "") if societe else "",
        "client_adresse": str(adresse) if adresse else "",
        "client_representant": (getattr(societe, "directeur", "") or "") if societe else "",
        "delai_paiement": str(contrat.delai_paiement_jours),
        "jours_grace": str(tarif.jours_grace if tarif else 14),
        "preavis_modification": str(contrat.preavis_modification_jours),
        "restitution_donnees": str(contrat.restitution_donnees_jours),
        "version": contrat.version,
        "date_vigueur": _date(contrat.date_vigueur),
        "date": _date(jour or date.today()),
    }
    return valeurs


def remplacer(texte, valeurs):
    """Remplace {{variable}} ; une variable vide reste visible sous forme de pointillés à compléter."""
    def sub(m):
        cle = m.group(1)
        if cle not in VARIABLES:
            return m.group(0)
        v = (valeurs.get(cle) or "").strip()
        return v or "…………"
    return _VAR.sub(sub, texte or "")


def texte_final(contrat, societe=None, jour=None):
    return remplacer(contrat.contenu, contexte(contrat, societe, jour))


def empreinte(texte):
    return hashlib.sha256((texte or "").encode("utf-8")).hexdigest()


def en_html(texte):
    """Mise en forme simple et sûre : # titre, ## article, - liste, **gras**, paragraphes."""
    sortie, liste, para = [], [], []

    def inline(s):
        return _GRAS.sub(r"<strong>\1</strong>", html.escape(s))

    def fermer():
        if para:
            sortie.append("<p>" + "<br>".join(inline(x) for x in para) + "</p>")
            para.clear()
        if liste:
            sortie.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in liste) + "</ul>")
            liste.clear()

    for ligne in (texte or "").splitlines():
        l = ligne.rstrip()
        if not l.strip():
            fermer()
        elif l.startswith("## "):
            fermer()
            sortie.append(f"<h2>{inline(l[3:])}</h2>")
        elif l.startswith("# "):
            fermer()
            sortie.append(f"<h1>{inline(l[2:])}</h1>")
        elif l.lstrip().startswith("- "):
            if para:
                fermer()
            liste.append(l.lstrip()[2:])
        else:
            if liste:
                fermer()
            para.append(l)
    fermer()
    return mark_safe("\n".join(sortie))


def acceptation_societe(societe, contrat=None):
    """Dernière acceptation de la version en vigueur (ou de la version donnée) par la société."""
    from .models import AcceptationContrat, ContratFourniture
    contrat = contrat or ContratFourniture.en_vigueur()
    if not contrat or not societe:
        return None
    return AcceptationContrat.objects.filter(contrat=contrat, societe=societe).order_by("-date").first()


def doit_accepter(societe):
    """True si un contrat est en vigueur et que la société ne l'a pas encore accepté."""
    from .models import ContratFourniture
    contrat = ContratFourniture.en_vigueur()
    return bool(contrat and societe and not acceptation_societe(societe, contrat))
