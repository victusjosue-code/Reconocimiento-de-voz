
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.db.models import Q

from .models import SolicitudCita


@login_required
def lista_administrativa(request):

    if not request.user.is_staff:
        return render(request, '403.html', status=403)

    solicitudes = SolicitudCita.objects.select_related(
        'usuario'
    ).all()

    busqueda = request.GET.get('buscar', '').strip()
    estado = request.GET.get('estado', '').strip()

    if busqueda:
        solicitudes = solicitudes.filter(
            Q(usuario__username__icontains=busqueda) |
            Q(usuario__first_name__icontains=busqueda) |
            Q(usuario__email__icontains=busqueda) |
            Q(motivo__icontains=busqueda)
        )

    if estado:
        solicitudes = solicitudes.filter(estado=estado)

    contexto = {
        'solicitudes': solicitudes,
        'total_citas': SolicitudCita.objects.count(),
        'pendientes': SolicitudCita.objects.filter(
            estado='Pendiente'
        ).count(),
        'confirmadas': SolicitudCita.objects.filter(
            estado='Confirmada'
        ).count(),
        'rechazadas': SolicitudCita.objects.filter(
            estado='Rechazada'
        ).count(),
        'busqueda': busqueda,
        'estado_seleccionado': estado,
        'estados': SolicitudCita.ESTADOS,
    }

    return render(
        request,
        'citas/administracion/lista.html',
        contexto
    )
