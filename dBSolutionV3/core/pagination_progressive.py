"""
Chargement progressif des listes volumineuses.

Toutes les ListView sont paginées (LISTE_TAILLE_PAGE, 100 lignes par défaut) :
la page 1 s'affiche tout de suite, puis base.html charge les pages 2, 3, … en arrière-plan
et ajoute leurs lignes au tableau (DataTables), voir « pagination-progressive » dans base.html.

- Une vue peut s'en passer : chargement_progressif = False (ou paginate_by explicite).
- ?tout=1 ou ?export=… dans l'URL : pas de pagination (liste complète, exports).
- Un queryset non trié est trié par clé primaire décroissante, pour que les pages
  successives ne se recouvrent pas.
"""
from django.conf import settings
from django.views.generic import ListView

TAILLE_DEFAUT = 100


def installer():
    if getattr(ListView, "_pagination_progressive", False):
        return
    origine_paginate_by = ListView.get_paginate_by
    origine_paginate_queryset = ListView.paginate_queryset

    def get_paginate_by(self, queryset):
        valeur = origine_paginate_by(self, queryset)
        if valeur:
            return valeur
        if not getattr(self, "chargement_progressif", True):
            return None
        get = getattr(getattr(self, "request", None), "GET", {})
        if get.get("tout") or get.get("export") or get.get("format"):
            return None
        return getattr(settings, "LISTE_TAILLE_PAGE", TAILLE_DEFAUT)

    def paginate_queryset(self, queryset, page_size):
        ordered = getattr(queryset, "ordered", True)
        if not ordered and hasattr(queryset, "order_by"):
            queryset = queryset.order_by("-pk")
        return origine_paginate_queryset(self, queryset, page_size)

    ListView.get_paginate_by = get_paginate_by
    ListView.paginate_queryset = paginate_queryset
    ListView._pagination_progressive = True
