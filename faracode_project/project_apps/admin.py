from django.contrib import admin
from .models import *

# Register your models here.
@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title" , "description" , "created" , "active")
    list_filter = ("created" , "active")
    list_editable = ("active" ,)

@admin.register(ContactUs)
class ContactUsAdmin(admin.ModelAdmin):
    list_display = ("name" , "email" , "subject" , "sended" , "visit")
    list_filter = ("sended" , "visit")
    list_editable = ("visit" ,)