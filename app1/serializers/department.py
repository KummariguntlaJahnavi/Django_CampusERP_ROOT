from rest_framework import serializers
from app1.models.department_model import Department

class CreateDepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = ["dept_name","dept_code"]


class GetDepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = ["id", "dept_name", "dept_code"]


class UpdateDepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = ["dept_name", "dept_code"]
