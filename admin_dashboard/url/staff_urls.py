from django.urls import path
#from admin_dashboard import views
from admin_dashboard.admin_views import staff_views

urlpatterns = [

    path('add_staff/', staff_views.add_staff, name='add_staff'),
    path('delete_staff/<int:id>/', staff_views.delete_staff, name='delete_staff'),
    path('staff_list/', staff_views.staff_list, name='staff_list'),
    path('staff_roles/', staff_views.staff_roles, name='staff_roles'),
    path('staff/<str:role>/', staff_views.staff_by_role, name='staff_by_role'),
    path('staff_attendance/', staff_views.staff_attendance, name='staff_attendance'),
    path('delete-attendance/<int:id>/', staff_views.delete_attendance, name='delete_attendance'),
    path('staff_reports/', staff_views.staff_reports, name='staff_reports'),
    path('generate_salary/', staff_views.generate_salary, name='generate_salary'),
    path('delete_salary/<int:id>/', staff_views.delete_salary, name='delete_salary')

]

