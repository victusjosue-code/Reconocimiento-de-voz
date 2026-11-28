from django.contrib import admin
from .models import SolicitudCita

@admin.register(SolicitudCita)
class SolicitudCitaAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'usuario',
        'fecha_solicitada',
        'estado',
        'fecha_creacion',
    )
    list_filter = (
        'estado',
        'fecha_solicitada',
        'fecha_creacion',
    )

    search_fields = (
        'usuario__username',
        'usuario__first_name',
        'usuario__email',
        'motivo',
    )

    readonly_fields = (
        'fecha_creacion',
        'fecha_actualizacion',
    )

    ordering = ('-fecha_creacion',)

    list_per_page = 15

    fieldsets = (
        ('Información del paciente', {
            'fields': ('usuario', 'motivo')
        }),
        ('Programación de la cita', {
            'fields': (
                'fecha_solicitada',
                'estado',
                'fecha_propuesta',
            )
        }),
        ('Respuesta administrativa', {
            'fields': ('respuesta_administrador',)
        }),
        ('Registro del sistema', {
            'fields': (
                'fecha_creacion',
                'fecha_actualizacion',
            )
        }),
    )
