from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Employee
from .forms import EmployeeForm

@login_required
def dashboard(request):
    """Dashboard view showing total employees count and summary"""
    total_employees = Employee.objects.count()
    department_counts = {}
    
    for choice in Employee.DEPARTMENT_CHOICES:
        department_counts[choice[1]] = Employee.objects.filter(department=choice[0]).count()
    
    context = {
        'total_employees': total_employees,
        'department_counts': department_counts,
    }
    return render(request, 'employee/dashboard.html', context)

@login_required
def employee_list(request):
    """List all employees with search and filter functionality"""
    employees = Employee.objects.all()
    search_query = request.GET.get('search', '')
    department_filter = request.GET.get('department', '')
    position_filter = request.GET.get('position', '')
    
    if search_query:
        employees = employees.filter(
            Q(name__icontains=search_query) |
            Q(department__icontains=search_query) |
            Q(position__icontains=search_query)
        )
    
    if department_filter:
        employees = employees.filter(department=department_filter)
    
    if position_filter:
        employees = employees.filter(position__icontains=position_filter)
    
    context = {
        'employees': employees,
        'search_query': search_query,
        'department_filter': department_filter,
        'position_filter': position_filter,
        'departments': Employee.DEPARTMENT_CHOICES,
    }
    return render(request, 'employee/employee_list.html', context)

@login_required
def add_employee(request):
    """Add new employee"""
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Employee added successfully!')
            return redirect('employee_list')
    else:
        form = EmployeeForm()
    
    context = {
        'form': form,
        'title': 'Add New Employee',
        'button_text': 'Add Employee'
    }
    return render(request, 'employee/employee_form.html', context)

@login_required
def edit_employee(request, pk):
    """Edit existing employee"""
    employee = get_object_or_404(Employee, pk=pk)
    
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            messages.success(request, 'Employee updated successfully!')
            return redirect('employee_list')
    else:
        form = EmployeeForm(instance=employee)
    
    context = {
        'form': form,
        'title': 'Edit Employee',
        'button_text': 'Update Employee',
        'employee': employee
    }
    return render(request, 'employee/employee_form.html', context)

@login_required
def delete_employee(request, pk):
    """Delete employee"""
    employee = get_object_or_404(Employee, pk=pk)
    
    if request.method == 'POST':
        employee.delete()
        messages.success(request, 'Employee deleted successfully!')
        return redirect('employee_list')
    
    context = {
        'employee': employee
    }
    return render(request, 'employee/employee_confirm_delete.html', context)

@login_required
def employee_detail(request, pk):
    """View employee details"""
    employee = get_object_or_404(Employee, pk=pk)
    
    context = {
        'employee': employee
    }
    return render(request, 'employee/employee_detail.html', context)
