from django.shortcuts import render , redirect , HttpResponse
from project_apps.models import *



def home(request):
    # get item from deta base
    projects = Project.objects.all()
    
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        body = request.POST.get("body")
        print(name)
        print(email)
        print(subject)
        print(body)
        
        if name and email and subject and body:
            ContactUs.objects.create(name=name , email=email , subject=subject , body=body)
            return redirect("/")
        else:
            return HttpResponse("چیزی جا افتاده است...")
           
            
    
    return render(request, 'index.html', context={"projects" : projects})