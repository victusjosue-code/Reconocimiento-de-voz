
from django.db import models
from django.contrib.auth.models import User

from inteligencia.models import Transcripcion


class ClasificacionTriage(models.Model):

    NIVELES_PRIORIDAD = [
        ('urgente', 'Urgente'),
        ('alta', 'Prioridad alta'),
        ('media', 'Prioridad media'),
        ('baja', 'Prioridad baja'),
    ]

    transcripcion = models.OneToOneField(
        Transcripcion,
        on_delete=models.CASCADE,
        related_name='clasificacion_triage'
    )

    nivel_prioridad = models.CharField(
        max_length=20,
        choices=NIVELES_PRIORIDAD
    )

    motivo = models.TextField(
        blank=True,
        default=''
    )

    observaciones = models.TextField(
        blank=True,
        default=''
    )

    usuario_responsable = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='clasificaciones_triage'
    )

    fecha_clasificacion = models.DateTimeField(
        auto_now_add=True
    )

    fecha_actualizacion = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ['-fecha_clasificacion']
        verbose_name = 'Clasificación de Triage'
        verbose_name_plural = 'Clasificaciones de Triage'

    def __str__(self):
        return (
            f'Triage #{self.id} - '
            f'{self.get_nivel_prioridad_display()}'
        )
