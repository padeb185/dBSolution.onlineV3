from django.contrib import admin

from .models import DommageLocation, Location, LocationBox, LocationOption


class LocationOptionInline(admin.TabularInline):
    model = LocationOption
    extra = 0


class LocationBoxInline(admin.TabularInline):
    model = LocationBox
    extra = 0


class DommageLocationInline(admin.TabularInline):
    model = DommageLocation
    extra = 0
    fields = ("date_constat", "categorie", "description", "montant_pieces", "montant_main_oeuvre", "reference_devis", "photo")


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    inlines = [LocationBoxInline, LocationOptionInline, DommageLocationInline]
    list_display = ("voiture_exemplaire", "type_location", "lieu", "date_debut", "kilometrage", "prix")
    list_filter = ("type_location", "circuit")
    search_fields = ("voiture_exemplaire__immatriculation", "route")


from .models import ObjectifVente  # noqa: E402


@admin.register(ObjectifVente)
class ObjectifVenteAdmin(admin.ModelAdmin):
    list_display = ("vendeur", "annee", "mois", "montant_htva", "nombre_ventes")
    list_filter = ("annee", "vendeur")


from .models import InterdictionLocation  # noqa: E402


@admin.register(InterdictionLocation)
class InterdictionLocationAdmin(admin.ModelAdmin):
    list_display = ("motif", "voiture_exemplaire", "date_debut", "date_fin", "heure_debut", "heure_fin", "jours_semaine", "actif")
    list_filter = ("motif", "actif")


from .models import Trackday, TrackdayCout  # noqa: E402


class TrackdayCoutInline(admin.TabularInline):
    model = TrackdayCout
    extra = 0


@admin.register(Trackday)
class TrackdayAdmin(admin.ModelAdmin):
    inlines = [TrackdayCoutInline]
    list_display = ("date_debut", "circuit", "nom", "nombre_box", "societe")
    list_filter = ("circuit",)
