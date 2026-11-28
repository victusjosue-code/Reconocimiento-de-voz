
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from usuarios import views


urlpatterns = [

    path('admin/', admin.site.urls),

    path('', include('usuarios.urls')),

    path(
        'panel/',
        views.panel_principal,
        name='panel'
    ),

    path(
        'administracion/',
        views.panel_administracion,
        name='panel_administracion'
    ),

    path(
        'administrador/',
        views.panel_administracion,
        name='administrador'
    ),

    path('pacientes/', include('pacientes.urls')),

    path('citas/', include('citas.urls')),

    path('audio/', include('audio.urls')),

    path('inteligencia/', include('inteligencia.urls')),

    path('triage/', include('triage.urls')),
    
    path('reportes/', include('reportes.urls')),

    path(
        'configuraciones/',
        include('configuraciones.urls')
    ),

]


if settings.DEBUG:

    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )

