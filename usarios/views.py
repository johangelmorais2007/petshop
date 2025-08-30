from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.contrib.auth import login as login_django
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model


def cadastro(request):
    if request.method == "GET":
        print(request.POST.get)
        return render(request, "cadastro.html")
    else:
        username = request.POST.get('username')
        email = request.POST.get('email')
        senha = request.POST.get('senha')

        
        use = User.objects.filter(username=username).first()
        if use:
            return redirect('cadastro')

        
        use = User.objects.create_user(username=username, email=email, password=senha)
        use.save()

        
        login_django(request, use)

        return redirect("homedeadocao")   


def login(request):
    if request.method == "GET":
        return render(request, "login.html")
    else:
        email = request.POST.get('email')
        senha = request.POST.get('senha')

        
        User = get_user_model()
        try:
            user = User.objects.get(email=email)
            user = authenticate(username=user.username, password=senha)
        except User.DoesNotExist:
            user = None

        if user:
            login_django(request, user)
            return redirect("homedeadocao")
        else:
            return redirect("login")


@login_required(login_url="/usarios/login/")
def adocao(request):
    return render(request, "homedeadocao")


@login_required(login_url="/usarios/login/")
def usuario_home(request):
    return render(request, "homedeadocao")
