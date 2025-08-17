from django.shortcuts import render

# Create your views here.
# Create your views here.
from django.shortcuts import redirect, render
from app.models import profile 
import pdfkit
from django.http import HttpResponse
from django.template import loader
import io

# Create your views here.
def index(request):
    if request.method=="POST":
       name=request.POST.get("name")
       email=request.POST.get("email")
       phone=request.POST.get("mobile")
       about=request.POST.get("about")
       degree=request.POST.get("degree")
       university=request.POST.get("university")
       school=request.POST.get("school")
       previous_work=request.POST.get("previous_work")
       skills=request.POST.get("skills")
       resume=profile(name=name,email=email,phone=phone,summary=about,degree=degree,university=university,school=school,previous_work=previous_work,skills=skills)
       resume.save()
       return redirect("success")
    return render(request,'app/index.html')
def resume(request,id):
    user_profile=profile.objects.get(id=id)
    template=loader.get_template('app/resume.html')
    html=template.render({'user_profile':user_profile})
    options={
        'page-size':'Letter',
        'encoding':"UTF-8",
    }
    pdf=pdfkit.from_string(html,False,options=options)
    response=HttpResponse(pdf,content_type='application/pdf')
    response['Content-Disposition']='attachment;filename="resume.pdf" '
    return response

def list(request):
    profiles=profile.objects.all()
    return render(request,'app/list.html',{'profiles':profiles})
def success_view(request):
    return render(request,'app/success.html')