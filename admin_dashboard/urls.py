from django.urls import path, include
from . import views

urlpatterns = [

    path('dashboard/', views.dashboard, name='admin.dashboard'),

    # room urls
    path('rooms/', include('admin_dashboard.url.rooms_urls')),

    # booking
    path('booking/', include('admin_dashboard.url.booking_urls')),


    # customers
    path('customer/', include('admin_dashboard.url.customer_urls')),

   
    #staff
    path('staff/', include('admin_dashboard.url.staff_urls')),

    #payments
    path('payments/', include('admin_dashboard.url.payments_urls')),

    #services
    path('services/', include('admin_dashboard.url.services_urls')),


     #reports
    path('reports/', include('admin_dashboard.url.reports_urls')),




    
   
]