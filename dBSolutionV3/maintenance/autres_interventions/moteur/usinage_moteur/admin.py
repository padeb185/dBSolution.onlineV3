from django.contrib import admin

from .models import OperationUsinage, UsinageMoteur


class OperationUsinageInline(admin.TabularInline):
    model = OperationUsinage
    extra = 0


@admin.register(UsinageMoteur)
class UsinageMoteurAdmin(admin.ModelAdmin):
    list_display = ("id", "voiture_exemplaire", "kilometrage_usinage", "motif", "atelier_usinage", "tech_nom_technicien", "date")
    list_filter = ("motif",)
    search_fields = ("voiture_exemplaire__immatriculation", "tech_nom_technicien", "atelier_usinage")
    inlines = [OperationUsinageInline]
