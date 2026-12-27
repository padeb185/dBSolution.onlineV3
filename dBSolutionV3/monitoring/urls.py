from django.urls import path

from . import views, views_alertes

app_name = "monitoring"

urlpatterns = [
    path("", views.tableau, name="tableau"),
    path("tenant/<int:pk>/", views.tenant, name="tenant"),
    path("api/", views.api, name="api"),
    # Alertes du référentiel (créations des tenants) – administrateurs de la plateforme uniquement
    path("alertes/", views_alertes.liste, name="alertes"),
    path("alertes/marquer/", views_alertes.marquer, name="alertes_marquer"),
]
