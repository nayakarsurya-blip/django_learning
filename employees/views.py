from django.shortcuts import render
from employees.models import Employees

def greet(request):
    return render(request, 'home.html')

def getEmployeesData(request):
    employees = Employees.objects.all()
    context = {'employees': employees}
    return render(request, 'home.html', context)

def getEmpDetails(request, pk):
    empDetails = Employees.objects.get(pk=pk)
    context = {'emp': empDetails}
    return render(request, 'emp_details.html', context)