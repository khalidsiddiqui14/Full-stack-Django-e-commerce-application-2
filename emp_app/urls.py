from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('employees/', views.all_emp, name='all_emp'),
    path('employees/add/', views.add_emp, name='add_emp'),
    path('employees/update/<int:emp_id>/', views.update_emp, name='update_emp'),
    path('employees/remove/', views.remove_emp, name='remove_emp'),
    path('employees/remove/<int:emp_id>/', views.remove_emp, name='remove_emp_id'),
    path('employees/filter/', views.filter_emp, name='filter_emp'),
]
