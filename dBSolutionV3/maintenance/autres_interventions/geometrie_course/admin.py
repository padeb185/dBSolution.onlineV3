from django.contrib import admin

from .models import EtapeGeometrieCourse, GeometrieCourse


class EtapeGeometrieCourseInline(admin.StackedInline):
    model = EtapeGeometrieCourse
    extra = 0


@admin.register(GeometrieCourse)
class GeometrieCourseAdmin(admin.ModelAdmin):
    inlines = [EtapeGeometrieCourseInline]
    list_display = ("id", "voiture_exemplaire", "kilometrage_geometrie", "cross_cible", "tech_nom_technicien", "date")
    search_fields = ("voiture_exemplaire__immatriculation", "tech_nom_technicien", "ingenieur")
