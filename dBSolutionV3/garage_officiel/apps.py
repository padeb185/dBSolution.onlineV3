from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class GarageOfficielConfig(AppConfig):
    name = "garage_officiel"
    verbose_name = _("Garages officiels")

    def ready(self):
        from . import signals  # noqa: F401  (garages repris dans les fournisseurs)
