from django.contrib import admin
from .models import Transcripcion


@admin.register(Transcripcion)
class TranscripcionAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'audio',
        'usuario',
        'idioma',
        'estado',
        'fecha_creacion',
    )

    list_filter = (
        'estado',
        'idioma',
        'fecha_creacion',
    )

    search_fields = (
        'audio__nombre',
        'texto',
        'usuario__username',
    )

    readonly_fields = (
        'fecha_creacion',
        'fecha_actualizacion',
        'duracion_procesamiento',
    )