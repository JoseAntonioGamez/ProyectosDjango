from django.shortcuts import render
from .models import Animal, Colaborador, Protectora

#Create your views here.

def inicio(request):
    return render(request, 'protectora/inicio.html', {})

def animals_list(request):
    animales = Animal.objects.all()
    return render(request, 'protectora/animals_list.html', {'animales_mostrar' : animales})


def colaboradores_list(request):
    colaboradores = Colaborador.objects.all()
    return render(request, 'protectora/colaboradores_list.html', {'colaboradores_mostrar' : colaboradores})


def protectoras_list(request):
    protectoras = Protectora.objects.all()
    return render(request, 'protectora/protectoras_list.html', {'protectoras_mostrar' : protectoras})