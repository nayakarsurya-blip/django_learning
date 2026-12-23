
from django.contrib import admin
from django.urls import path,include

from employees import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.getEmployeesData),
    path('home/', views.getEmployeesData),
    path('employees/', include('employees.urls')),

]