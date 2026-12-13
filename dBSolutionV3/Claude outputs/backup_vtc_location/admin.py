"""
Administration Django du module VTC : toutes les données (exploitant, chauffeurs, véhicules, plateformes,
documents, relevés de courses) avec recherche, filtres, documents et relevés en ligne, actions.
Les données affichées sont celles du schéma du tenant (/tenant/<schéma>/<langue>/admin/).
"""
from django.contrib import admin, messages
from django.utils import timezone
from django.utils.html import format_html
from django.utils.translation import gettext_lazy as _

from .models import ChauffeurVTC, DocumentVTC, ExploitantVTC, PlateformeVTC, ReleveVTC, VehiculeVTC


class EtatDocumentFilter(admin.SimpleListFilter):
    title = _("échéance")
    parameter_name = "echeance"

    def lookups(self, request, model_admin):
        return [("expire", _("Expirés")), ("bientot", _("À renouveler (60 jours)")),
                ("valide", _("Valides")), ("sans_date", _("Sans échéance"))]

    def queryset(self, request, queryset):
        v = self.value()
        if not v:
            return queryset
        aujourdhui = timezone.localdate()
        limite = aujourdhui + timezone.timedelta(days=DocumentVTC.JOURS_ALERTE)
        if v == "expire":
            return queryset.filter(date_expiration__lt=aujourdhui)
        if v == "bientot":
            return queryset.filter(date_expiration__gte=aujourdhui, date_expiration__lte=limite)
        if v == "valide":
            return queryset.filter(date_expiration__gt=limite)
        return queryset.filter(date_expiration__isnull=True)


def _etat_html(doc):
    couleurs = {"expire": "#b91c1c", "bientot": "#c2410c", "valide": "#15803d", "sans_date": "#6b7280"}
    libelles = {"expire": _("Expiré"), "bientot": _("À renouveler"), "valide": _("Valide"), "sans_date": _("Sans échéance")}
    e = doc.etat()
    return format_html('<b style="color:{}">{}</b>', couleurs[e], libelles[e])


class DocumentInline(admin.TabularInline):
    model = DocumentVTC
    extra = 0
    fields = ("type_document", "libelle", "numero", "autorite", "date_delivrance", "date_expiration", "fichier")
    show_change_link = True


class DocumentChauffeurInline(DocumentInline):
    fk_name = "chauffeur"
    verbose_name_plural = _("Documents du chauffeur")


class DocumentVehiculeInline(DocumentInline):
    fk_name = "vehicule"
    verbose_name_plural = _("Documents du véhicule")


class ReleveInline(admin.TabularInline):
    model = ReleveVTC
    extra = 0
    fields = ("date_debut", "date_fin", "plateforme", "vehicule", "nb_courses", "montant_brut", "commission",
              "pourboires", "net", "redevance", "revenu_societe")
    readonly_fields = ("net", "revenu_societe")
    show_change_link = True
    ordering = ("-date_debut",)


@admin.register(ExploitantVTC)
class ExploitantVTCAdmin(admin.ModelAdmin):
    list_display = ("societe", "numero_registre", "autorite", "date_inscription", "date_expiration")
    search_fields = ("societe__nom", "numero_registre", "autorite")


@admin.register(ChauffeurVTC)
class ChauffeurVTCAdmin(admin.ModelAdmin):
    list_display = ("__str__", "telephone", "email", "remuneration", "taux_redevance", "montant_redevance",
                    "vehicule_habituel", "utilisateur", "actif")
    list_filter = ("actif", "remuneration", "societe")
    search_fields = ("nom", "prenom", "telephone", "email", "utilisateur__email")
    list_editable = ("actif",)
    autocomplete_fields = ("vehicule_habituel",)
    raw_id_fields = ("utilisateur",)
    inlines = [DocumentChauffeurInline, ReleveInline]
    actions = ["activer", "desactiver"]
    fieldsets = (
        (None, {"fields": ("societe", "nom", "prenom", "telephone", "email", "utilisateur", "actif")}),
        (_("Activité"), {"fields": ("date_entree", "date_sortie", "vehicule_habituel")}),
        (_("Rémunération / redevance"), {"fields": ("remuneration", "taux_redevance", "montant_redevance",
                                                     "periodicite_redevance")}),
        (_("Remarques"), {"fields": ("remarques",)}),
    )

    @admin.action(description=_("Activer les chauffeurs sélectionnés"))
    def activer(self, request, queryset):
        queryset.update(actif=True)

    @admin.action(description=_("Désactiver les chauffeurs sélectionnés"))
    def desactiver(self, request, queryset):
        queryset.update(actif=False)


@admin.register(VehiculeVTC)
class VehiculeVTCAdmin(admin.ModelAdmin):
    list_display = ("__str__", "numero_licence", "date_debut", "date_fin", "actif")
    list_filter = ("actif", "societe")
    search_fields = ("voiture_exemplaire__immatriculation", "numero_licence",
                     "voiture_exemplaire__voiture_modele__nom_modele")
    list_editable = ("actif",)
    raw_id_fields = ("voiture_exemplaire",)
    inlines = [DocumentVehiculeInline]


@admin.register(PlateformeVTC)
class PlateformeVTCAdmin(admin.ModelAdmin):
    list_display = ("nom", "type_plateforme", "taux_commission", "actif")
    list_filter = ("type_plateforme", "actif")
    search_fields = ("nom",)
    list_editable = ("taux_commission", "actif")


@admin.register(DocumentVTC)
class DocumentVTCAdmin(admin.ModelAdmin):
    list_display = ("nom_type", "cible", "titulaire", "numero", "date_expiration", "etat_document")
    list_filter = (EtatDocumentFilter, "cible", "type_document")
    search_fields = ("numero", "libelle", "autorite", "chauffeur__nom", "chauffeur__prenom",
                     "vehicule__voiture_exemplaire__immatriculation")
    raw_id_fields = ("chauffeur", "vehicule")
    date_hierarchy = "date_expiration"

    @admin.display(description=_("État"))
    def etat_document(self, obj):
        return _etat_html(obj)


@admin.register(ReleveVTC)
class ReleveVTCAdmin(admin.ModelAdmin):
    list_display = ("date_debut", "date_fin", "chauffeur", "plateforme", "vehicule", "nb_courses", "montant_brut",
                    "commission", "pourboires", "net", "redevance", "revenu_societe")
    list_filter = ("plateforme", "chauffeur", "date_debut")
    search_fields = ("chauffeur__nom", "chauffeur__prenom", "reference", "vehicule__voiture_exemplaire__immatriculation")
    readonly_fields = ("net", "revenu_societe")
    raw_id_fields = ("chauffeur", "vehicule")
    date_hierarchy = "date_debut"
    actions = ["recalculer"]

    @admin.action(description=_("Recalculer le net, la redevance (%) et le revenu de la société"))
    def recalculer(self, request, queryset):
        n = 0
        for r in queryset.select_related("chauffeur"):
            if r.chauffeur.remuneration == ChauffeurVTC.Remuneration.REDEVANCE_POURCENT:
                r.redevance = None
            r.save()
            n += 1
        self.message_user(request, _("%(n)s relevé(s) recalculé(s).") % {"n": n}, messages.SUCCESS)
