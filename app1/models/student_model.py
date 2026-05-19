from django.db import models
from .department_model import Department 
from app2.models.course_model import Course

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_no = models.CharField(max_length=10,unique =True)
    department = models.ForeignKey(Department, on_delete = models.PROTECT)
    email = models.EmailField(max_length=30, unique=True)
    phone_num = models.CharField(max_length=15,unique=True)
    joining_date = models.IntegerField()
    passed_out = models.BooleanField(default=False)
    courses = models.ManyToManyField(Course)

    class Meta:
        db_table='student'
        indexes=[
            models.Index(fields=["name"],name="idx_name"),
            models.Index(fields=["roll_no"],name="idx_roll_num"),
            models.Index(fields=["department"],name="idx_dept"),
        ]


    def __str__(self):
        return self.name
    

