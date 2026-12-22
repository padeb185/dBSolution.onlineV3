from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from .models import VoitureModele
from .admin_forms import VoitureModeleAdminForm


@admin.register(VoitureModele)
class VoitureModeleAdmin(admin.ModelAdmin):
    form = VoitureModeleAdminForm

    list_display = (
        "nom_modele",
        "generation",
        "phase",
        "nom_variante",
        "voiture_marque",
        "nombre_portes",
        "nbre_places",
        "taille_reservoir",
        "created_at",
    )

    list_filter = (
        "voiture_marque",
        "nombre_portes",
        "nbre_places",
    )

    search_fields = (
        "nom_modele",
        "nom_variante",
        "generation",
        "voiture_marque__nom_marque",
    )

    ordering = (
        "voiture_marque",
        "nom_modele",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    fieldsets = (
        (_("Relations"), {
            "fields": (
                "voiture_marque",
            )
        }),
        (_("Informations du modèle"), {
            "fields": (
                "nom_modele",
                "generation",
                "phase",
                "nom_variante",
                "nombre_portes",
                "annee_debut",
                "mois_debut",
                "annee_fin",
                "mois_fin",
                "nbre_places",
                "taille_reservoir",
                "poids_kg",
                "co2_g_km",
                "co2_norme",
            )
        }),
        (_("Audit"), {
            "fields": (
                "created_at",
                "updated_at",
            )
        }),
    )
