from django.urls import path
#from admin_dashboard import views
from admin_dashboard.admin_views import booking_views

urlpatterns = [

    path('new_booking/', booking_views.new_booking, name='new_booking'),
    path('delete-booking/<int:id>/', booking_views.delete_booking, name='delete_booking'),
    path('manage_booking/', booking_views.manage_booking, name='manage_booking'),
    path('confirmed_booking/', booking_views.confirmed_booking, name='confirmed_booking'),
    path('confirmed_delete/<int:id>/', booking_views.confirmed_delete, name='confirmed_delete'),
    path('confirmed_booking/<int:id>/', booking_views.confirmed_booking_action, name='confirmed_booking_action'),
    path('cancelled_booking/', booking_views.cancelled_booking, name='cancelled_booking'),
    path('checkout_list/', booking_views.checkout_list, name='checkout_list'),
    path('checkout_delete/<int:id>/', booking_views.checkout_delete, name='checkout_delete'),
   
] 
