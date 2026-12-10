# maintenance/check_up/urls.py
from django.urls import path
from .views import CourroieDistributionListView, courroie_form_view, modifier_courroie_view, courroie_detail_view, \
    courroie_detail_pdf_view, delete_courroie_view, estimation_courroie_view

app_name = "courroie"


urlpatterns = [

    path('courroie/estimation/', estimation_courroie_view, name='estimation_courroie'),

    path('courroie/<uuid:exemplaire_id>/liste/', CourroieDistributionListView.as_view(),name='courroie_list'),

    path('courroie/<uuid:exemplaire_id>/', courroie_form_view, name='courroie_form'),


    path('courroie/<int:courroie_id>/modifier/', modifier_courroie_view, name='modifier_courroie'),


    path('courroie/<int:courroie_id>/detail/', courroie_detail_view, name='courroie_detail'),

    path("<int:pk>/detail/", courroie_detail_pdf_view, name="courroie_detail_pdf"),

    path("courroie/<int:courroie_id>/delete/", delete_courroie_view, name="delete_courroie"),

]

