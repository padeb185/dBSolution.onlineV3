from django.urls import path
from . import views
from .views import ajouter_exemplaire_all, liste_exemplaires, voiture_exemplaire_detail, \
    moteur_autocomplete, modifier_exemplaire, \
    liste_exemplaires_all, lier_boite_exemplaire, lier_moteur_exemplaire, lier_embrayage_exemplaire, \
    lier_freins, lier_frein_ar, lier_pneus_av, lier_pneus_ar, supprimer_exemplaire_all, \
    remplacer_train_pneus, basculer_monte_pneus, \
    finances_liste, finances_detail, finances_modifier, finances_supprimer, finances_cout_annuel, \
    finances_financement, \
    delier_composant, rapport_voitures

from .vues_couleurs import couleurs_modele_json, couleurs_origine_view

app_name = "voiture_exemplaire"



urlpatterns = [
    path('modele/<uuid:modele_id>/exemplaires/', liste_exemplaires, name='voiture_exemplaire'),
    path('modele/<uuid:modele_id>/ajouter/', ajouter_exemplaire_all, name='ajouter_exemplaire_all'),
    path('exemplaire/<uuid:exemplaire_id>/', voiture_exemplaire_detail, name='voiture_exemplaire_detail'),

    path('exemplaire/<uuid:exemplaire_id>/modifier/', modifier_exemplaire, name='modifier_exemplaire'),
    path('exemplaire/<uuid:exemplaire_id>/temoin-entretien/', views.temoin_entretien, name='temoin_entretien'),

    path('autocomplete-moteur/', moteur_autocomplete, name='moteur_autocomplete'),



    path("modele/<uuid:id_modele>/", liste_exemplaires, name="liste_exemplaires"),

    path('exemplaires/', liste_exemplaires_all, name='liste_exemplaires_all'),
    path('exemplaires/ajouter/', views.ajouter_exemplaire, name='ajouter_exemplaire'),
    path('couleurs-origine/', couleurs_origine_view, name='couleurs_origine'),
    path('couleurs-origine/modele/<uuid:modele_id>/', couleurs_modele_json, name='couleurs_modele_json'),
    path('exemplaires/referentiel-modeles/', views.referentiel_modeles, name='referentiel_modeles'),

    path('exemplaire/<uuid:exemplaire_id>/catalogue/<str:type_composant>/', views.catalogue_composants, name='catalogue_composants'),
    path('exemplaire/<uuid:exemplaire_id>/lier-boite/',lier_boite_exemplaire,name='lier_boite_exemplaire'),

    path('exemplaire/<uuid:exemplaire_id>/lier-moteur/',lier_moteur_exemplaire,name='lier_moteur_exemplaire'),

    path('exemplaire/<uuid:exemplaire_id>/lier-embrayage/', lier_embrayage_exemplaire, name='lier_embrayage_exemplaire'),
    path('exemplaire/<uuid:exemplaire_id>/delier/<str:type_composant>/<uuid:composant_id>/', delier_composant, name='delier_composant'),

    path('exemplaire/<uuid:exemplaire_id>/lier-frein/', lier_freins, name='lier_frein'),

    path('exemplaire/<uuid:exemplaire_id>/lier-frein_ar/', lier_frein_ar, name='lier_frein_ar'),

    path("exemplaire/<uuid:exemplaire_id>/lier-pneus-av/", lier_pneus_av, name="lier_pneus_av"),

    path("exemplaire/<uuid:exemplaire_id>/lier-pneus-ar/", lier_pneus_ar, name="lier_pneus_ar"),

    path("exemplaire/<uuid:exemplaire_id>/pneus/remplacer/<str:position>/", remplacer_train_pneus, name="remplacer_train_pneus"),

    path("exemplaire/<uuid:exemplaire_id>/pneus/basculer-monte/", basculer_monte_pneus, name="basculer_monte_pneus"),

    path("exemplaire/<uuid:exemplaire_id>/supprimer/",supprimer_exemplaire_all,name="supprimer_exemplaire_all"),


    # Données financières (Direction)
    path("finances/", finances_liste, name="finances_liste"),
    path("finances/cout-km/", views.cout_km_flotte_view, name="cout_km_flotte"),
    path("finances/<uuid:exemplaire_id>/cout-km/", views.cout_km_vehicule_view, name="cout_km_vehicule"),
    path("finances/cout-km/pdf/", views.cout_km_flotte_pdf, name="cout_km_flotte_pdf"),
    path("finances/<uuid:exemplaire_id>/cout-km/pdf/", views.cout_km_vehicule_pdf, name="cout_km_vehicule_pdf"),
    path("finances/rappels-entretien/", views.rappels_entretien_flotte_view, name="rappels_entretien_flotte"),
    path("finances/<uuid:exemplaire_id>/prevision-entretien/", views.prevision_entretien_view,
         name="prevision_entretien"),
    path("finances/<uuid:exemplaire_id>/", finances_detail, name="finances_detail"),
    path("finances/<uuid:exemplaire_id>/modifier/", finances_modifier, name="finances_modifier"),
    path("finances/<uuid:exemplaire_id>/supprimer/", finances_supprimer, name="finances_supprimer"),
    path("finances/<uuid:exemplaire_id>/cout-annuel/", finances_cout_annuel, name="finances_cout_annuel"),
    path("finances/<uuid:exemplaire_id>/financement/", finances_financement, name="finances_financement"),

    # Rapport des voitures (Direction) : statistiques et camemberts 3D
    path("rapport/", rapport_voitures, name="rapport_voitures"),
]
