"""
Véhicules dont le type d'utilisation est « Revente (véhicule d'occasion) » : basculés automatiquement dans le
module occasion.
- à l'enregistrement du véhicule (signal post_save de VoitureExemplaire) ;
- à chaque ouverture du module (véhicules créés avant le module, imports, mise à jour en masse…).
Un véhicule repassé à un autre type n'est pas retiré (ses frais restent) : il passe au statut « Retiré ».
"""
import logging

logger = logging.getLogger(__name__)

TYPE_REVENTE = "revente"


def _defauts(ex):
    from django.utils import timezone
    return {"societe_id": ex.societe_id, "date_entree": getattr(ex, "date_achat", None) or timezone.localdate()}


def synchroniser_vehicules(societe):
    """Crée la fiche occasion des véhicules « Revente » de la société qui n'en ont pas. Retourne le nombre créé."""
    from voiture.voiture_exemplaire.models import VoitureExemplaire
    from .models import VehiculeOccasion
    if societe is None:
        return 0
    manquants = VoitureExemplaire.objects.filter(societe=societe, type_utilisation=TYPE_REVENTE, occasion__isnull=True)
    n = 0
    for ex in manquants:
        _obj, cree = VehiculeOccasion.objects.get_or_create(exemplaire=ex, defaults=_defauts(ex))
        n += int(cree)
    return n


def vehicule_enregistre(sender, instance, **kwargs):
    """Signal : un véhicule « Revente » enregistré reçoit sa fiche occasion (sans bloquer l'enregistrement)."""
    if getattr(instance, "type_utilisation", None) != TYPE_REVENTE or kwargs.get("raw"):
        return
    try:
        from django.db import transaction
        from .models import VehiculeOccasion
        with transaction.atomic():  # point de sauvegarde : un échec n'annule pas l'enregistrement du véhicule
            VehiculeOccasion.objects.get_or_create(exemplaire=instance, defaults=_defauts(instance))
    except Exception:  # table absente (migration non passée), schéma public…
        logger.warning("Fiche occasion non créée pour le véhicule %s", getattr(instance, "pk", None), exc_info=True)
