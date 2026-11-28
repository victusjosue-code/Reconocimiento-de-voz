from django.urls import path
from . import views

app_name = 'citas'

urlpatterns = [
    path(
        'administracion/',
        views.lista_administrativa,
        name='lista_administrativa'
    ),
]