from django.urls import path
from . import views

urlpatterns = [
     path("", views.homepage, name="homepage"), 

    path("signup/", views.employee_signup, name="employee_signup"),
    path("login/", views.employee_login, name="employee_login"),
    path("profile/", views.employee_profile, name="employee_profile"),

    path("admin-login/", views.admin_login, name="admin_login"),

    path("dashboard/", views.admin_dashboard, name="admin_dashboard"),

    path("add/", views.add_department, name="add_department"),

    path("employees/", views.employee_list, name="employee_list"),
    path("edit/<int:id>/", views.edit_employee, name="edit_employee"),
    path("delete/<int:id>/", views.delete_employee, name="delete_employee"),
]
