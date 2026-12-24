from django.urls import path

from . import views

app_name = "voiture_occasion"

urlpatterns = [
    path("", views.accueil, name="accueil"),
    path("statistiques/", views.statistiques, name="statistiques"),
    path("ajouter/", views.ajouter, name="ajouter"),
    path("<uuid:pk>/", views.detail, name="detail"),
]
