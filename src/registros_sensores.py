"""Registros técnicos del flujómetro FMI100 tomados del datasheet.

Tarea 3 del curso Lenguajes Interpretados: mapeo de la hoja de
especificaciones del sensor a diccionarios de Python.
"""

FLUJOMETRO = {
    "modelo": "FMI100",
    "tipo": "Flujómetro electromagnético",
    "unidad_medida": "L/min",
    "proceso": "Destiladora de bioetanol",
    "rangos": {
        "lectura_minima": 0.0,
        "lectura_maxima": 50.0,
        "zona_optima": [12.0, 18.0],
    },
    "umbrales_control": {
        "limite_inferior": 12.0,
        "limite_superior": 18.0,
        "limite_critico": 25.0,
    },
    "seguridad": {
        "max_iteraciones_lote": 50,
        "descarto_superior_sostenido": 25.0,
        "causa_descarto": "Turbulencia destructiva",
    },
}

AJUSTES_VALVULA = {
    "apertura_entrada": 1.5,
    "estabilidad_optima": 0.1,
    "cierre_compuerta": 2.0,
}


def resumen_registro():
    """Devuelve un diccionario corto con los datos que consume el controlador."""
    return {
        "modelo": FLUJOMETRO["modelo"],
        "zona_optima": FLUJOMETRO["rangos"]["zona_optima"],
        "limite_critico": FLUJOMETRO["umbrales_control"]["limite_critico"],
        "max_ciclos": FLUJOMETRO["seguridad"]["max_iteraciones_lote"],
    }


if __name__ == "__main__":
    print("Registro del flujómetro:", resumen_registro())
