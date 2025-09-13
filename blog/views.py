from django.shortcuts import render, HttpResponse
from .forms import RegistrationForm

def registr(request):
    if request.method == "POST":        
        name = request.POST.get("name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        check_password = request.POST.get("check_password")
        check = request.POST.get("check")
        return HttpResponse(f"{name} {email} {password} {check_password} {check}")
    else:
        regist = RegistrationForm()
        return render(request, 'index.html', {"form":regist})