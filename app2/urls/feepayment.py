from django.urls import path

from app2.views.feepayment import (get_feepayments,get_feepayment,create_feepayment,update_feepayment,delete_feepayment)

urlpatterns = [
    path("<int:id>",get_feepayment,name="get_feepayment"),
    path("",get_feepayments,name="get_feepayments"),
    path("create",create_feepayment,name="create_feepayment"),
    path("update/<int:id>",update_feepayment,name="update_feepayment"),
    path("delete/<int:id>",delete_feepayment,name="delete_feepayment"),
]