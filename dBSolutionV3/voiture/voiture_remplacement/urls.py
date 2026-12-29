from django.urls import path

from . import views

app_name = "voiture_remplacement"

urlpatterns = [
    path("", views.liste, name="liste"),
    path("ajouter/", views.ajouter, name="ajouter"),
    path("<uuid:pk>/", views.detail, name="detail"),
    path("<uuid:pk>/modifier/", views.modifier, name="modifier"),
    path("<uuid:pk>/retour/", views.retour, name="retour"),
    path("<uuid:pk>/annuler/", views.annuler, name="annuler"),
    path("<uuid:pk>/supprimer/", views.supprimer, name="supprimer"),
    path("<uuid:pk>/pdf/", views.pdf, name="pdf"),
]
