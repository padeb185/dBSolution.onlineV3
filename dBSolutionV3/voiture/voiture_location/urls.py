from django.urls import path

from . import views, views_caution as vc, views_documents as vd, views_reversements as vr, views_trackday as vt

app_name = "voiture_location"

urlpatterns = [
    path("", views.location_liste, name="location_liste"),
    path("ajouter/", views.location_ajouter, name="location_ajouter"),
    path("ventes/", views.ventes_detail, name="ventes_detail"),
    path("statistiques/", views.statistiques_ventes, name="statistiques_ventes"),
    path("mes-statistiques/", views.mes_statistiques, name="mes_statistiques"),
    path("objectifs/", views.objectifs_ventes, name="objectifs_ventes"),
    path("disponibilite/", views.location_disponibilite, name="location_disponibilite"),
    path("reversements/", vr.reversements_liste, name="reversements_liste"),
    path("trackdays/", vt.trackday_liste, name="trackday_liste"),
    path("trackdays/ajouter/", vt.trackday_ajouter, name="trackday_ajouter"),
    path("trackdays/statistiques/", vt.trackday_statistiques, name="trackday_statistiques"),
    path("trackdays/statistiques/pdf/", vt.trackday_statistiques_pdf, name="trackday_statistiques_pdf"),
    path("trackdays/<uuid:pk>/", vt.trackday_detail, name="trackday_detail"),
    path("trackdays/<uuid:pk>/affichage/", vt.trackday_affichage, name="trackday_affichage"),
    path("trackdays/<uuid:pk>/pit-lane/", vt.trackday_pit_lane, name="trackday_pit_lane"),
    path("trackdays/<uuid:pk>/modifier/", vt.trackday_modifier, name="trackday_modifier"),
    path("trackdays/<uuid:pk>/supprimer/", vt.trackday_supprimer, name="trackday_supprimer"),
    path("plans-tarifaires/", views.plans_tarifaires_liste, name="plans_tarifaires_liste"),
    path("plans-tarifaires/ajouter/", views.plan_tarifaire_ajouter, name="plan_tarifaire_ajouter"),
    path("plans-tarifaires/trouver/", views.plan_tarifaire_trouver, name="plan_tarifaire_trouver"),
    path("plans-tarifaires/<uuid:pk>/modifier/", views.plan_tarifaire_modifier, name="plan_tarifaire_modifier"),
    path("plans-tarifaires/<uuid:pk>/supprimer/", views.plan_tarifaire_supprimer, name="plan_tarifaire_supprimer"),
    path("interdictions/", views.interdictions_liste, name="interdictions_liste"),
    path("interdictions/ajouter/", views.interdiction_ajouter, name="interdiction_ajouter"),
    path("interdictions/<uuid:pk>/modifier/", views.interdiction_modifier, name="interdiction_modifier"),
    path("interdictions/<uuid:pk>/supprimer/", views.interdiction_supprimer, name="interdiction_supprimer"),
    path("<uuid:location_id>/facturer/", views.location_facturer, name="location_facturer"),
    path("<uuid:location_id>/facturer-km-supplementaires/", views.location_facturer_km_supplementaires,
         name="location_facturer_km_supplementaires"),
    path("<uuid:location_id>/", views.location_detail, name="location_detail"),
    path("<uuid:location_id>/pdf/", views.location_pdf, name="location_pdf"),
    path("<uuid:location_id>/pdf/<str:document>/", vd.location_document_pdf, name="location_document_pdf"),
    path("<uuid:location_id>/caution/", vc.location_caution, name="location_caution"),
    path("<uuid:location_id>/reversements/", vr.location_reversements, name="location_reversements"),
    path("<uuid:location_id>/modifier/", views.location_modifier, name="location_modifier"),
    path("<uuid:location_id>/supprimer/", views.location_supprimer, name="location_supprimer"),
]
