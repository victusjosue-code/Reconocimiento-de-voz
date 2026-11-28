from faster_whisper import WhisperModel
from django.conf import settings
import os
import time


_modelo = None


def obtener_modelo():

    global _modelo

    if _modelo is None:

        nombre_modelo = getattr(
            settings,
            'WHISPER_MODEL_SIZE',
            'base'
        )

        _modelo = WhisperModel(
            nombre_modelo,
            device='cpu',
            compute_type='int8'
        )

    return _modelo


def transcribir_archivo(ruta_audio):

    if not os.path.exists(ruta_audio):
        raise FileNotFoundError(
            'No se encontró el archivo de audio.'
        )

    modelo = obtener_modelo()

    inicio = time.time()

    segmentos, informacion = modelo.transcribe(
        ruta_audio,
        language='es',
        beam_size=5,
        vad_filter=True
    )

    texto = ' '.join(
        segmento.text.strip()
        for segmento in segmentos
    )

    duracion = time.time() - inicio

    return {
        'texto': texto.strip(),
        'idioma': informacion.language,
        'duracion': round(duracion, 2)
    }