from django.urls import path

from app1.views.student import get_students,get_student,create_student, update_student,delete_student

urlpatterns = [
    path("<int:id>",get_student, name = "get_student"),
    path("",get_students, name = "get_students"),
    path("create", create_student, name="create_student"),
    path("update/<int:id>", update_student, name="update_student"),
    path("delete/<int:id>", delete_student, name="delete_student"),
]
