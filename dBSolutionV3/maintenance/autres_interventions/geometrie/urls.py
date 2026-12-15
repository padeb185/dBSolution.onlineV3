# maintenance/check_up/urls.py
from django.urls import path

from .models import GeometrieVoiture
from .views import geometrie_detail_view, \
    geometrie_modifier_view, geometrie_check_view, GeometrieListView, geometrie_detail_pdf_view, \
    delete_geometrie_view
from .vues_specs import geometrie_specs_view, reglages_origine_detail_view, reglages_origine_liste_view

app_name = "geometrie"

urlpatterns = [

    path('geometrie/<uuid:exemplaire_id>/liste/', GeometrieListView.as_view(),name='geometrie_list'),

    path('geometrie/<uuid:exemplaire_id>/', geometrie_check_view, name='geometrie_check'),
    path('geometrie/<uuid:exemplaire_id>/specs/', geometrie_specs_view, name='geometrie_specs'),
    path('geometrie/reglages-origine/', reglages_origine_liste_view, name='reglages_origine_liste'),
    path('geometrie/reglages-origine/<int:index>/', reglages_origine_detail_view, name='reglages_origine_detail'),


    path('geometrie/<int:geometrie_id>/modifier/', geometrie_modifier_view, name='geometrie_modifier'),


    path('geometrie/<int:geometrie_id>/detail/', geometrie_detail_view, name='geometrie_detail'),

    path("<int:pk>/detail/", geometrie_detail_pdf_view, name="geometrie_detail_pdf"),

    path("geometrie/<int:geometrie_id>/delete/", delete_geometrie_view, name="delete_geometrie"),
]




