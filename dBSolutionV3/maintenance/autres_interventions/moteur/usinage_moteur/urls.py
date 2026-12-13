from django.urls import path

from .views import (
    UsinageMoteurListView, delete_usinage_view, modifier_usinage_view, usinage_detail_pdf_view,
    usinage_detail_view, usinage_form_view,
)

app_name = "usinage_moteur"

urlpatterns = [
    path("usinage/<uuid:exemplaire_id>/liste/", UsinageMoteurListView.as_view(), name="usinage_list"),
    path("usinage/<uuid:exemplaire_id>/", usinage_form_view, name="usinage_form"),
    path("usinage/<int:usinage_id>/modifier/", modifier_usinage_view, name="modifier_usinage"),
    path("usinage/<int:usinage_id>/detail/", usinage_detail_view, name="usinage_detail"),
    path("<int:pk>/detail/", usinage_detail_pdf_view, name="usinage_detail_pdf"),
    path("usinage/<int:usinage_id>/delete/", delete_usinage_view, name="delete_usinage"),
]
