from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('management/login/', views.login, name='admin_login'),
    path('management/login/submit/', views.admin_login, name='admin_login_post'),

    path('login/', views.user_login, name='login'),
    path('register/', views.register, name='register'),
    path('logout/', views.logout, name='logout'),
    path('admin_logout/', views.admin_logout, name='admin_logout'),


]