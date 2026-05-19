from django.db import models



class FeePayment(models.Model):
    student=models.ForeignKey('app1.Student',on_delete=models.CASCADE)
    semester=models.IntegerField()
    amount_paid=models.DecimalField(max_digits=10,decimal_places=2)
    payment_date=models.DateField()
    status=models.CharField(max_length=20)

    class Meta:
        db_table='feepayment'

    
    
    def __str__(self):
        return f"{self.student} - Sem {self.semester}"
    

