from django.contrib import admin
from .models import MoteurVoiture, ToleranceMoteur


@admin.register(MoteurVoiture)
class MoteurVoitureAdmin(admin.ModelAdmin):

    list_display = (
        "code_moteur",
        "motoriste",
        "type_moteur",
        "carburant",
        "cylindree_l",
        "nombre_cylindres",
        "architecture",
        "puissance_ch",
        "boite",
        "numero_moteur",
        "intervalle_km_entretien",
        "created_at",
    )

    list_filter = (
        "type_moteur",
        "carburant",
        "distribution",
        "architecture",
        "boite",
        "created_at",
    )

    search_fields = (
        "code_moteur",
        "motoriste",
    )

    ordering = ("-created_at",)

    filter_horizontal = (
        "voitures_modeles",
        "voitures_exemplaires",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    fieldsets = (
        ("Identification", {
            "fields": (
                "motoriste",
                "code_moteur",
                "type_moteur",
                "carburant",
            )
        }),

        ("Caractéristiques", {
            "fields": (
                "cylindree_l",
                "nombre_cylindres",
                "architecture",
                "puissance_ch",
                "puissance_tr_min",
                "couple_nm",
                "couple_tr_min",
            )
        }),

        ("Technique", {
            "fields": (
                "distribution",
                "boite",
            )
        }),

        ("Huile", {
            "fields": (
                "qualite_huile",
                "quantite_huile_l",
            )
        }),

        ("Suivi moteur", {
            "fields": (
                "numero_moteur",
                "kilometres_chassis",
                "intervalle_km_entretien",
                "remplacement_courroie_km",
                "remplacement_courroie_ans",
            )
        }),

        ("Relations", {
            "fields": (
                "voitures_modeles",
                "voitures_exemplaires",
            )
        }),

        ("Divers", {
            "fields": (
                "remarques",
                "created_at",
                "updated_at",
            )
        }),
    )

@admin.register(ToleranceMoteur)
class ToleranceMoteurAdmin(admin.ModelAdmin):
    list_display = ("motoriste", "code_moteur", "source", "updated_at")
    list_filter = ("motoriste",)
    search_fields = ("motoriste", "code_moteur", "source")


from .models import CoupleSerrage  # noqa: E402


@admin.register(CoupleSerrage)
class CoupleSerrageAdmin(admin.ModelAdmin):
    list_display = ("motoriste", "code_moteur", "organe", "precision", "etape", "couple", "unite", "angle_degres")
    list_filter = ("motoriste", "organe")
    search_fields = ("motoriste", "code_moteur")
