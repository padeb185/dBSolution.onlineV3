"""
Garages officiels repris dans les fournisseurs.

Chaque garage officiel a une fiche Fournisseur liée (Fournisseur.garage_officiel) : il apparaît ainsi dans la liste
des fournisseurs et dans tous les choix de fournisseur (pièces, carburant, achats, immobilisations…).
La fiche est créée ou mise à jour à chaque enregistrement du garage. Un fournisseur existant avec le même numéro de
TVA (ou, sans TVA, le même nom) est relié au garage au lieu d'être dupliqué.
"""
import logging

from django.db import IntegrityError, transaction

logger = logging.getLogger(__name__)


def _tva(v):
    return (v or "").replace(" ", "").replace(".", "").upper()[:20] or None


def _chercher(Fournisseur, garage):
    f = Fournisseur.objects.filter(garage_officiel_id=garage.pk).first()
    if f:
        return f
    tva = _tva(garage.numero_tva)
    if tva:
        f = Fournisseur.objects.filter(numero_tva=tva, garage_officiel__isnull=True).first()
        if f:
            return f
    return Fournisseur.objects.filter(nom__iexact=garage.nom, garage_officiel__isnull=True).first()


def synchroniser(garage, Fournisseur=None):
    """Crée ou met à jour la fiche fournisseur du garage. Retourne le fournisseur (None en cas de conflit)."""
    if Fournisseur is None:
        from fournisseur.models import Fournisseur
    f = _chercher(Fournisseur, garage)
    creation = f is None
    if creation:
        f = Fournisseur()
    tva = _tva(garage.numero_tva)
    # Nom : celui du garage, sauf s'il est déjà pris par un autre fournisseur (nom unique)
    if not Fournisseur.objects.filter(nom=garage.nom).exclude(pk=f.pk).exists():
        f.nom = garage.nom[:200]
    elif creation:
        f.nom = f"{garage.nom[:180]} ({str(garage.pk)[:8]})"
    if tva and not Fournisseur.objects.filter(numero_tva=tva).exclude(pk=f.pk).exists():
        f.numero_tva = tva
    elif creation:
        f.numero_tva = None
    if garage.peppol_id and len(garage.peppol_id) <= 50:
        f.peppol_id = garage.peppol_id
    elif creation:
        f.peppol_id = ""
    if garage.email:
        f.email = garage.email
    if garage.telephone:
        f.telephone_fixe = garage.telephone[:20]
    if garage.adresse_id:
        f.adresse_id = garage.adresse_id
        code = (getattr(garage.adresse, "code_pays", "") or "")[:2].upper()
        if code:
            f.country_code = code
    f.societe_id = garage.societe_id
    f.garage_officiel_id = garage.pk
    try:
        with transaction.atomic():
            f.save()
    except IntegrityError:
        logger.exception("Garage officiel %s : fiche fournisseur non synchronisée", garage.pk)
        return None
    return f
