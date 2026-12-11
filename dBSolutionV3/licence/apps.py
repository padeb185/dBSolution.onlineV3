from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class LicenceConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "licence"
    verbose_name = _("Licences du logiciel")
