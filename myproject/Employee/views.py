from django.shortcuts import render
from .models import Employee

# Display all employees
def employee_list(request):
    employees = Employee.objects.all()

    return render(request, 'employee_list.html', {
        'employees': employees
    })


# Display single employee details
def employee_details(request, id):
    employee = Employee.objects.get(id=id)

    return render(request, 'employee_details.html', {
        'employee': employee
    })