from django.urls import path

from . import views

app_name = "licence"

urlpatterns = [
    path("", views.page_licence, name="page"),
    path("payer/", views.payer, name="payer"),
    path("retour/", views.retour, name="retour"),
    path("gerer/", views.gerer, name="gerer"),
    path("mettre-a-jour/", views.mettre_a_jour, name="mettre_a_jour"),
]
