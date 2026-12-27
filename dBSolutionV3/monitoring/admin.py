from django.contrib import admin
from django.db import connection

from .models import AlerteReferentiel, MesureServeur, TraficTenant


class _PublicSeulement(admin.ModelAdmin):
    def has_module_permission(self, request):
        return connection.schema_name == "public" and request.user.is_superuser

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False


@admin.register(TraficTenant)
class TraficTenantAdmin(_PublicSeulement):
    list_display = ("tranche", "schema_name", "requetes", "erreurs_4xx", "erreurs_5xx", "duree_ms_max")
    list_filter = ("schema_name",)
    date_hierarchy = "tranche"


@admin.register(MesureServeur)
class MesureServeurAdmin(_PublicSeulement):
    list_display = ("horodatage", "cpu", "ram_pourcent", "disque_pourcent", "charge_1", "en_ligne", "sessions")
    date_hierarchy = "horodatage"


@admin.register(AlerteReferentiel)
class AlerteReferentielAdmin(_PublicSeulement):
    list_display = ("cree_le", "tenant_nom", "schema_name", "type", "action", "objet", "auteur_email", "lu")
    list_filter = ("type", "lu", "schema_name")
    search_fields = ("objet", "auteur_email", "tenant_nom")
    date_hierarchy = "cree_le"

    def has_module_permission(self, request):
        from .alertes_referentiel import est_admin_plateforme
        return connection.schema_name == "public" and est_admin_plateforme(request.user)

    def has_view_permission(self, request, obj=None):
        return self.has_module_permission(request)
