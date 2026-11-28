
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Paciente


@login_required
def lista_pacientes(request):

    pacientes = Paciente.objects.filter(
        usuario=request.user
    )

    return render(
        request,
        'pacientes/lista.html',
        {'pacientes': pacientes}
    )


@login_required
def crear_paciente(request):

    if request.method == 'POST':

        nombre = request.POST.get('nombre_completo', '').strip()
        edad = request.POST.get('edad', '').strip()
        sexo = request.POST.get('sexo', '').strip()
        motivo = request.POST.get('motivo_consulta', '').strip()

        if not all([nombre, edad, sexo, motivo]):
            messages.error(request, 'Completa todos los campos.')

        else:
            try:
                edad_numero = int(edad)

                if edad_numero < 0 or edad_numero > 120:
                    messages.error(request, 'Ingresa una edad válida.')

                elif sexo not in ['Masculino', 'Femenino', 'Otro']:
                    messages.error(request, 'Selecciona un sexo válido.')

                else:
                    Paciente.objects.create(
                        usuario=request.user,
                        nombre_completo=nombre,
                        edad=edad_numero,
                        sexo=sexo,
                        motivo_consulta=motivo
                    )

                    messages.success(
                        request,
                        'El paciente fue registrado correctamente.'
                    )

                    return redirect('lista_pacientes')

            except ValueError:
                messages.error(request, 'La edad debe ser un número válido.')

    return render(request, 'pacientes/crear.html')
