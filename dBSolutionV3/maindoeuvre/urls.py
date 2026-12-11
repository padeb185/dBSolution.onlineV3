import maindoeuvre
from . import views
from django.urls import path
from .views import MainDoeuvreListView, main_oeuvre_form_view, modifier_maindoeuvre_view, maindoeuvre_detail_pdf_view, \
    maindoeuvre_detail_view, delete_main_oeuvre_view

urlpatterns = [
    path("", MainDoeuvreListView.as_view(), name="main_oeuvre_list"),
    path("statistiques/", views.statistiques_mecaniciens, name="statistiques_mecaniciens"),
    path("statistiques/<uuid:utilisateur_id>/", views.statistiques_mecanicien, name="statistiques_mecanicien"),
    path("mes-statistiques/", views.mes_statistiques_mecanicien, name="mes_statistiques_mecanicien"),

    path("ajouter/", main_oeuvre_form_view, name="main_oeuvre_form"),

    path(
        "<uuid:main_oeuvre_id>/detail/",
        maindoeuvre_detail_view,
        name="main_oeuvre_detail",
    ),

    path(
        "<uuid:main_oeuvre_id>/modifier/",
        modifier_maindoeuvre_view,
        name="modifier_maindoeuvre",
    ),

    path(
        "<uuid:id>/pdf/",
        maindoeuvre_detail_pdf_view,
        name="main_oeuvre_detail_pdf"
    ),

    path("<uuid:pk>/supprimer/", delete_main_oeuvre_view, name="delete_main_oeuvre"),
    path("multi-mecaniciens.json", views.multi_mecaniciens_json, name="multi_mecaniciens"),

]