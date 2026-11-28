
from django.urls import path
from . import views

urlpatterns = [

    path(
        '',
        views.reportes_inicio,
        name='reportes_inicio'
    ),

    path(
        'exportar/excel/',
        views.exportar_excel,
        name='exportar_excel'
    ),

]
