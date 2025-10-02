from django.contrib import admin
from .models import Concursante, Profesor, Jurado
# Register your models here.
admin.site.register(Concursante)
admin.site.register(Profesor)
admin.site.register(Jurado)