from django.urls import path
from .views import suggestions_pneus, liste_pneus, ajouter_pneus_simple, pneus_detail_view, modifier_pneus_view, delete_pneus_view, manufacturiers_view

app_name = 'voiture_pneus'

urlpatterns = [

    path('', liste_pneus, name='list'),

    path('manufacturiers/', manufacturiers_view, name='manufacturiers'),

    path('ajouter/', ajouter_pneus_simple, name='ajouter_pneus_simple'),

    # Pneus conseillés (homologation constructeur) + prix approximatif (JSON)
    path('suggestions/', suggestions_pneus, name='suggestions'),

    # DETAIL
    path("<uuid:pneu_id>/", pneus_detail_view, name="pneus_detail"),

    # MODIFIER ✅ (URL différente)
    path("<uuid:pneu_id>/modifier/", modifier_pneus_view, name="modifier_pneus"),

    # LIER
    path("<uuid:pneu_id>/lier_pneus/<uuid:boite_id>/", pneus_detail_view, name='lier_pneus'),

    path("delete_pneus/<uuid:pneus_id>/",delete_pneus_view,name="delete_pneus",),


]