from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.views.decorators.csrf import ensure_csrf_cookie
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages

from citas.models import SolicitudCita
from pacientes.models import Paciente


# ==========================================
# INICIAR SESION
# ==========================================

@ensure_csrf_cookie
def iniciar_sesion(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        usuario = authenticate(
            request,
            username=username,
            password=password
        )

        if usuario is not None:

            login(request, usuario)

            if usuario.is_staff:
                return redirect('panel_administracion')

            return redirect('panel')

        messages.error(
            request,
            'Usuario o contraseña incorrectos.'
        )

    return render(request, 'usuarios/login.html')


# ==========================================
# REGISTRO DE USUARIOS
# ==========================================

def registro(request):

    if request.method == 'POST':

        username = request.POST.get('username', '').strip()
        first_name = request.POST.get('first_name', '').strip()
        email = request.POST.get('email', '').strip()
        password1 = request.POST.get('password1', '')
        password2 = request.POST.get('password2', '')

        if not all([
            username,
            first_name,
            email,
            password1,
            password2
        ]):

            messages.error(
                request,
                'Todos los campos son obligatorios.'
            )

        elif User.objects.filter(username=username).exists():

            messages.error(
                request,
                'Ese nombre de usuario ya existe.'
            )

        elif password1 != password2:

            messages.error(
                request,
                'Las contraseñas no coinciden.'
            )

        else:

            try:

                User.objects.create_user(
                    username=username,
                    first_name=first_name,
                    email=email,
                    password=password1
                )

                messages.success(
                    request,
                    'Tu cuenta fue creada correctamente. Ya puedes iniciar sesión.'
                )

                return redirect('login')

            except Exception:

                messages.error(
                    request,
                    'No fue posible crear la cuenta. Inténtalo nuevamente.'
                )

    return render(request, 'usuarios/registro.html')


# ==========================================
# CERRAR SESION
# ==========================================

def cerrar_sesion(request):

    logout(request)

    return redirect('login')


# ==========================================
# PANEL DE USUARIO
# ==========================================

@login_required
def panel_principal(request):

    if request.user.is_staff:
        return redirect('panel_administracion')

    return render(request, 'panel/principal.html')


# ==========================================
# PANEL DE ADMINISTRACION
# ==========================================

@login_required
def panel_administracion(request):

    if not request.user.is_staff:
        return redirect('panel')

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.views.decorators.csrf import ensure_csrf_cookie
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages

from citas.models import SolicitudCita
from pacientes.models import Paciente


# ==========================================
# INICIAR SESION
# ==========================================

@ensure_csrf_cookie
def iniciar_sesion(request):

    # Si ya inició sesión, no mostrar nuevamente el login
    if request.user.is_authenticated:

        if request.user.is_staff:
            return redirect('panel_administracion')

        return redirect('panel')

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        usuario = authenticate(
            request,
            username=username,
            password=password
        )

        if usuario is not None:

            login(request, usuario)

            if usuario.is_staff:
                return redirect('panel_administracion')

            return redirect('panel')

        messages.error(
            request,
            'Usuario o contraseña incorrectos.'
        )

    return render(request, 'usuarios/login.html')


# ==========================================
# REGISTRO DE USUARIOS
# ==========================================

def registro(request):

    if request.method == 'POST':

        username = request.POST.get('username', '').strip()
        first_name = request.POST.get('first_name', '').strip()
        email = request.POST.get('email', '').strip()
        password1 = request.POST.get('password1', '')
        password2 = request.POST.get('password2', '')

        if not all([
            username,
            first_name,
            email,
            password1,
            password2
        ]):

            messages.error(
                request,
                'Todos los campos son obligatorios.'
            )

        elif User.objects.filter(username=username).exists():

            messages.error(
                request,
                'Ese nombre de usuario ya existe.'
            )

        elif password1 != password2:

            messages.error(
                request,
                'Las contraseñas no coinciden.'
            )

        else:

            try:

                User.objects.create_user(
                    username=username,
                    first_name=first_name,
                    email=email,
                    password=password1
                )

                messages.success(
                    request,
                    'Tu cuenta fue creada correctamente. Ya puedes iniciar sesión.'
                )

                return redirect('login')

            except Exception:

                messages.error(
                    request,
                    'No fue posible crear la cuenta. Inténtalo nuevamente.'
                )

    return render(request, 'usuarios/registro.html')


# ==========================================
# CERRAR SESION
# ==========================================

def cerrar_sesion(request):

    logout(request)

    return redirect('login')


# ==========================================
# PANEL DE USUARIO
# ==========================================

@login_required
def panel_principal(request):

    if request.user.is_staff:
        return redirect('panel_administracion')

    return render(request, 'panel/principal.html')


# ==========================================
# PANEL DE ADMINISTRACION
# ==========================================

@login_required
def panel_administracion(request):

    if not request.user.is_staff:
        return redirect('panel')

    # --------------------------------------
    # PACIENTES
    # --------------------------------------

    pacientes = Paciente.objects.filter(
        usuario=request.user
    )

    # --------------------------------------
    # CITAS
    # --------------------------------------

    total_citas = SolicitudCita.objects.count()

    pendientes = SolicitudCita.objects.filter(
        estado='Pendiente'
    ).count()

    confirmadas = SolicitudCita.objects.filter(
        estado='Confirmada'
    ).count()

    rechazadas = SolicitudCita.objects.filter(
        estado='Rechazada'
    ).count()

    citas_recientes = SolicitudCita.objects.select_related(
        'usuario'
    ).all()[:8]

    # --------------------------------------
    # CONTEXTO DEL PANEL
    # --------------------------------------

    contexto = {

        # Pacientes
        'total_pacientes': pacientes.count(),

        'pacientes_recientes': pacientes[:5],

        # Reconocimiento de voz
        'total_audios': 0,

        # Transcripciones
        'total_transcripciones': 0,

        # Alertas de triage
        'total_alertas': 0,

        # Citas
        'total_citas': total_citas,

        'pendientes': pendientes,

        'confirmadas': confirmadas,

        'rechazadas': rechazadas,

        'citas_recientes': citas_recientes,
    }

    return render(
        request,
        'administracion/panel.html',
        contexto
    )
    # --------------------------------------
    # PACIENTES
    # --------------------------------------

    pacientes = Paciente.objects.filter(
        usuario=request.user
    )

    # --------------------------------------
    # CITAS
    # --------------------------------------

    total_citas = SolicitudCita.objects.count()

    pendientes = SolicitudCita.objects.filter(
        estado='Pendiente'
    ).count()

    confirmadas = SolicitudCita.objects.filter(
        estado='Confirmada'
    ).count()

    rechazadas = SolicitudCita.objects.filter(
        estado='Rechazada'
    ).count()

    citas_recientes = SolicitudCita.objects.select_related(
        'usuario'
    ).all()[:8]

    # --------------------------------------
    # CONTEXTO DEL PANEL
    # --------------------------------------

    contexto = {

        # Pacientes
        'total_pacientes': pacientes.count(),

        'pacientes_recientes': pacientes[:5],

        # Reconocimiento de voz
        'total_audios': 0,

        # Transcripciones
        'total_transcripciones': 0,

        # Alertas de triage
        'total_alertas': 0,

        # Citas
        'total_citas': total_citas,

        'pendientes': pendientes,

        'confirmadas': confirmadas,

        'rechazadas': rechazadas,

        'citas_recientes': citas_recientes,
    }

    return render(
        request,
        'administracion/panel.html',
        contexto
    )
# ==========================================
# LISTA DE USUARIOS
# ==========================================

@login_required
def lista_usuarios(request):

    if not request.user.is_staff:
        return redirect('panel')

    usuarios = User.objects.all().order_by('-date_joined')

    contexto = {
        'usuarios': usuarios,
        'total_usuarios': usuarios.count(),
        'administradores': usuarios.filter(is_staff=True).count(),
        'activos': usuarios.filter(is_active=True).count(),
        'inactivos': usuarios.filter(is_active=False).count(),
    }

    return render(
        request,
        'usuarios/lista.html',
        contexto
    )