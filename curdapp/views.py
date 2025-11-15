from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from .models import Employee, Department

def homepage(request):
    return render(request,'homepage.html')

def employee_signup(request):
    if request.method == "POST":
        name = request.POST['name']
        email = request.POST['email']
        password = request.POST['password']
        dept_id = request.POST['department']
        phone = request.POST['phone']
        address = request.POST['address']

        user = User.objects.create(
            username=email,
            email=email,
            first_name=name,
            password=make_password(password)
        )

        Employee.objects.create(
            user=user,
            department_id=dept_id,
            phone=phone,
            address=address
        )

        return redirect("employee_login")

    departments = Department.objects.all()
    return render(request, "employee_signup.html", {"departments": departments})

def employee_login(request):
    if request.method == "POST":
        email = request.POST['email']
        password = request.POST['password']

        user = authenticate(username=email, password=password)
        if user:
            login(request, user)
            return redirect('employee_profile')

    return render(request, "employee_login.html")

@login_required
def employee_profile(request):
    employee = Employee.objects.get(user=request.user)
    return render(request, "employee_profile.html", {"employee": employee})

def admin_login(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]

        admin = authenticate(username=username, password=password)

        if admin and admin.is_superuser:
            login(request, admin)
            return redirect("admin_dashboard")

    return render(request, "admin_login.html")

@login_required
def admin_dashboard(request):
    employees = Employee.objects.all()
    departments = Department.objects.all()
    return render(request, "admin_dashboard.html", {
        "employees": employees,
        "departments": departments
    })

@login_required
def add_department(request):
    if request.method == "POST":
        Department.objects.create(name=request.POST["name"])
        return redirect("admin_dashboard")
    return render(request, "add_department.html")

@login_required
def employee_list(request):
    employees = Employee.objects.all()
    return render(request, "employee_list.html", {"employees": employees})

@login_required
def edit_employee(request, id):
    employee = get_object_or_404(Employee, id=id)
    user = employee.user

    if request.method == "POST":
        user.first_name = request.POST["name"]
        user.email = request.POST["email"]
        user.username = request.POST["email"]
        user.save()

        employee.department_id = request.POST["department"]
        employee.phone = request.POST["phone"]
        employee.address = request.POST["address"]
        employee.save()

        return redirect("employee_list")

    departments = Department.objects.all()
    return render(request, "edit_employee.html", {
        "employee": employee,
        "departments": departments
    })

@login_required
def delete_employee(request, id):
    employee = get_object_or_404(Employee, id=id)
    employee.user.delete()  
    return redirect("employee_list")








# Create your views here.
