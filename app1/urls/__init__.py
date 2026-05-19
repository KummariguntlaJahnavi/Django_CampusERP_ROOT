from django.urls import include, path


urlpatterns=[
    path('department/',include('app1.urls.department')),
    path('student/',include('app1.urls.student')),
       
]