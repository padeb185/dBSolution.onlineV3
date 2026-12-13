from django.urls import path

from . import views, views_admin, views_configuration, views_contrat, views_pdf

app_name = "licence"

urlpatterns = [
    path("", views.page_licence, name="page"),
    path("payer/", views.payer, name="payer"),
    path("retour/", views.retour, name="retour"),
    path("gerer/", views.gerer, name="gerer"),
    path("mettre-a-jour/", views.mettre_a_jour, name="mettre_a_jour"),
    path("configurer/", views_configuration.configurer, name="configurer"),
    path("recapitulatif/pdf/", views_pdf.recapitulatif_pdf, name="recapitulatif_pdf"),
    path("facture/<int:pk>/pdf/", views_pdf.facture_pdf, name="facture_pdf"),
    # Administration de la plateforme (superadministrateurs)
    path("admin/", views_admin.facturation_liste, name="admin_liste"),
    path("admin/tarif/", views_admin.facturation_tarif, name="admin_tarif"),
    path("admin/stripe/", views_admin.reglages_stripe, name="admin_stripe"),
    path("admin/societe/<int:pk>/recapitulatif/pdf/", views_pdf.admin_recapitulatif_pdf, name="admin_recapitulatif_pdf"),
    path("admin/facture/<int:pk>/pdf/", views_pdf.admin_facture_pdf, name="admin_facture_pdf"),
    path("admin/societe/<int:pk>/", views_admin.facturation_societe, name="admin_societe"),
    # Contrat de fourniture / CGV
    path("contrat/", views_contrat.contrat_client, name="contrat"),
    path("contrat/pdf/", views_contrat.contrat_client_pdf, name="contrat_pdf"),
    path("admin/contrat/", views_contrat.contrats_liste, name="contrat_admin"),
    path("admin/contrat/nouveau/", views_contrat.contrat_modifier, name="contrat_admin_nouveau"),
    path("admin/contrat/<int:pk>/", views_contrat.contrat_voir, name="contrat_admin_voir"),
    path("admin/contrat/<int:pk>/modifier/", views_contrat.contrat_modifier, name="contrat_admin_modifier"),
    path("admin/contrat/<int:pk>/vigueur/", views_contrat.contrat_mettre_en_vigueur, name="contrat_admin_vigueur"),
    path("admin/contrat/<int:pk>/supprimer/", views_contrat.contrat_supprimer, name="contrat_admin_supprimer"),
    path("admin/contrat/<int:pk>/pdf/", views_contrat.contrat_pdf_admin, name="contrat_admin_pdf"),
    path("admin/contrat/acceptation/<int:pk>/pdf/", views_contrat.acceptation_pdf_admin,
         name="contrat_admin_acceptation_pdf"),
]
