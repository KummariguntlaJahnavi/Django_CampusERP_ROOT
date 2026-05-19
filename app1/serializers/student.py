from rest_framework import serializers
from app1.models.student_model import Student


class CreateStudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields =["name", "roll_no","department","email","phone_num","joining_date","passed_out","courses"]

     
class GetStudentSerializer(serializers.ModelSerializer):    
    class Meta:
        model = Student
        fields =["id","name", "roll_no","department","email","phone_num","joining_date","passed_out","courses"] 

class UpdateStudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields =["name", "roll_no","department","email","phone_num","joining_date","passed_out","courses"]
    
     







