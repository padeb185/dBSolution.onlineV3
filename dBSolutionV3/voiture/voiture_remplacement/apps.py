from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class VoitureRemplacementConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "voiture.voiture_remplacement"
    label = "voiture_remplacement"
    verbose_name = _("Véhicules de remplacement")
