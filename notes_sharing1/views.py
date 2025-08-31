from django.shortcuts import render, redirect
from . import models
from userapp.models import user_notes

# ------------------these modules for view and download file---------------------------
from django.core.files.storage import FileSystemStorage
from django.http import FileResponse
from django.contrib import messages
from django.http import FileResponse, Http404
from django.conf import settings
media_url=settings.MEDIA_URL
import mimetypes
import os
# ---------------------------------------------


def home(request):
    publicdata = user_notes.objects.filter(visibility ="1")
    
    #------------------Count all the categories notes seprataly--------------------------------
    Math = user_notes.objects.filter(category="Mathematics",visibility = "1")
    Math_count= len(Math)
    Science = user_notes.objects.filter(category="Science",visibility = "1")
    Science_count = len(Science)
    Prog = user_notes.objects.filter(category="Programming",visibility = "1")
    Prog_count = len(Prog)
    History = user_notes.objects.filter(category="History",visibility = "1")
    History_count = len(History)
    #-----------------------------------------------------------------------------------------
    return render(request,"home.html",{'data':publicdata,'Math_count':Math_count,'Science_count':Science_count,'Prog_count':Prog_count,'History_count':History_count})

def register(request):
    if request.method == "POST":
        name = request.POST.get("name")
        mob = request.POST.get("mob")
        email = request.POST.get("email")
        password = request.POST.get("password")
        if models.users.objects.filter(email=email):
            return render (request,"register.html",{'msg1':"Duplicate Entry Not allow !"})
        obj = models.users(name=name,mob=mob,email=email,password=password)
        obj.save()
        return render (request,"register.html",{'msg2':'Registration Successful !'})
    else:
        return render (request,"register.html")


def login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        # print(email)
        # print(password)
        obj = models.users.objects.filter(email = email , password = password)
        if obj:
            print("Welcome User")
            request.session["email"]= email
            request.session["name"] = obj[0].name
            return redirect("/userhome/")
        else:
            return render(request,"login.html",{'msg':'Invalid Email & Password !'})
    else:
        return render(request,"login.html")
    
def category2(request):
    category = request.GET.get("category")
    print(category)
    
    #------------------Count all the categories notes seprataly--------------------------------
    Math = user_notes.objects.filter(category="Mathematics",visibility = "1")
    Math_count= len(Math)
    Science = user_notes.objects.filter(category="Science",visibility = "1")
    Science_count = len(Science)
    Prog = user_notes.objects.filter(category="Programming",visibility = "1")
    Prog_count = len(Prog)
    History = user_notes.objects.filter(category="History",visibility = "1")
    History_count = len(History)
    #-----------------------------------------------------------------------------------------
    categoryData = user_notes.objects.filter(category=category,visibility = "1") # this is for get value from Query String
    return render(request,"category2.html",{'categoryData':categoryData,'Math_count':Math_count,'Science_count':Science_count,'Prog_count':Prog_count,'History_count':History_count}) 


# def view_pdf(request):
#     id=request.GET.get('id')
#     obj=models.user_notes.objects.filter(id=id).first()
#     file_path = os.path.join(settings.MEDIA_ROOT, obj.file.name)
#     # obj.view_counter += 1
#     # obj.save()
    
#     print("file:",file_path)
#       # Content-Type automatically detect करो
#     content_type, encoding = mimetypes.guess_type(file_path)
#     if content_type is None:
#         content_type = 'application/octet-stream'  # fallback
#     return FileResponse(open(file_path, 'rb'), content_type=content_type)


# def download_pdf(request):
#     file_id = request.GET.get('id')  # ?id=1 जैसे URL से आएगा
#     if not file_id:
#         raise Http404("No ID provided")

#     obj = models.user_notes.objects.filter(id=file_id).first()
#     # obj.download_count += 1
#     # obj.save()
#     if not obj:
#         raise Http404("File not found in database")

#     file_path = os.path.join(settings.MEDIA_ROOT, obj.file.name)

#     if os.path.exists(file_path):
#         return FileResponse(open(file_path, 'rb'), as_attachment=True, filename=os.path.basename(file_path))
#     else:
#         raise Http404("File not found on server")