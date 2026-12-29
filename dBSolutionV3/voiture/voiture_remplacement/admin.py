from django.contrib import admin

from .models import ContratRemplacement


@admin.register(ContratRemplacement)
class ContratRemplacementAdmin(admin.ModelAdmin):
    list_display = ("numero", "vehicule", "client_particulier", "societe_cliente", "date_depart", "date_retour", "statut", "tarification")
    list_filter = ("statut", "tarification")
    search_fields = ("numero", "vehicule__immatriculation", "client_particulier__nom", "vehicule_client")
