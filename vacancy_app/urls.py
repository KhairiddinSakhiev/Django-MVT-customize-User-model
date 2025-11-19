from django.urls import path
from .views import *

urlpatterns = [
    path("", vacancy_list_view, name="vacancy_list"),
    path("<int:pk>", vacancy_detail_view, name="vacancy_detail"),
    path("<int:pk>/edit", vacancy_update_view, name="vacancy_update"),
    path("<int:pk>/delete", vacancy_delete_view, name="vacancy_delete"),
    path("create/<int:vacancy_id>",application_create_view, name='application_create')
] 
