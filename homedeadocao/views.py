from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required(login_url='escolhadelogin')  
def homedeadocao(request):
    return render(request, "homedeadocao/homedeadocao.html")
