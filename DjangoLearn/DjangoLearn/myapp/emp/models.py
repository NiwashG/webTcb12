from django.db import models


    
class Emp(models.Model):
    name=models.CharField(max_length=200)
    emp_id=models.CharField(max_length=200)
    phone=models.CharField(max_length=20)
    address=models.CharField(max_length=300)
    working=models.BooleanField(default=True)
    department=models.CharField(max_length=20)  
    
    def __str__(self):
        return self.name




