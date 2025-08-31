from django.db import models

class users(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=20)
    mob = models.BigIntegerField()
    email = models.CharField(max_length=50)
    password = models.CharField(max_length=20)
    image = models.FileField(default = "default.jpg")
    