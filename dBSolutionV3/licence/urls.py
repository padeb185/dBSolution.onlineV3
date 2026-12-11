from django.urls import path

from . import views, views_admin

app_name = "licence"

urlpatterns = [
    path("", views.page_licence, name="page"),
    path("payer/", views.payer, name="payer"),
    path("retour/", views.retour, name="retour"),
    path("gerer/", views.gerer, name="gerer"),
    path("mettre-a-jour/", views.mettre_a_jour, name="mettre_a_jour"),
    # Administration de la plateforme (superadministrateurs)
    path("admin/", views_admin.facturation_liste, name="admin_liste"),
    path("admin/tarif/", views_admin.facturation_tarif, name="admin_tarif"),
    path("admin/societe/<int:pk>/", views_admin.facturation_societe, name="admin_societe"),
]
