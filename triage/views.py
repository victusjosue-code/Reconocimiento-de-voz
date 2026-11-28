
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from inteligencia.models import Transcripcion
from .models import ClasificacionTriage


@login_required
def lista_triage(request):

    transcripciones = Transcripcion.objects.select_related(
        'audio',
        'audio__paciente',
        'usuario'
    ).exclude(texto='')

    if not (
        request.user.is_staff
        or request.user.is_superuser
    ):
        transcripciones = transcripciones.filter(
            audio__usuario=request.user
        )

    return render(
        request,
        'triage/lista_triage.html',
        {
            'transcripciones': transcripciones
        }
    )


@login_required
def clasificar_triage(request, transcripcion_id):

    transcripciones = Transcripcion.objects.select_related(
        'audio',
        'audio__paciente'
    )

    if not (
        request.user.is_staff
        or request.user.is_superuser
    ):
        transcripciones = transcripciones.filter(
            audio__usuario=request.user
        )

    transcripcion = get_object_or_404(
        transcripciones,
        id=transcripcion_id
    )

    clasificacion, creada = ClasificacionTriage.objects.get_or_create(
        transcripcion=transcripcion,
        defaults={
            'nivel_prioridad': 'media',
            'usuario_responsable': request.user
        }
    )

    if request.method == 'POST':

        nivel = request.POST.get('nivel_prioridad', '')
        motivo = request.POST.get('motivo', '').strip()
        observaciones = request.POST.get('observaciones', '').strip()

        niveles_validos = dict(
            ClasificacionTriage.NIVELES_PRIORIDAD
        )

        if nivel not in niveles_validos:

            messages.error(
                request,
                'Selecciona un nivel de prioridad válido.'
            )

        elif not motivo:

            messages.error(
                request,
                'Debes escribir el motivo de la clasificación.'
            )

        else:

            clasificacion.nivel_prioridad = nivel
            clasificacion.motivo = motivo
            clasificacion.observaciones = observaciones
            clasificacion.usuario_responsable = request.user
            clasificacion.save()

            messages.success(
                request,
                'La clasificación de Triage se guardó correctamente.'
            )

            return redirect('lista_triage')

    return render(
        request,
        'triage/clasificar_triage.html',
        {
            'transcripcion': transcripcion,
            'clasificacion': clasificacion
        }
    )


@login_required
def historial_triage(request):

    clasificaciones = ClasificacionTriage.objects.select_related(
        'transcripcion',
        'transcripcion__audio',
        'transcripcion__audio__paciente',
        'usuario_responsable'
    )

    if not (
        request.user.is_staff
        or request.user.is_superuser
    ):
        clasificaciones = clasificaciones.filter(
            transcripcion__audio__usuario=request.user
        )

    # ESTADÍSTICAS GENERALES
    total_clasificaciones = clasificaciones.count()

    total_urgentes = clasificaciones.filter(
        nivel_prioridad='urgente'
    ).count()

    total_altas = clasificaciones.filter(
        nivel_prioridad='alta'
    ).count()

    total_medias = clasificaciones.filter(
        nivel_prioridad='media'
    ).count()

    total_bajas = clasificaciones.filter(
        nivel_prioridad='baja'
    ).count()

    # BÚSQUEDA POR NOMBRE DEL PACIENTE
    busqueda = request.GET.get('buscar', '').strip()

    if busqueda:
        clasificaciones = clasificaciones.filter(
            transcripcion__audio__paciente__nombre_completo__icontains=busqueda
        )

    # FILTRO DE PRIORIDAD
    prioridad = request.GET.get('prioridad', '')

    niveles_validos = dict(
        ClasificacionTriage.NIVELES_PRIORIDAD
    )

    if prioridad in niveles_validos:
        clasificaciones = clasificaciones.filter(
            nivel_prioridad=prioridad
        )

    contexto = {
        'clasificaciones': clasificaciones,
        'prioridad_seleccionada': prioridad,
        'busqueda': busqueda,
        'total_clasificaciones': total_clasificaciones,
        'total_urgentes': total_urgentes,
        'total_altas': total_altas,
        'total_medias': total_medias,
        'total_bajas': total_bajas,
    }

    return render(
        request,
        'triage/historial_triage.html',
        contexto
    )
