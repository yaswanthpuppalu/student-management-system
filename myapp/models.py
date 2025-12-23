from django.db import models

# Create your models here.
class Students(models.Model):
    sid=models.AutoField(primary_key=True)
    name=models.CharField(max_length=30)
    age=models.IntegerField(max_length=3)
    address=models.CharField(max_length=50)
    email=models.EmailField(max_length=30)
    phone=models.CharField(max_length=12)
    course=models.CharField(max_length=20)
    date=models.DateField(auto_now_add=True)
    
