from django.urls import path
#from admin_dashboard import views
from admin_dashboard.admin_views import reports_views

urlpatterns = [

    path('reports/', reports_views.reports, name='reports'),
    
   
] 
