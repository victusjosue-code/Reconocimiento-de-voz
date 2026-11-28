from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST

from audio.models import AudioGrabacion
from .models import Transcripcion
from .services import transcribir_archivo
from .nlp_services import analizar_texto


def audios_permitidos(usuario):

    if usuario.is_staff or usuario.is_superuser:
        return AudioGrabacion.objects.all()

    return AudioGrabacion.objects.filter(
        usuario=usuario
    )


@login_required
def lista_transcripciones(request):

    audios = audios_permitidos(request.user)

    for audio in audios:

        Transcripcion.objects.get_or_create(
            audio=audio,
            defaults={
                'usuario': audio.usuario,
                'estado': 'pendiente'
            }
        )

    transcripciones = Transcripcion.objects.select_related(
        'audio',
        'audio__paciente',
        'usuario'
    )

    if not (
        request.user.is_staff
        or request.user.is_superuser
    ):

        transcripciones = transcripciones.filter(
            audio__usuario=request.user
        )

    return render(
        request,
        'inteligencia/transcripciones.html',
        {
            'transcripciones': transcripciones
        }
    )


@login_required
def lista_analisis_nlp(request):

    transcripciones = Transcripcion.objects.select_related(
        'audio',
        'audio__paciente',
        'usuario'
    )

    if not (
        request.user.is_staff
        or request.user.is_superuser
    ):

        transcripciones = transcripciones.filter(
            audio__usuario=request.user
        )

    transcripciones = transcripciones.exclude(
        texto=''
    )

    return render(
        request,
        'inteligencia/lista_analisis_nlp.html',
        {
            'transcripciones': transcripciones
        }
    )


@login_required
@require_POST
def generar_transcripcion(request, audio_id):

    audio = get_object_or_404(
        audios_permitidos(request.user),
        id=audio_id
    )

    transcripcion, creada = Transcripcion.objects.get_or_create(
        audio=audio,
        defaults={
            'usuario': audio.usuario,
            'estado': 'pendiente'
        }
    )

    transcripcion.estado = 'procesando'
    transcripcion.mensaje_error = ''
    transcripcion.save()

    try:

        resultado = transcribir_archivo(
            audio.archivo.path
        )

        transcripcion.texto = resultado['texto']
        transcripcion.idioma = resultado['idioma']
        transcripcion.duracion_procesamiento = resultado['duracion']
        transcripcion.estado = 'completada'
        transcripcion.mensaje_error = ''

        transcripcion.save()

        messages.success(
            request,
            'La transcripción se generó correctamente.'
        )

    except Exception as error:

        transcripcion.estado = 'error'
        transcripcion.mensaje_error = str(error)

        transcripcion.save()

        messages.error(
            request,
            f'No se pudo generar la transcripción: {error}'
        )

    return redirect(
        'lista_transcripciones'
    )


@login_required
@require_POST
def guardar_transcripcion(
    request,
    transcripcion_id
):

    transcripcion = get_object_or_404(
        Transcripcion,
        id=transcripcion_id
    )

    if not (
        request.user.is_staff
        or request.user.is_superuser
    ):

        if transcripcion.audio.usuario != request.user:

            messages.error(
                request,
                'No tienes permiso para editar esta transcripción.'
            )

            return redirect(
                'lista_transcripciones'
            )

    nuevo_texto = request.POST.get(
        'texto',
        ''
    ).strip()

    if not nuevo_texto:

        messages.error(
            request,
            'La transcripción no puede quedar vacía.'
        )

        return redirect(
            'lista_transcripciones'
        )

    transcripcion.texto = nuevo_texto
    transcripcion.save()

    messages.success(
        request,
        'La transcripción fue actualizada correctamente.'
    )

    return redirect(
        'lista_transcripciones'
    )


@login_required
def analisis_nlp(
    request,
    transcripcion_id
):

    transcripcion = get_object_or_404(
        Transcripcion,
        id=transcripcion_id
    )

    if not (
        request.user.is_staff
        or request.user.is_superuser
    ):

        if transcripcion.audio.usuario != request.user:

            messages.error(
                request,
                'No tienes permiso para analizar esta transcripción.'
            )

            return redirect(
                'lista_transcripciones'
            )

    resultados = None

    if request.method == 'POST':

        if not transcripcion.texto:

            messages.error(
                request,
                'La transcripción no contiene texto para analizar.'
            )

            return redirect(
                'analisis_nlp',
                transcripcion_id=transcripcion.id
            )

        resultados = analizar_texto(
            transcripcion.texto
        )

        messages.success(
            request,
            'El análisis NLP se realizó correctamente.'
        )

    return render(
        request,
        'inteligencia/analisis_nlp.html',
        {
            'transcripcion': transcripcion,
            'resultados': resultados
        }
    )