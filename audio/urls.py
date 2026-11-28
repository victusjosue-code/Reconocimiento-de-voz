
from django.urls import path
from . import views

urlpatterns = [
    path(
        '',
        views.grabar_audio,
        name='grabar_audio'
    ),

    path(
        'historial/',
        views.lista_audios,
        name='lista_audios'
    ),
]
