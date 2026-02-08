from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.contrib import messages
from django.core.paginator import Paginator

from .models import Employee, Role, Department
from .forms import EmployeeForm


# Home
def index(request):
    return render(request, 'index.html')


# All employees (WITH PAGINATION)
def all_emp(request):
    emp_list = Employee.objects.all().order_by('id')

    paginator = Paginator(emp_list, 5)  # 5 employees per page
    page_number = request.GET.get('page')
    emps = paginator.get_page(page_number)

    return render(request, 'views_all_emp.html', {'emps': emps})


# Add employee (USING forms.py)
def add_emp(request):
    if request.method == "POST":
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "🎉 Employee added successfully!")
            return redirect('all_emp')
    else:
        form = EmployeeForm()

    return render(request, 'add_emp.html', {
        'form': form,
        'depts': Department.objects.all(),
        'roles': Role.objects.all()
    })


# Remove Employee
def remove_emp(request, emp_id=None):
    if emp_id:
        employee = get_object_or_404(Employee, id=emp_id)
        employee.delete()
        messages.success(request, "🗑 Employee removed successfully!")
        return redirect('remove_emp')

    emps = Employee.objects.all()
    return render(request, 'remove_emp.html', {'emps': emps})


# Filter employee
def filter_emp(request):
    name = request.GET.get('name', '')
    role = request.GET.get('role', '')
    dept = request.GET.get('dept', '')

    emps = Employee.objects.all()

    if name:
        emps = emps.filter(Q(first_name__icontains=name) | Q(last_name__icontains=name))
    if role:
        emps = emps.filter(role__name__icontains=role)
    if dept:
        emps = emps.filter(dept__name__icontains=dept)

    context = {
        'emps': emps,
        'depts': Department.objects.all(),
        'roles': Role.objects.all(),
        'filters': {'name': name, 'role': role, 'dept': dept}
    }
    return render(request, 'filter_emp.html', context)


# Update employee
def update_emp(request, emp_id):
    emp = get_object_or_404(Employee, id=emp_id)

    if request.method == "POST":
        form = EmployeeForm(request.POST, instance=emp)
        if form.is_valid():
            form.save()
            messages.success(request, "✏ Employee updated successfully!")
            return redirect('all_emp')
    else:
        form = EmployeeForm(instance=emp)

    return render(request, 'update_emp.html', {'form': form, 'emp': emp})
