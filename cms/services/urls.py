from django.urls import path
from .views import service_create, service_delete, service_edit, services_page

urlpatterns = [
    path('', services_page, name='services'),
    path('create/', service_create, name='service_create'),
    path('<int:id>/edit/', service_edit, name='service_edit'),
    path('<int:id>/delete/', service_delete, name='service_delete'),
    path('<int:id>/', services_page, name='service_detail'),
]
