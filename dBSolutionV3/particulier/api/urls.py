from django.urls import include, path
from rest_framework.routers import SimpleRouter

from . import pro, pro_vtc, views

app_name = "api_particulier"

routeur = SimpleRouter()
routeur.register("vehicules", views.VehiculeViewSet, basename="vehicule")
routeur.register("kilometrages", views.ReleveViewSet, basename="kilometrage")
routeur.register("pleins", views.PleinViewSet, basename="plein")
routeur.register("recharges", views.RechargeViewSet, basename="recharge")
routeur.register("entretiens", views.EntretienViewSet, basename="entretien")
routeur.register("maintenances", views.MaintenanceViewSet, basename="maintenance")
routeur.register("pneus", views.PneusViewSet, basename="pneus")
routeur.register("documents", views.DocumentViewSet, basename="document")
routeur.register("rappels", views.RappelViewSet, basename="rappel")
routeur.register("depenses", views.DepenseViewSet, basename="depense")
routeur.register("cartes", views.CarteViewSet, basename="carte_carburant")
routeur.register("locations-dommages", views.DommageLocationViewSet, basename="dommage_location")
routeur.register("locations", views.LocationViewSet, basename="location")
routeur.register("revenus-vtc", views.RevenuVTCViewSet, basename="revenu_vtc")

urlpatterns = [
    path("auth/inscription/", views.InscriptionView.as_view(), name="inscription"),
    path("auth/connexion/", views.ConnexionView.as_view(), name="connexion"),
    path("auth/deconnexion/", views.DeconnexionView.as_view(), name="deconnexion"),
    path("auth/verifier/", views.VerificationView.as_view(), name="verifier"),
    path("auth/migrer/", views.MigrationView.as_view(), name="migrer"),
    path("auth/renouveler/", views.RenouvellementView.as_view(), name="renouveler"),
    path("sessions/", views.SessionsView.as_view(), name="sessions"),
    path("sessions/deconnecter-autres/", views.SessionsView.as_view(), name="sessions_autres"),
    path("sessions/<int:pk>/", views.SessionsView.as_view(), name="session"),
    path("moi/", views.MoiView.as_view(), name="moi"),
    path("moi/mot-de-passe/", views.MotDePasseView.as_view(), name="mot_de_passe"),
    path("moi/email/", views.EmailView.as_view(), name="email"),
    path("tableau-de-bord/", views.TableauDeBordView.as_view(), name="tableau_de_bord"),
    path("vin/", views.VinView.as_view(), name="vin"),
    path("simulateur/", views.SimulateurView.as_view(), name="simulateur"),
    path("catalogue/", views.CatalogueView.as_view(), name="catalogue"),
    path("referentiel/", views.ReferentielView.as_view(), name="referentiel"),
    path("plaques/", views.PlaquesView.as_view(), name="plaques"),
    path("stations/", views.StationsView.as_view(), name="stations"),
    path("lire-ticket/", views.LireTicketView.as_view(), name="lire-ticket"),
    path("carte/", views.CarteView.as_view(), name="carte"),
    path("abonnement/", views.AbonnementView.as_view(), name="abonnement"),
    path("abonnement/achat/", views.AchatView.as_view(), name="abonnement_achat"),
    path("appareils/", views.AppareilsView.as_view(), name="appareils"),
    path("abonnement/notifications/apple/", views.NotificationAppleView.as_view(), name="notification_apple"),
    path("abonnement/notifications/google/", views.NotificationGoogleView.as_view(), name="notification_google"),
    # Espace société : comptes des tenants de dBSolution (véhicules et pleins de la société)
    path("pro/moi/", pro.MoiProView.as_view(), name="pro_moi"),
    path("pro/deconnexion/", pro.DeconnexionProView.as_view(), name="pro_deconnexion"),
    path("pro/vehicules/", pro.VehiculesProView.as_view(), name="pro_vehicules"),
    path("pro/vehicules/<uuid:pk>/", pro.VehiculesProView.as_view(), name="pro_vehicule"),
    path("pro/pleins/", pro.PleinsProView.as_view(), name="pro_pleins"),
    # VTC : courses (relevés) depuis le téléphone ; les rapports restent sur le site
    path("pro/vtc/", pro_vtc.ContexteVtcView.as_view(), name="pro_vtc"),
    path("pro/vtc/courses/", pro_vtc.CoursesVtcView.as_view(), name="pro_vtc_courses"),
    path("", include(routeur.urls)),
]
