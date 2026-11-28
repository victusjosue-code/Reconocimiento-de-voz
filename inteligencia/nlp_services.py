import re
from collections import Counter


# Palabras comunes que no aportan información relevante
PALABRAS_VACIAS = {
    'el', 'la', 'los', 'las', 'un', 'una', 'unos', 'unas',
    'de', 'del', 'al', 'a', 'ante', 'bajo', 'con', 'contra',
    'desde', 'en', 'entre', 'hacia', 'hasta', 'para', 'por',
    'según', 'sin', 'sobre', 'tras',
    'y', 'o', 'e', 'u', 'ni',
    'que', 'se', 'su', 'sus', 'es', 'son', 'ser', 'estar',
    'está', 'están', 'fue', 'han', 'hay', 'como', 'más',
    'muy', 'ya', 'no', 'sí', 'si', 'lo', 'le', 'les',
    'me', 'te', 'nos', 'mi', 'mis', 'tu', 'tus',
    'yo', 'él', 'ella', 'ellos', 'ellas',
    'esto', 'esta', 'este', 'estos', 'estas',
    'eso', 'esa', 'ese', 'aquello',
    'también', 'pero', 'porque', 'cuando', 'donde',
    'cómo', 'qué', 'quién', 'cual', 'cuál',
    'todo', 'todos', 'toda', 'todas',
    'tener', 'tiene', 'tienen', 'hacer', 'hace',
    'hay', 'puede', 'pueden'
}


TERMINOS_MEDICOS = {
    'dolor',
    'fiebre',
    'tos',
    'gripe',
    'resfriado',
    'cabeza',
    'cefalea',
    'migraña',
    'mareo',
    'mareos',
    'náusea',
    'náuseas',
    'vomito',
    'vómito',
    'diarrea',
    'estreñimiento',
    'abdomen',
    'abdominal',
    'pecho',
    'torax',
    'tórax',
    'garganta',
    'estómago',
    'estomago',
    'espalda',
    'pierna',
    'brazo',
    'rodilla',
    'presión',
    'presion',
    'presión arterial',
    'diabetes',
    'hipertensión',
    'hipertension',
    'asma',
    'alergia',
    'alergias',
    'infección',
    'infeccion',
    'inflamación',
    'inflamacion',
    'sangre',
    'sangrado',
    'herida',
    'medicamento',
    'medicamentos',
    'pastilla',
    'pastillas',
    'tratamiento',
    'síntoma',
    'síntomas',
    'sintoma',
    'sintomas',
    'diagnóstico',
    'diagnostico',
    'hospital',
    'clínica',
    'clinica',
    'médico',
    'medico',
    'doctora',
    'doctor',
    'paciente',
    'enfermedad',
    'respirar',
    'respiración',
    'respiracion',
    'corazón',
    'corazon',
    'pulso',
    'temperatura'
}


PALABRAS_POSITIVAS = {
    'bien',
    'bueno',
    'buena',
    'mejor',
    'mejora',
    'estable',
    'normal',
    'tranquilo',
    'tranquila',
    'sano',
    'sana',
    'saludable',
    'feliz',
    'contento',
    'contenta'
}


PALABRAS_NEGATIVAS = {
    'dolor',
    'grave',
    'mal',
    'malo',
    'mala',
    'peor',
    'empeora',
    'fiebre',
    'sangrado',
    'mareo',
    'mareos',
    'vómito',
    'vomito',
    'náusea',
    'náuseas',
    'diarrea',
    'dificultad',
    'problema',
    'problemas',
    'fuerte',
    'severo',
    'severa',
    'urgente'
}


def limpiar_texto(texto):
    """
    Limpia el texto y conserva caracteres
    importantes del español.
    """

    texto = texto.lower()

    texto = re.sub(
        r'[^a-záéíóúüñ\s]',
        ' ',
        texto
    )

    texto = re.sub(
        r'\s+',
        ' ',
        texto
    )

    return texto.strip()


def obtener_palabras(texto):
    """
    Divide el texto en palabras útiles.
    """

    texto_limpio = limpiar_texto(texto)

    palabras = texto_limpio.split()

    palabras_utiles = [
        palabra
        for palabra in palabras
        if len(palabra) > 2
        and palabra not in PALABRAS_VACIAS
    ]

    return palabras_utiles


def obtener_palabras_clave(texto, cantidad=10):
    """
    Obtiene las palabras más frecuentes
    de la transcripción.
    """

    palabras = obtener_palabras(texto)

    frecuencia = Counter(palabras)

    return [
        {
            'palabra': palabra,
            'frecuencia': frecuencia
        }
        for palabra, frecuencia in frecuencia.most_common(cantidad)
    ]


def detectar_terminos_medicos(texto):
    """
    Detecta términos médicos presentes
    en la transcripción.
    """

    texto_limpio = limpiar_texto(texto)

    encontrados = []

    for termino in TERMINOS_MEDICOS:

        termino_limpio = limpiar_texto(termino)

        if termino_limpio in texto_limpio:
            encontrados.append(termino)

    return sorted(encontrados)


def analizar_sentimiento(texto):
    """
    Realiza un análisis básico de sentimiento
    basado en palabras positivas y negativas.
    """

    palabras = obtener_palabras(texto)

    positivas = sum(
        1
        for palabra in palabras
        if palabra in PALABRAS_POSITIVAS
    )

    negativas = sum(
        1
        for palabra in palabras
        if palabra in PALABRAS_NEGATIVAS
    )

    if positivas > negativas:
        sentimiento = 'Positivo'

    elif negativas > positivas:
        sentimiento = 'Negativo'

    else:
        sentimiento = 'Neutral'

    return {
        'sentimiento': sentimiento,
        'positivas': positivas,
        'negativas': negativas
    }


def generar_resumen(texto, cantidad=3):
    """
    Genera un resumen sencillo seleccionando
    las oraciones más relevantes.
    """

    texto_limpio = texto.strip()

    if not texto_limpio:
        return ''

    oraciones = re.split(
        r'(?<=[.!?])\s+',
        texto_limpio
    )

    if len(oraciones) <= cantidad:
        return ' '.join(oraciones)

    palabras_clave = {
        item['palabra']
        for item in obtener_palabras_clave(
            texto_limpio,
            cantidad=15
        )
    }

    puntuadas = []

    for indice, oracion in enumerate(oraciones):

        palabras = obtener_palabras(oracion)

        coincidencias = sum(
            1
            for palabra in palabras
            if palabra in palabras_clave
        )

        puntuadas.append(
            (
                coincidencias,
                indice,
                oracion
            )
        )

    puntuadas.sort(
        reverse=True
    )

    seleccionadas = sorted(
        puntuadas[:cantidad],
        key=lambda elemento: elemento[1]
    )

    return ' '.join(
        elemento[2]
        for elemento in seleccionadas
    )


def analizar_texto(texto):
    """
    Ejecuta todo el análisis NLP.
    """

    if not texto or not texto.strip():
        return {
            'palabras_clave': [],
            'terminos_medicos': [],
            'sentimiento': {
                'sentimiento': 'Neutral',
                'positivas': 0,
                'negativas': 0
            },
            'resumen': ''
        }

    return {
        'palabras_clave': obtener_palabras_clave(texto),
        'terminos_medicos': detectar_terminos_medicos(texto),
        'sentimiento': analizar_sentimiento(texto),
        'resumen': generar_resumen(texto)
    }