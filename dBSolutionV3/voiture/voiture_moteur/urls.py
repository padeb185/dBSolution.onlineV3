from django.urls import path

from . import views_couples
from .views import (moteur_detail_view, ajouter_moteur_view, liste_moteur, modifier_moteur_view, delete_moteur_view)
from .views_tolerances import (tolerance_modifier, tolerance_supprimer, tolerances_du_moteur, tolerances_liste)

app_name = "voiture_moteur"  # ← très important

urlpatterns = [
    path("", liste_moteur, name="list"),

    path("ajouter/", ajouter_moteur_view, name="ajouter_moteur"),

    path("<uuid:moteur_id>/", moteur_detail_view, name="moteur_detail"),

    path("<uuid:moteur_id>/modifier/", modifier_moteur_view, name="modifier_moteur"),

    path("<uuid:pk>/supprimer/", delete_moteur_view, name="delete_moteur"),

    # Tolérances constructeur de métrologie (par constructeur et par moteur)
    path("tolerances/", tolerances_liste, name="tolerances_liste"),
    path("tolerances/ajouter/", tolerance_modifier, name="tolerance_ajouter"),
    path("tolerances/<int:pk>/", tolerance_modifier, name="tolerance_modifier"),
    path("tolerances/<int:pk>/supprimer/", tolerance_supprimer, name="tolerance_supprimer"),
    path("<uuid:moteur_id>/tolerances/", tolerances_du_moteur, name="tolerances_du_moteur"),
    path("<uuid:moteur_id>/couples-serrage/", views_couples.couples_du_moteur, name="couples_du_moteur"),

]