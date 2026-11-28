
from django.urls import path
from . import views


urlpatterns = [

    path(
        '',
        views.lista_triage,
        name='lista_triage'
    ),

    path(
        'clasificar/<int:transcripcion_id>/',
        views.clasificar_triage,
        name='clasificar_triage'
    ),

    path(
        'historial/',
        views.historial_triage,
        name='historial_triage'
    ),

]
