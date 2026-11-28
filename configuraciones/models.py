
from django.db import models
from django.contrib.auth.models import User


class PreferenciasUsuario(models.Model):

    TEMA_CLARO = 'claro'
    TEMA_OSCURO = 'oscuro'

    OPCIONES_TEMA = [
        (TEMA_CLARO, 'Tema claro'),
        (TEMA_OSCURO, 'Tema oscuro'),
    ]

    usuario = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='preferencias'
    )

    tema = models.CharField(
        max_length=10,
        choices=OPCIONES_TEMA,
        default=TEMA_CLARO
    )

    fecha_actualizacion = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f'Preferencias de {self.usuario.username}'
