from django.urls import path

from . import views

app_name = "vtc"

urlpatterns = [
    path("", views.accueil, name="accueil"),
    path("exploitant/", views.exploitant, name="exploitant"),
    path("chauffeurs/", views.chauffeurs, name="chauffeurs"),
    path("chauffeurs/ajouter/", views.chauffeur_form, name="chauffeur_ajouter"),
    path("chauffeurs/<uuid:pk>/", views.chauffeur_detail, name="chauffeur"),
    path("chauffeurs/<uuid:pk>/modifier/", views.chauffeur_form, name="chauffeur_modifier"),
    path("chauffeurs/<uuid:pk>/supprimer/", views.chauffeur_supprimer, name="chauffeur_supprimer"),
    path("vehicules/", views.vehicules, name="vehicules"),
    path("vehicules/ajouter/", views.vehicule_form, name="vehicule_ajouter"),
    path("vehicules/<uuid:pk>/", views.vehicule_detail, name="vehicule"),
    path("vehicules/<uuid:pk>/modifier/", views.vehicule_form, name="vehicule_modifier"),
    path("vehicules/<uuid:pk>/supprimer/", views.vehicule_supprimer, name="vehicule_supprimer"),
    path("documents/", views.documents, name="documents"),
    path("documents/ajouter/", views.document_form, name="document_ajouter"),
    path("documents/<uuid:pk>/modifier/", views.document_form, name="document_modifier"),
    path("documents/<uuid:pk>/supprimer/", views.document_supprimer, name="document_supprimer"),
    path("documents/<uuid:pk>/fichier/", views.document_fichier, name="document_fichier"),
    path("plateformes/", views.plateformes, name="plateformes"),
    path("plateformes/courantes/", views.plateformes_courantes, name="plateformes_courantes"),
    path("plateformes/<int:pk>/", views.plateformes, name="plateforme_modifier"),
    path("plateformes/<int:pk>/supprimer/", views.plateforme_supprimer, name="plateforme_supprimer"),
    path("courses/", views.releves, name="releves"),
    path("courses/ajouter/", views.releve_form, name="releve_ajouter"),
    path("courses/<uuid:pk>/modifier/", views.releve_form, name="releve_modifier"),
    path("courses/<uuid:pk>/supprimer/", views.releve_supprimer, name="releve_supprimer"),
    path("rapport/", views.rapport, name="rapport"),
    path("rapport/pdf/", views.rapport_pdf, name="rapport_pdf"),
    path("statistiques/", views.statistiques_vtc, name="statistiques"),
    path("simulateur/", views.simulateur, name="simulateur"),
    path("statistiques/pdf/", views.statistiques_pdf, name="statistiques_pdf"),
    path("mon-espace/", views.mon_espace, name="mon_espace"),
]
