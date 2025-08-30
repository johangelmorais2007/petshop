from django.shortcuts import render

def gato(request):
    return render(request, 'gato/gato.html')
