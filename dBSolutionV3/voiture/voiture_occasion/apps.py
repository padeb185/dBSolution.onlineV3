from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class VoitureOccasionConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "voiture.voiture_occasion"
    label = "voiture_occasion"
    verbose_name = _("Véhicules d'occasion (achat-revente)")

    def ready(self):
        from django.db.models.signals import post_save
        from voiture.voiture_exemplaire.models import VoitureExemplaire
        from .synchro import vehicule_enregistre
        post_save.connect(vehicule_enregistre, sender=VoitureExemplaire, dispatch_uid="occasion_vehicule_enregistre")
