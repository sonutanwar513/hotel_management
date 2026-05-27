from django.urls import path
#from admin_dashboard import views
from admin_dashboard.admin_views import room_views

urlpatterns = [

    path('room_type/', room_views.room_type, name='room_type'),
    path('room_type-store/', room_views.room_type_store, name='room_type.store'),

    path('add_room/', room_views.add_room, name='add_room'),
  
    path('room_availability/', room_views.room_availability, name='room_availability'),

    # room type edit button
    path('room-type/edit/<int:id>/', room_views.edit_button, name='edit_button'),


   # room type delete button
    path('room-type/delete/<int:id>/', room_views.delete_button, name='delete_button'),


      # add Room Edit button
    path('add_room/edit/<int:id>/', room_views.addroom_edit_button, name='addroom_edit_button'),

    # add Room Delete button
    path('add_room/delete/<int:id>/', room_views.addroom_delete_button, name='addroom_delete_button'),



]