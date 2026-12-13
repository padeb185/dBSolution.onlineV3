"""
Véhicules du parc dont le type d'utilisation est « VTC / taxi » : ajoutés automatiquement à l'espace VTC.
- à l'enregistrement du véhicule (signal post_save de VoitureExemplaire) ;
- à chaque ouverture de l'espace VTC (véhicules créés avant le module, imports…).
Un véhicule repassé à un autre type n'est pas retiré (ses relevés et documents restent) : la direction
peut le désactiver ou le retirer de l'espace VTC.
"""
import logging

logger = logging.getLogger(__name__)

TYPE_VTC = "vtc"


def synchroniser_vehicules(societe):
    """Crée la fiche VTC des véhicules « VTC / taxi » de la société qui n'en ont pas. Retourne le nombre créé."""
    from voiture.voiture_exemplaire.models import VoitureExemplaire
    from .models import VehiculeVTC
    if societe is None:
        return 0
    manquants = (VoitureExemplaire.objects.filter(societe=societe, type_utilisation=TYPE_VTC, vtc__isnull=True)
                 .only("pk", "societe_id"))
    n = 0
    for ex in manquants:
        _obj, cree = VehiculeVTC.objects.get_or_create(voiture_exemplaire=ex, defaults={"societe_id": ex.societe_id})
        n += int(cree)
    return n


def vehicule_enregistre(sender, instance, **kwargs):
    """Signal : un véhicule « VTC / taxi » enregistré reçoit sa fiche VTC (sans bloquer l'enregistrement)."""
    if getattr(instance, "type_utilisation", None) != TYPE_VTC or kwargs.get("raw"):
        return
    try:
        from .models import VehiculeVTC
        VehiculeVTC.objects.get_or_create(voiture_exemplaire=instance, defaults={"societe_id": instance.societe_id})
    except Exception:  # table absente (migration non passée), schéma public…
        logger.warning("Fiche VTC non créée pour le véhicule %s", getattr(instance, "pk", None), exc_info=True)
