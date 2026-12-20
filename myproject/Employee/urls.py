from django.urls import path
from . import views

urlpatterns = [
    path('employees/', views.employee_list, name='employee_list'),

    path('employees/details/<int:id>/', views.employee_details, name='employee_details'),
]