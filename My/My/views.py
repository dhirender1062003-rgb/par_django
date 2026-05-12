from django.shortcuts import render
from django.http import HttpResponse
from course.models import course

def home(request):
    #data = {
    #    "name": "gdyug",
    #    "age":20
   # }
    return render(request, "index.html")
def about(request):
    return render(request, "about.html")
def contact(request):
    data = {}
    try:
        if request.method == "POST":
            email= request.POST.get('email')
            address1 = request.POST.get('address1')
            data = {
                'email': email,
                'address1':address1
            }
    except:
        pass        
    return render(request, "contact.html", {'output':data})
def login(request):
    return render(request, "login.html")
def register(request):
    return render(request, "register.html")
def Course(request):
    courses = course.objects.all().order_by("Course_title")
    data= {
        "course_details": courses
    }
    return render(request, "course.html", {'data': data})
