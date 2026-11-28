
from django.db import models
from django.contrib.auth.models import User


class Paciente(models.Model):

    SEXO_CHOICES = [
        ('Masculino', 'Masculino'),
        ('Femenino', 'Femenino'),
        ('Otro', 'Otro'),
    ]

    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='pacientes'
    )

    nombre_completo = models.CharField(
        max_length=150,
        verbose_name='Nombre completo'
    )

    edad = models.PositiveIntegerField(
        verbose_name='Edad'
    )

    sexo = models.CharField(
        max_length=15,
        choices=SEXO_CHOICES,
        verbose_name='Sexo'
    )

    motivo_consulta = models.TextField(
        verbose_name='Motivo de consulta'
    )

    fecha_registro = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.nombre_completo

    class Meta:
        ordering = ['-fecha_registro']
        verbose_name = 'Paciente'
        verbose_name_plural = 'Pacientes'
