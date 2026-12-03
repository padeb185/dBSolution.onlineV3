from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class VoitureFreinsTamboursConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "voiture.voiture_freins_tambours"
    verbose_name = _("Freins à tambours")
