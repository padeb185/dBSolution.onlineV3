from django.contrib import admin

from .models import VoitureFreinsTambour


@admin.register(VoitureFreinsTambour)
class VoitureFreinsTambourAdmin(admin.ModelAdmin):
    list_display = ("designation", "essieu", "diametre_tambour", "diametre_max_tambour", "nombre_trous", "entraxe",
                    "alesage", "marque_tambour")
    list_filter = ("essieu", "voitures_modeles__voiture_marque")
    search_fields = ("designation", "marque_tambour", "numero_oem_tambour", "voitures_modeles__nom_modele",
                     "voitures_modeles__voiture_marque__nom_marque")
    filter_horizontal = ("voitures_modeles", "voitures_exemplaires")
