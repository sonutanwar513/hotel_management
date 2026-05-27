from django.urls import path
#from admin_dashboard import views
from admin_dashboard.admin_views import customer_views

urlpatterns = [

    path('add_customer/', customer_views.add_customer, name='add_customer'),
    path('customer_list/', customer_views.customer_list, name='customer_list'),
    path('customer_history/', customer_views.customer_history, name='customer_history'),
    path('customer_feedback/', customer_views.customer_feedback, name='customer_feedback'),        
] 