from django.urls import path

from app2.views.course import (get_courses,get_course,create_course,update_course,delete_course)

urlpatterns = [path("<int:id>",get_course,name="get_course"),
               path("",get_courses,name="get_courses"),
               path("create",create_course,name="create_course"),
               path("update/<int:id>",update_course,name="update_course"),
               path("delete/<int:id>",delete_course,name="delete_course"),
]