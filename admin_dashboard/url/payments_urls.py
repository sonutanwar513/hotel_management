from django.urls import path
from admin_dashboard.admin_views.payments_views import payments

urlpatterns = [
    path('<int:id>/', payments, name='payments'),
] 