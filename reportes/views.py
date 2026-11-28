
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.utils.dateparse import parse_date
from django.db.models import Sum

from pacientes.models import Paciente
from citas.models import SolicitudCita
from audio.models import AudioGrabacion
from inteligencia.models import Transcripcion
from triage.models import ClasificacionTriage

from django.http import HttpResponse
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter



@login_required
def reportes_inicio(request):

    es_administrador = (
        request.user.is_superuser
        or request.user.is_staff
    )

    pacientes = Paciente.objects.all()
    citas = SolicitudCita.objects.all()
    grabaciones = AudioGrabacion.objects.all()
    transcripciones = Transcripcion.objects.all()
    clasificaciones = ClasificacionTriage.objects.all()

    if not es_administrador:
        pacientes = pacientes.filter(usuario=request.user)
        citas = citas.filter(usuario=request.user)
        grabaciones = grabaciones.filter(usuario=request.user)
        transcripciones = transcripciones.filter(usuario=request.user)
        clasificaciones = clasificaciones.filter(
            transcripcion__usuario=request.user
        )

    # Leer filtros de fechas
    fecha_inicio = parse_date(
        request.GET.get('fecha_inicio', '')
    )

    fecha_fin = parse_date(
        request.GET.get('fecha_fin', '')
    )

    # Aplicar filtros a cada módulo
    if fecha_inicio:
        pacientes = pacientes.filter(
            fecha_registro__date__gte=fecha_inicio
        )
        citas = citas.filter(
            fecha_creacion__date__gte=fecha_inicio
        )
        grabaciones = grabaciones.filter(
            fecha_grabacion__date__gte=fecha_inicio
        )
        transcripciones = transcripciones.filter(
            fecha_creacion__date__gte=fecha_inicio
        )
        clasificaciones = clasificaciones.filter(
            fecha_clasificacion__date__gte=fecha_inicio
        )

    if fecha_fin:
        pacientes = pacientes.filter(
            fecha_registro__date__lte=fecha_fin
        )
        citas = citas.filter(
            fecha_creacion__date__lte=fecha_fin
        )
        grabaciones = grabaciones.filter(
            fecha_grabacion__date__lte=fecha_fin
        )
        transcripciones = transcripciones.filter(
            fecha_creacion__date__lte=fecha_fin
        )
        clasificaciones = clasificaciones.filter(
            fecha_clasificacion__date__lte=fecha_fin
        )

    # Estadísticas generales
    total_pacientes = pacientes.count()
    total_citas = citas.count()
    total_grabaciones = grabaciones.count()
    total_transcripciones = transcripciones.count()
    total_triages = clasificaciones.count()

    # Estados de las citas
    citas_pendientes = citas.filter(
        estado='Pendiente'
    ).count()

    citas_confirmadas = citas.filter(
        estado='Confirmada'
    ).count()

    citas_rechazadas = citas.filter(
        estado='Rechazada'
    ).count()

    citas_cambio_horario = citas.filter(
        estado='Cambio de horario'
    ).count()

    # Estados de las transcripciones
    transcripciones_completadas = transcripciones.filter(
        estado='completada'
    ).count()

    transcripciones_pendientes = transcripciones.filter(
        estado='pendiente'
    ).count()

    transcripciones_error = transcripciones.filter(
        estado='error'
    ).count()

    # Prioridades de Triage
    triage_urgente = clasificaciones.filter(
        nivel_prioridad='urgente'
    ).count()

    triage_alta = clasificaciones.filter(
        nivel_prioridad='alta'
    ).count()

    triage_media = clasificaciones.filter(
        nivel_prioridad='media'
    ).count()

    triage_baja = clasificaciones.filter(
        nivel_prioridad='baja'
    ).count()

    # Duración total de grabaciones
    duracion_total = grabaciones.aggregate(
        total=Sum('duracion')
    )['total'] or 0

    # Registros recientes
    pacientes_recientes = pacientes[:5]
    citas_recientes = citas[:5]
    grabaciones_recientes = grabaciones[:5]
    triages_recientes = clasificaciones[:5]

    contexto = {
        'titulo': 'Reportes',
        'es_administrador': es_administrador,

        'fecha_inicio': request.GET.get('fecha_inicio', ''),
        'fecha_fin': request.GET.get('fecha_fin', ''),

        'total_pacientes': total_pacientes,
        'total_citas': total_citas,
        'total_grabaciones': total_grabaciones,
        'total_transcripciones': total_transcripciones,
        'total_triages': total_triages,

        'citas_pendientes': citas_pendientes,
        'citas_confirmadas': citas_confirmadas,
        'citas_rechazadas': citas_rechazadas,
        'citas_cambio_horario': citas_cambio_horario,

        'transcripciones_completadas': transcripciones_completadas,
        'transcripciones_pendientes': transcripciones_pendientes,
        'transcripciones_error': transcripciones_error,

        'triage_urgente': triage_urgente,
        'triage_alta': triage_alta,
        'triage_media': triage_media,
        'triage_baja': triage_baja,

        'duracion_total': duracion_total,

        'pacientes_recientes': pacientes_recientes,
        'citas_recientes': citas_recientes,
        'grabaciones_recientes': grabaciones_recientes,
        'triages_recientes': triages_recientes,

        'fecha_actual': timezone.localtime(),
    }

    return render(
        request,
        'reportes/inicio.html',
        contexto
    )

@login_required
def exportar_excel(request):

    es_administrador = (
        request.user.is_superuser
        or request.user.is_staff
    )

    pacientes = Paciente.objects.all()
    citas = SolicitudCita.objects.all()
    grabaciones = AudioGrabacion.objects.all()
    transcripciones = Transcripcion.objects.all()
    clasificaciones = ClasificacionTriage.objects.all()

    if not es_administrador:
        pacientes = pacientes.filter(usuario=request.user)
        citas = citas.filter(usuario=request.user)
        grabaciones = grabaciones.filter(usuario=request.user)
        transcripciones = transcripciones.filter(usuario=request.user)
        clasificaciones = clasificaciones.filter(
            transcripcion__usuario=request.user
        )

    fecha_inicio = parse_date(
        request.GET.get('fecha_inicio', '')
    )

    fecha_fin = parse_date(
        request.GET.get('fecha_fin', '')
    )

    if fecha_inicio:
        pacientes = pacientes.filter(
            fecha_registro__date__gte=fecha_inicio
        )
        citas = citas.filter(
            fecha_creacion__date__gte=fecha_inicio
        )
        grabaciones = grabaciones.filter(
            fecha_grabacion__date__gte=fecha_inicio
        )
        transcripciones = transcripciones.filter(
            fecha_creacion__date__gte=fecha_inicio
        )
        clasificaciones = clasificaciones.filter(
            fecha_clasificacion__date__gte=fecha_inicio
        )

    if fecha_fin:
        pacientes = pacientes.filter(
            fecha_registro__date__lte=fecha_fin
        )
        citas = citas.filter(
            fecha_creacion__date__lte=fecha_fin
        )
        grabaciones = grabaciones.filter(
            fecha_grabacion__date__lte=fecha_fin
        )
        transcripciones = transcripciones.filter(
            fecha_creacion__date__lte=fecha_fin
        )
        clasificaciones = clasificaciones.filter(
            fecha_clasificacion__date__lte=fecha_fin
        )

    libro = Workbook()

    # Hoja de resumen
    hoja = libro.active
    hoja.title = 'Resumen'

    hoja.append(['TRIAGEVOZ - REPORTE GENERAL'])
    hoja.append(['Fecha de generación', timezone.localtime().strftime('%d/%m/%Y %H:%M')])
    hoja.append([])
    hoja.append(['MÓDULO', 'TOTAL'])

    resumen = [
        ['Pacientes', pacientes.count()],
        ['Citas', citas.count()],
        ['Grabaciones', grabaciones.count()],
        ['Transcripciones', transcripciones.count()],
        ['Clasificaciones Triage', clasificaciones.count()],
    ]

    for fila in resumen:
        hoja.append(fila)

    # Estilo del encabezado
    for celda in hoja[4]:
        celda.font = Font(bold=True, color='FFFFFF')
        celda.fill = PatternFill(
            start_color='2563EB',
            end_color='2563EB',
            fill_type='solid'
        )

    hoja.column_dimensions['A'].width = 30
    hoja.column_dimensions['B'].width = 25

    # Hoja de pacientes
    pacientes_hoja = libro.create_sheet('Pacientes')
    pacientes_hoja.append([
        'Nombre',
        'Edad',
        'Sexo',
        'Motivo de consulta',
        'Fecha de registro'
    ])

    for paciente in pacientes:
        pacientes_hoja.append([
            paciente.nombre_completo,
            paciente.edad,
            paciente.sexo,
            paciente.motivo_consulta,
            paciente.fecha_registro.strftime('%d/%m/%Y %H:%M')
        ])

    # Hoja de citas
    citas_hoja = libro.create_sheet('Citas')
    citas_hoja.append([
        'Usuario',
        'Fecha solicitada',
        'Estado',
        'Motivo'
    ])

    for cita in citas:
        citas_hoja.append([
            cita.usuario.username,
            cita.fecha_solicitada.strftime('%d/%m/%Y %H:%M'),
            cita.estado,
            cita.motivo
        ])

    # Hoja de grabaciones
    audios_hoja = libro.create_sheet('Grabaciones')
    audios_hoja.append([
        'Nombre',
        'Paciente',
        'Usuario',
        'Duración (segundos)',
        'Fecha'
    ])

    for audio in grabaciones:
        audios_hoja.append([
            audio.nombre,
            audio.paciente.nombre_completo,
            audio.usuario.username,
            audio.duracion,
            audio.fecha_grabacion.strftime('%d/%m/%Y %H:%M')
        ])

    # Hoja de transcripciones
    transcripciones_hoja = libro.create_sheet('Transcripciones')
    transcripciones_hoja.append([
        'Grabación',
        'Paciente',
        'Estado',
        'Idioma',
        'Duración de procesamiento',
        'Texto'
    ])

    for transcripcion in transcripciones:
        transcripciones_hoja.append([
            transcripcion.audio.nombre,
            transcripcion.audio.paciente.nombre_completo,
            transcripcion.get_estado_display(),
            transcripcion.idioma,
            transcripcion.duracion_procesamiento,
            transcripcion.texto
        ])

    # Hoja de Triage
    triage_hoja = libro.create_sheet('Triage')
    triage_hoja.append([
        'Paciente',
        'Nivel de prioridad',
        'Motivo',
        'Observaciones',
        'Responsable',
        'Fecha de clasificación'
    ])

    for triage in clasificaciones:
        triage_hoja.append([
            triage.transcripcion.audio.paciente.nombre_completo,
            triage.get_nivel_prioridad_display(),
            triage.motivo,
            triage.observaciones,
            triage.usuario_responsable.username if triage.usuario_responsable else 'No asignado',
            triage.fecha_clasificacion.strftime('%d/%m/%Y %H:%M')
        ])

    # Aplicar formato a todas las hojas
    for hoja_actual in libro.worksheets:

        hoja_actual.freeze_panes = 'A2'
        hoja_actual.auto_filter.ref = hoja_actual.dimensions

        for celda in hoja_actual[1]:
            celda.font = Font(bold=True, color='FFFFFF')
            celda.fill = PatternFill(
                start_color='1E3A8A',
                end_color='1E3A8A',
                fill_type='solid'
            )
            celda.alignment = Alignment(
                horizontal='center',
                vertical='center'
            )

        for columna in hoja_actual.columns:
            letra = get_column_letter(columna[0].column)
            ancho = max(
                len(str(celda.value or ''))
                for celda in columna
            )
            hoja_actual.column_dimensions[letra].width = min(
                max(ancho + 3, 15),
                45
            )

    respuesta = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )

    respuesta['Content-Disposition'] = (
        'attachment; filename="reporte_triagevoz.xlsx"'
    )

    libro.save(respuesta)

    return respuesta
