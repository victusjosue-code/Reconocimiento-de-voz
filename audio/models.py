
from django.db import models
from django.contrib.auth.models import User
from pacientes.models import Paciente


class AudioGrabacion(models.Model):

    paciente = models.ForeignKey(
        Paciente,
        on_delete=models.CASCADE,
        related_name='grabaciones'
    )

    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='audios'
    )

    nombre = models.CharField(
        max_length=150,
        default='Grabación de consulta'
    )

    archivo = models.FileField(
        upload_to='grabaciones/%Y/%m/%d/'
    )

    duracion = models.PositiveIntegerField(
        default=0,
        help_text='Duración en segundos'
    )

    fecha_grabacion = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ['-fecha_grabacion']
        verbose_name = 'Grabación de audio'
        verbose_name_plural = 'Grabaciones de audio'

    def __str__(self):
        return f'{self.nombre} - {self.paciente.nombre_completo}'
