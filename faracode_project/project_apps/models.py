from django.db import models

# Create your models here.

class Project(models.Model):
    title = models.CharField(max_length=15)
    description = models.CharField(max_length=30)
    url = models.CharField(max_length=150)
    image = models.ImageField(upload_to="project")
    active = models.BooleanField(default=False)
    created = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ["-created" ,]
    
    
class ContactUs(models.Model):
    name = models.CharField(max_length=25)
    email = models.EmailField(max_length=50)
    subject = models.CharField(max_length=25)
    body = models.TextField()
    visit = models.BooleanField(default=False)
    sended = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ["-sended" ,]
    