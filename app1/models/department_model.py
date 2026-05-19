from django.db import models


class Department(models.Model):
    dept_name = models.CharField(max_length=100)
    dept_code = models.CharField(max_length=20, unique=True)

    class Meta:
        db_table = "department" 

    def __str__(self):
        return self.dept_name
    

    
    







