from django.urls import path
from . import views
from . import views_totaux
from . import views_cartes
from . import views_lecture
from . import views_export
from .views import ajouter_fuel_all, fuel_delete,  modifier_fuel, FuelStatView, FuelExemplaireStatView, FuelListView

app_name = "fuel"

urlpatterns = [
    # Liste des fuels
    path(
        "",
        FuelListView.as_view(),
        name="fuel_list",
    ),

    # Ajouter un fuel
    path("formulaire/", ajouter_fuel_all, name="ajouter_fuel_all"),
    path("lire-ticket/", views_lecture.lire_ticket, name="lire_ticket"),

    # Détail d'un fuel (UUID)
    path("detail/<int:fuel_id>/", views.fuel_detail, name="fuel_detail"),


    path(
        '<int:fuel_id>/modifier/',
        modifier_fuel,
        name='modifier_fuel'
    ),

    path("stats/", FuelStatView.as_view(), name="fuel_stat"),

    # Totaux énergie (carburants + recharges + AdBlue) : mois / trimestre / année, TVA par pays, compta
    # Cartes carburant / recharge
    path("cartes/", views_cartes.cartes_liste, name="cartes_liste"),
    path("cartes/ajouter/", views_cartes.carte_ajouter, name="carte_ajouter"),
    path("cartes/mes-cartes/", views_cartes.mes_cartes, name="mes_cartes"),
    path("cartes/rapport/", views_cartes.cartes_rapport, name="cartes_rapport"),
    path("cartes/<int:pk>/utiliser/", views_cartes.carte_utiliser, name="carte_utiliser"),
    path("cartes/<int:pk>/", views_cartes.carte_detail, name="carte_detail"),
    path("cartes/<int:pk>/modifier/", views_cartes.carte_modifier, name="carte_modifier"),

    # Export CSV des pleins (un véhicule ou tous ; mois, trimestre, année ou tout)
    path("export.csv", views_export.export_carburant_csv, name="export_csv"),

    path("totaux/", views_totaux.energie_totaux, name="energie_totaux"),
    path("totaux/pdf/", views_totaux.energie_totaux_pdf, name="energie_totaux_pdf"),
    path("totaux/journal.csv", views_totaux.energie_journal_csv, name="energie_journal_csv"),

    # après
    path("stats_exemplaire/<uuid:exemplaire_id>/", FuelExemplaireStatView.as_view(), name="fuel_exemplaire_stat"),

    path(
        "delete/<int:fuel_id>/",
        views.fuel_delete,
        name="fuel_delete"
     ),


    path(
        "autocomplete-immatriculation/",
        views.autocomplete_immatriculation,
        name="autocomplete_immatriculation",
    ),
]

