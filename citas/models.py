
from django.db import models
from django.conf import settings


class SolicitudCita(models.Model):

    ESTADOS = [
        ('Pendiente', 'Pendiente'),
        ('Confirmada', 'Confirmada'),
        ('Rechazada', 'Rechazada'),
        ('Cambio de horario', 'Cambio de horario'),
    ]

    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='solicitudes_citas'
    )

    fecha_solicitada = models.DateTimeField(
        verbose_name='Fecha y hora solicitada'
    )

    motivo = models.TextField(
        verbose_name='Motivo de la cita'
    )

    estado = models.CharField(
        max_length=25,
        choices=ESTADOS,
        default='Pendiente'
    )

    fecha_propuesta = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name='Nueva fecha propuesta'
    )

    respuesta_administrador = models.TextField(
        blank=True,
        verbose_name='Respuesta del administrador'
    )

    fecha_creacion = models.DateTimeField(
        auto_now_add=True
    )

    fecha_actualizacion = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f'Cita de {self.usuario.username} - {self.estado}'

    class Meta:
        ordering = ['-fecha_creacion']
        verbose_name = 'Solicitud de cita'
        verbose_name_plural = 'Solicitudes de citas'
