from django.shortcuts import render
import employees.models as emp_models


def getEmployeesData(request):
    employees = emp_models.Employees.objects.all()
    print(employees)
    context={
        'employees': employees
    }
    return render(request, 'home.html', context)