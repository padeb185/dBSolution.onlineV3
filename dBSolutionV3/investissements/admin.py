from django.contrib import admin

# Register your models here.

from .models import CommandeVehicule


@admin.register(CommandeVehicule)
class CommandeVehiculeAdmin(admin.ModelAdmin):
    list_display = ("marque", "modele", "variante_libelle", "statut", "prix_total", "acompte", "date_commande",
                    "date_livraison_prevue", "societe")
    list_filter = ("statut", "marque")
    search_fields = ("marque", "modele", "variante_libelle", "numero_commande")
