from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class VtcConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "vtc"
    verbose_name = _("VTC (transport de personnes avec chauffeur)")

    def ready(self):
        from django.db.models.signals import post_save
        from voiture.voiture_exemplaire.models import VoitureExemplaire
        from .synchro import vehicule_enregistre
        post_save.connect(vehicule_enregistre, sender=VoitureExemplaire, dispatch_uid="vtc_vehicule_enregistre")
