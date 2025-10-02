from django.shortcuts import render
from .models import Concursante, Jurado, Profesor
# Create your views here.
def inicio(request):
    return render(request, 'operaciontriunfo/inicio.html', {})

def concursantes_list(request):
    concursantes = Concursante.objects.all()
    return render(request, 'operaciontriunfo/concursantes_list.html', {'concursantes_mostrar' : concursantes})


def jurados_list(request):
    jurados = Jurado.objects.all()
    return render(request, 'operaciontriunfo/jurados_list.html', {'jurados_mostrar' : jurados})


def profesors_list(request):
    profesors = Profesor.objects.all()
    return render(request, 'operaciontriunfo/profesors_list.html', {'profesores_mostrar' : profesors})