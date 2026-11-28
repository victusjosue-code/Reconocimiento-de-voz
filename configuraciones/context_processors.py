
from .models import PreferenciasUsuario


def preferencias_globales(request):

    tema = 'claro'

    if request.user.is_authenticated:

        preferencias, creada = PreferenciasUsuario.objects.get_or_create(
            usuario=request.user
        )

        tema = preferencias.tema

    return {
        'tema_usuario': tema,
    }
