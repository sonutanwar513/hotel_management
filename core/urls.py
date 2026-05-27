from django.urls import path
from core import views
urlpatterns = [
    path('',views.home,name='home'),
    path('about/', views.about, name='about'),
    path('rooms/', views.rooms, name='rooms'),
    path('services/', views.services, name='services'),
    path('booking/', views.booking, name='booking'),
    
] 