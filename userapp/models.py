from django.db import models

# Create your models here.

class user_notes(models.Model):
    id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=50)
    email = models.CharField(max_length=50)
    title = models.CharField(max_length=40)
    visibility = models.IntegerField()
    category = models.CharField(max_length=50)
    desc = models.CharField(max_length=200)
    file = models.FileField(upload_to='uploads/')
    date = models.DateTimeField(auto_now_add=True)
    download_count = models.IntegerField(default=0)
    view_count = models.IntegerField(default=0)
    
    