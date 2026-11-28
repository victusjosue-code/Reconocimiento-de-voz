from django.urls import path
from . import views


urlpatterns = [

    path(
        '',
        views.lista_transcripciones,
        name='lista_transcripciones'
    ),

    path(
        'generar/<int:audio_id>/',
        views.generar_transcripcion,
        name='generar_transcripcion'
    ),

    path(
        'guardar/<int:transcripcion_id>/',
        views.guardar_transcripcion,
        name='guardar_transcripcion'
    ),

    path(
        'analisis/',
        views.lista_analisis_nlp,
        name='lista_analisis_nlp'
    ),

    path(
        'analisis/<int:transcripcion_id>/',
        views.analisis_nlp,
        name='analisis_nlp'
    ),

]