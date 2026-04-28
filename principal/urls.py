from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
]

from django.urls import path
from . import views

urlpatterns = [
    path('', views.base, name='inicio'), # Tu primera ruta
    path('home/', views.inicio, name='home'),
    path('servicios/', views.servicios, name='servicios'),
    path('contacto/', views.contacto, name='contacto'),
    path('usuario/', views.usuario, name='usuario'),
    path('salir/', views.salir, name='salir'),
]

