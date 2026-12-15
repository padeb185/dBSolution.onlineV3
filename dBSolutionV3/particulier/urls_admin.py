from django.urls import path

from . import admin_web

app_name = "particulier_admin"

urlpatterns = [
    path("", admin_web.tableau, name="tableau"),
    path("comptes/<uuid:pk>/", admin_web.compte, name="compte"),
    path("comptes/<uuid:pk>/activer/", admin_web.compte_activer, name="compte_activer"),
    path("comptes/<uuid:pk>/formule/", admin_web.compte_formule, name="compte_formule"),
    path("comptes/<uuid:pk>/supprimer/", admin_web.compte_supprimer, name="compte_supprimer"),
    path("statistiques/", admin_web.statistiques, name="statistiques"),
    path("monitoring/", admin_web.monitoring, name="monitoring"),
    path("monitoring/api/", admin_web.monitoring_api, name="monitoring_api"),
    path("abonnements/", admin_web.abonnements_monitoring, name="abonnements"),
    path("tarifs/", admin_web.tarifs, name="tarifs"),
    path("facturation/", admin_web.facturation, name="facturation"),
    path("facturation/versement/", admin_web.facturation_versement, name="facturation_versement"),
    path("facturation/versement/<int:pk>/supprimer/", admin_web.facturation_versement_supprimer,
         name="facturation_versement_supprimer"),
    path("facturation/reglages/", admin_web.facturation_reglages, name="facturation_reglages"),
    path("abonnements/email-test/", admin_web.abonnements_email_test, name="abonnements_email_test"),
    path("abonnements/lancer/", admin_web.abonnements_lancer, name="abonnements_lancer"),
    path("fichiers/<str:modele>/<str:pk>/<str:champ>/", admin_web.fichier, name="fichier"),
]
