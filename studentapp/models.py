from django.db import models

class students(models.Model):
    rollno=models.IntegerField(default=1)
    name=models.CharField(max_length=100, blank=True, null=True)
    email=models.EmailField()
    phonenumber=models.IntegerField()
    # gender=models.CharField(max_length=1, choices=gender_choice, default='M')
    address=models.TextField(max_length=100, default=None)
    # image = models.ImageField(upload_to='images/', default=None)
