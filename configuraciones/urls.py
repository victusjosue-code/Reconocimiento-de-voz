
from django.urls import path
from . import views


urlpatterns = [

    path(
        '',
        views.configuracion_inicio,
        name='configuracion_inicio'
    ),

    path(
        'perfil/',
        views.perfil_usuario,
        name='perfil_usuario'
    ),

    path(
        'contrasena/',
        views.cambiar_contrasena,
        name='cambiar_contrasena'
    ),

    path(
        'preferencias/',
        views.preferencias_usuario,
        name='preferencias_usuario'
    ),

]
