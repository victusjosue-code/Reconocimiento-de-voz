
from django.db import models
from django.contrib.auth.models import User
from audio.models import AudioGrabacion


class Transcripcion(models.Model):

    ESTADOS = [
        ('pendiente', 'Pendiente'),
        ('procesando', 'Procesando'),
        ('completada', 'Completada'),
        ('error', 'Error'),
    ]

    audio = models.OneToOneField(
        AudioGrabacion,
        on_delete=models.CASCADE,
        related_name='transcripcion'
    )

    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='transcripciones'
    )

    texto = models.TextField(
        blank=True,
        default=''
    )

    idioma = models.CharField(
        max_length=20,
        default='es'
    )

    estado = models.CharField(
        max_length=20,
        choices=ESTADOS,
        default='pendiente'
    )

    duracion_procesamiento = models.FloatField(
        default=0
    )

    fecha_creacion = models.DateTimeField(
        auto_now_add=True
    )

    fecha_actualizacion = models.DateTimeField(
        auto_now=True
    )

    mensaje_error = models.TextField(
        blank=True,
        default=''
    )

    class Meta:
        ordering = ['-fecha_creacion']
        verbose_name = 'Transcripción'
        verbose_name_plural = 'Transcripciones'

    def __str__(self):
        return f'Transcripción de {self.audio.nombre}'
