from django.contrib import admin
from django.utils.translation import gettext_lazy as _

from .etat import etat_societe
from .models import FactureLicence, LicenceSociete, RappelLicence, TarifLicence
from .prix import prix_societe


@admin.register(TarifLicence)
class TarifLicenceAdmin(admin.ModelAdmin):
    list_display = ("__str__", "prix_base_mensuel", "prix_utilisateur_mensuel", "prix_module_mensuel",
                    "remise_annuelle", "jours_grace", "modifie_le")


class FactureInline(admin.TabularInline):
    model = FactureLicence
    extra = 0
    can_delete = False
    fields = ("numero", "date", "periode_debut", "periode_fin", "montant_ht", "montant_tva", "montant_ttc",
              "statut", "lien_pdf")
    readonly_fields = fields


class RappelInline(admin.TabularInline):
    model = RappelLicence
    extra = 0
    can_delete = False
    fields = ("type", "echeance", "envoye_le", "destinataires")
    readonly_fields = fields


@admin.register(LicenceSociete)
class LicenceSocieteAdmin(admin.ModelAdmin):
    list_display = ("societe", "facturation_active", "periode", "fin_affichee", "etat_affiche", "statut_paiement",
                    "renouvellement_auto", "prix_mensuel")
    list_filter = ("facturation_active", "periode", "statut_paiement", "renouvellement_auto")
    search_fields = ("societe__nom", "societe__schema_name", "stripe_client", "stripe_abonnement")
    readonly_fields = ("stripe_client", "stripe_abonnement", "lecture_seule_depuis", "cree_le", "modifie_le")
    inlines = (FactureInline, RappelInline)
    actions = ("activer_facturation", "desactiver_facturation")

    @admin.display(description=_("Payée jusqu'au"))
    def fin_affichee(self, obj):
        return obj.fin()

    @admin.display(description=_("État"))
    def etat_affiche(self, obj):
        return etat_societe(obj.societe).code

    @admin.display(description=_("Prix mensuel HT"))
    def prix_mensuel(self, obj):
        d = prix_societe(obj.societe)
        return f"{d['mensuel']} {d['devise']}"

    @admin.action(description=_("Activer la facturation"))
    def activer_facturation(self, request, queryset):
        queryset.update(facturation_active=True)

    @admin.action(description=_("Désactiver la facturation (aucune limite)"))
    def desactiver_facturation(self, request, queryset):
        queryset.update(facturation_active=False)


@admin.register(FactureLicence)
class FactureLicenceAdmin(admin.ModelAdmin):
    list_display = ("numero", "licence", "date", "montant_ht", "montant_tva", "montant_ttc", "statut")
    list_filter = ("statut",)
    search_fields = ("numero", "licence__societe__nom")
    readonly_fields = [f.name for f in FactureLicence._meta.fields]


from .models import AcceptationContrat, ContratFourniture  # noqa: E402


@admin.register(ContratFourniture)
class ContratFournitureAdmin(admin.ModelAdmin):
    list_display = ("version", "titre", "date_vigueur", "en_vigueur_flag", "modifie_le")


@admin.register(AcceptationContrat)
class AcceptationContratAdmin(admin.ModelAdmin):
    list_display = ("societe", "contrat", "date", "utilisateur_nom", "adresse_ip")
    readonly_fields = [f.name for f in AcceptationContrat._meta.fields]

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False
