from django.urls import include, path


urlpatterns=[
    path('course/',include('app2.urls.course')),
    path('feepayment/',include('app2.urls.feepayment')),
       
] 