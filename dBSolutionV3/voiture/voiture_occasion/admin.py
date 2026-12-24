from django.contrib import admin

from .models import FraisOccasion, VehiculeOccasion


class FraisInline(admin.TabularInline):
    model = FraisOccasion
    extra = 0


@admin.register(VehiculeOccasion)
class VehiculeOccasionAdmin(admin.ModelAdmin):
    list_display = ("exemplaire", "statut", "date_entree", "prix_affiche", "vendeur")
    list_filter = ("statut", "origine")
    raw_id_fields = ("exemplaire", "vendeur")
    inlines = [FraisInline]
