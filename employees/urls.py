from django.contrib import admin
from django.urls import path
from employees import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.getEmployeesData),
    path('home/', views.getEmployeesData),
    path('emp/<int:pk>/', views.getEmpDetails, name='emp_details'),
]