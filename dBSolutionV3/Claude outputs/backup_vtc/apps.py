from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class VtcConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "vtc"
    verbose_name = _("VTC (transport de personnes avec chauffeur)")
