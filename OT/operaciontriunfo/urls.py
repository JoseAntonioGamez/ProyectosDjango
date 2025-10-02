from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('concursantes/', views.concursantes_list, name='concursantes_list'),
    path('jurados/', views.jurados_list, name='jurados_list'),
    path('profesors/', views.profesors_list, name='profesors_list'),
] 