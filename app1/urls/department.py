from django.urls import path

from app1.views.department import get_departments,get_department,create_department, update_department,delete_department

urlpatterns = [
    path("<int:id>",get_department, name = "get_dept"),
    path("",get_departments, name = "get_depts"),
    path("create", create_department, name="create_dept"),
    path("update/<int:id>", update_department, name="update_dept"),
    path("delete/<int:id>", delete_department, name="delete_dept"),
]


