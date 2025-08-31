from django.shortcuts import render ,redirect
from . import models
from django.contrib.auth import logout
from notes_sharing1.models import users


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

# Create your views here.
def userhome(request):
    email = request.session.get("email")
    name = request.session.get("name")
    print(name)
    print(email)
    shortname = name[0].upper()
    print("Short Name :-",shortname)
    alldata = models.user_notes.objects.filter(visibility = "1")
    
        #------------------Count all the categories notes seprataly--------------------------------
    Math = models.user_notes.objects.filter(category="Mathematics",visibility = "1")
    Math_count= len(Math)
    Science = models.user_notes.objects.filter(category="Science",visibility = "1")
    Science_count = len(Science)
    Prog = models.user_notes.objects.filter(category="Programming",visibility = "1")
    Prog_count = len(Prog)
    History = models.user_notes.objects.filter(category="History",visibility = "1")
    History_count = len(History)
    #-----------------------------------------------------------------------------------------
    
    return render (request,"userhome.html",{'shortname':shortname,'email':email,'name':name,'data':alldata,'Math_count':Math_count,'Science_count':Science_count,'Prog_count':Prog_count,'History_count':History_count})

def createnotes(request):
    email = request.session.get("email")
    name = request.session.get("name")
    shortname = name[0].upper()
    
    if request.method == "GET":
        # email = request.session.get("email")
        # name = request.session.get("name")
        print(name)
        print(email)
        shortname = name[0].upper()
        return render (request,"createnotes.html",{'shortname':shortname,'email':email,'name':name})
    else:
        title = request.POST.get("title")
        category = request.POST.get("category")
        desc = request.POST.get("desc")
        file = request.FILES["file"]
        visibility = request.POST.get("visibility")
        print("title : ",title)
        print("category : ",category)
        print("desc : ",desc)
        print("file : ",file)
        print("visibility : ",visibility)
        obj = models.user_notes(username = name , email = email , title = title, category = category ,file =file ,desc = desc, visibility = visibility)
        
        obj.save()
        return render (request,"createnotes.html",{'shortname':shortname,'email':email,'name':name})
        
        
def logout1(request):
    logout(request)
    return redirect("http://localhost:8000/")


def mynotes(request):
    name = request.session.get("name")
    shortname=name[0].upper()
    email = request.session.get("email")
    mynote = models.user_notes.objects.filter(email = email)
    return render(request,"mynotes.html",{'shortname':shortname,'mynote':mynote})

def category1(request):
    name=request.session.get("name") # this for get value from Session
    shortname = name[0]
    category = request.GET.get("category")
    
    print(category)
    categoryData = models.user_notes.objects.filter(category=category,visibility = "1")# this is for get value from Query String
   
    #------------------Count all the categories notes seprataly--------------------------------
    Math = models.user_notes.objects.filter(category="Mathematics",visibility = "1")
    Math_count= len(Math)
    Science = models.user_notes.objects.filter(category="Science",visibility = "1")
    Science_count = len(Science)
    Prog = models.user_notes.objects.filter(category="Programming",visibility = "1")
    Prog_count = len(Prog)
    History = models.user_notes.objects.filter(category="History",visibility = "1")
    History_count = len(History)
    #-----------------------------------------------------------------------------------------
    print(Math_count,Science_count,Prog_count,History_count)
    # notes = [Math_count,Science_count,Prog_count,History_count]
    
    return render(request,"category.html",{'shortname':shortname,'categoryData':categoryData,'Math_count':Math_count,'Science_count':Science_count,'Prog_count':Prog_count,'History_count':History_count}) 


def view_pdf(request):
    id=request.GET.get('id')
    obj=models.user_notes.objects.filter(id=id).first()
    file_path = os.path.join(settings.MEDIA_ROOT, obj.file.name)
    obj.view_count += 1
    obj.save()
    
    print("file:",file_path)
      # Content-Type automatically detect करो
    content_type, encoding = mimetypes.guess_type(file_path)
    if content_type is None:
        content_type = 'application/octet-stream'  # fallback
    return FileResponse(open(file_path, 'rb'), content_type=content_type)

def download_pdf(request):
    file_id = request.GET.get('id')  # ?id=1 जैसे URL से आएगा
    if not file_id:
        raise Http404("No ID provided")

    obj = models.user_notes.objects.filter(id=file_id).first()
    obj.download_count += 1
    obj.save()
    if not obj:
        raise Http404("File not found in database")

    file_path = os.path.join(settings.MEDIA_ROOT, obj.file.name)

    if os.path.exists(file_path):
        return FileResponse(open(file_path, 'rb'), as_attachment=True, filename=os.path.basename(file_path))
    else:
        raise Http404("File not found on server")
    
def profile(request):
    name = request.session.get("name")
    shortname=name[0].upper()
    email = request.session.get("email")
    data = users.objects.filter(email=email)
    
    return render (request,"profile.html",{'shortname':shortname,'data':data,'media_url':media_url})

def update_profile(request):
    name = request.session.get("name")
    shortname=name[0].upper()
    email = request.session.get("email")
    if request.method == "GET":
        data = users.objects.filter(email=email)
        return render (request,"update_profile.html",{'shortname':shortname,'data':data})
    else:
        name1 = request.POST.get("name")
        mob = request.POST.get("mob")
        password = request.POST.get("password")
        # image =  request.FILES["image"]
        
        # fs = FileSystemStorage()
        # image = fs.save(image.name,image)
        # print(image)
        users.objects.filter(email=email).update(name=name1,mob=mob,password=password)
        return redirect("/userhome/profile/")

def edit_notes(request):
    name = request.session.get("name")
    shortname=name[0].upper()
    email = request.session.get("email")
    id = request.GET.get("id")
    if request.method == "GET":
        # id = request.GET.get("id")
        data = models.user_notes.objects.filter(id = id)
        return render (request,"edit_notes.html",{'data':data,'shortname':shortname})
    else:
        title = request.POST.get("title")
        category = request.POST.get("category")
        desc = request.POST.get("desc")
        file = request.FILES["file"]
        visibility = request.POST.get("visibility")
        models.user_notes.objects.filter(id = id).update(title=title,category=category,desc=desc,file=file,visibility=visibility)
        return redirect ('/userhome/mynotes/')
        
            