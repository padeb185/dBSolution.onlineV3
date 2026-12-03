from django.urls import path

from . import views

app_name = "voiture_freins_tambours"

urlpatterns = [
    path("", views.liste_tambours, name="tambours_list"),
    path("ajouter/", views.ajouter_tambour, name="ajouter_tambour"),
    path("<uuid:tambour_id>/", views.tambour_detail, name="tambour_detail"),
    path("<uuid:tambour_id>/modifier/", views.modifier_tambour, name="modifier_tambour"),
    path("<uuid:tambour_id>/supprimer/", views.supprimer_tambour, name="supprimer_tambour"),
]
