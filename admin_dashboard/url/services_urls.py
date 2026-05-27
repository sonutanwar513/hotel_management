from django.urls import path
from admin_dashboard.admin_views import services_views

urlpatterns = [
    path('service-management/', services_views.service_management, name='service_management'),
]