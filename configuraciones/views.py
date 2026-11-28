
from .models import PreferenciasUsuario
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError


# ==========================================
# INICIO DE CONFIGURACIONES
# ==========================================

@login_required
def configuracion_inicio(request):

    contexto = {
        'titulo': 'Configuraciones',
    }

    return render(
        request,
        'configuraciones/inicio.html',
        contexto
    )


# ==========================================
# PERFIL DE USUARIO
# ==========================================

@login_required
def perfil_usuario(request):

    usuario = request.user

    if request.method == 'POST':

        first_name = request.POST.get(
            'first_name', ''
        ).strip()

        last_name = request.POST.get(
            'last_name', ''
        ).strip()

        email = request.POST.get(
            'email', ''
        ).strip()

        if not first_name or not email:

            messages.error(
                request,
                'El nombre y el correo electrónico son obligatorios.'
            )

        elif User.objects.filter(
            email__iexact=email
        ).exclude(
            pk=usuario.pk
        ).exists():

            messages.error(
                request,
                'Ese correo electrónico ya está registrado.'
            )

        else:

            usuario.first_name = first_name
            usuario.last_name = last_name
            usuario.email = email

            usuario.save()

            messages.success(
                request,
                'Tu perfil se actualizó correctamente.'
            )

            return redirect('perfil_usuario')

    contexto = {
        'titulo': 'Mi perfil',
        'usuario': usuario,
    }

    return render(
        request,
        'configuraciones/perfil.html',
        contexto
    )


# ==========================================
# CAMBIAR CONTRASEÑA
# ==========================================

@login_required
def cambiar_contrasena(request):

    if request.method == 'POST':

        actual = request.POST.get(
            'password_actual', ''
        )

        nueva = request.POST.get(
            'password_nueva', ''
        )

        confirmar = request.POST.get(
            'password_confirmar', ''
        )

        if not actual or not nueva or not confirmar:

            messages.error(
                request,
                'Debes completar todos los campos.'
            )

        elif not request.user.check_password(actual):

            messages.error(
                request,
                'La contraseña actual es incorrecta.'
            )

        elif nueva != confirmar:

            messages.error(
                request,
                'Las contraseñas nuevas no coinciden.'
            )

        elif actual == nueva:

            messages.error(
                request,
                'La nueva contraseña debe ser diferente a la actual.'
            )

        else:

            try:

                validate_password(
                    nueva,
                    user=request.user
                )

                request.user.set_password(nueva)
                request.user.save()

                update_session_auth_hash(
                    request,
                    request.user
                )

                messages.success(
                    request,
                    'Tu contraseña se actualizó correctamente.'
                )

                return redirect('cambiar_contrasena')

            except ValidationError as errores:

                for error in errores.messages:

                    messages.error(
                        request,
                        error
                    )

            except Exception:

                messages.error(
                    request,
                    'No fue posible actualizar la contraseña.'
                )

    contexto = {
        'titulo': 'Seguridad y contraseña',
    }

    return render(
        request,
        'configuraciones/contrasena.html',
        contexto
    )

# ==========================================
# PREFERENCIAS DEL SISTEMA
# ==========================================

from .models import PreferenciasUsuario


@login_required
def preferencias_usuario(request):

    preferencias, creada = PreferenciasUsuario.objects.get_or_create(
        usuario=request.user
    )

    if request.method == 'POST':

        tema = request.POST.get('tema', '')

        if tema in [
            PreferenciasUsuario.TEMA_CLARO,
            PreferenciasUsuario.TEMA_OSCURO
        ]:

            preferencias.tema = tema
            preferencias.save()

            messages.success(
                request,
                'Tus preferencias se guardaron correctamente.'
            )

            return redirect('preferencias_usuario')

        else:

            messages.error(
                request,
                'La opción de tema seleccionada no es válida.'
            )

    contexto = {
        'titulo': 'Preferencias del sistema',
        'preferencias': preferencias,
    }

    return render(
        request,
        'configuraciones/preferencias.html',
        contexto
    )
