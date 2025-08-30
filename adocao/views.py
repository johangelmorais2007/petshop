from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Animal, Adocao
from .forms import AnimalForm

@login_required(login_url="/usarios/login/")
def lista_animais(request):
    animais = Animal.objects.filter(disponivel=True)
    return render(request, "adocao/lista_animais.html", {"animais": animais})

@login_required(login_url="/usarios/login/")
def adotar(request, animal_id):
    animal = Animal.objects.get(id=animal_id, disponivel=True)
    animal.disponivel = False
    animal.save()
    Adocao.objects.create(usuario=request.user, animal=animal)
    return redirect("minhas_adocoes")

@login_required(login_url="/usarios/login/")
def minhas_adocoes(request):
    adocoes = Adocao.objects.filter(usuario=request.user)
    return render(request, "adocao/minhas_adocoes.html", {"adocoes": adocoes})

# Nova view para cadastro de animal (doação)
@login_required(login_url="/usarios/login/")
def doar_animal(request):
    if request.method == "POST":
        form = AnimalForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("lista_animais")
    else:
        form = AnimalForm()
    return render(request, "adocao/doar_animal.html", {"form": form})
