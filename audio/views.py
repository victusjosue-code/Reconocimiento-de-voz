
from django.views.decorators.csrf import csrf_protect, ensure_csrf_cookie
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_protect

from pacientes.models import Paciente
from .models import AudioGrabacion


def pacientes_permitidos(usuario):
    if usuario.is_staff or usuario.is_superuser:
        return Paciente.objects.all()

    return Paciente.objects.filter(usuario=usuario)


@login_required
@ensure_csrf_cookie
@csrf_protect
@require_http_methods(["GET", "POST"])
def grabar_audio(request):

    if request.method == "POST":

        paciente_id = request.POST.get("paciente")
        archivo = request.FILES.get("archivo")
        duracion = request.POST.get("duracion", 0)
        nombre = request.POST.get(
            "nombre",
            "Grabación de consulta"
        )

        if not paciente_id:
            return JsonResponse({
                "ok": False,
                "mensaje": "Debes seleccionar un paciente."
            }, status=400)

        if not archivo:
            return JsonResponse({
                "ok": False,
                "mensaje": "No se recibió ningún archivo de audio."
            }, status=400)

        tipo_archivo = archivo.content_type or ""

        if tipo_archivo and not tipo_archivo.startswith("audio/"):
            return JsonResponse({
                "ok": False,
                "mensaje": "El archivo recibido no parece ser un audio válido."
            }, status=400)

        try:
            duracion = max(0, int(duracion))
        except (TypeError, ValueError):
            duracion = 0

        paciente = get_object_or_404(
            pacientes_permitidos(request.user),
            id=paciente_id
        )

        grabacion = AudioGrabacion.objects.create(
            paciente=paciente,
            usuario=request.user,
            nombre=nombre.strip() or "Grabación de consulta",
            archivo=archivo,
            duracion=duracion
        )

        return JsonResponse({
            "ok": True,
            "mensaje": "La grabación se guardó correctamente.",
            "id": grabacion.id
        })

    pacientes = pacientes_permitidos(request.user)

    grabaciones = AudioGrabacion.objects.filter(
        usuario=request.user
    ).select_related("paciente")[:20]

    return render(
        request,
        "audio/grabar.html",
        {
            "pacientes": pacientes,
            "grabaciones": grabaciones
        }
    )


@login_required
def lista_audios(request):

    grabaciones = AudioGrabacion.objects.filter(
        usuario=request.user
    ).select_related("paciente")

    return render(
        request,
        "audio/lista.html",
        {
            "grabaciones": grabaciones
        }
    )
