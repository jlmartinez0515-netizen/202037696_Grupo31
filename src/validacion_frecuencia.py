"""Validación de frecuencia de la red para el inversor solar (Escenario 4).

Versión iterativa normalizada a PEP 8; sustituye la función recursiva de la
Tarea 4. Banda segura: 59.5 a 60.5 Hz (red de Colombia, frecuencia de 60 Hz).
"""

import timeit

BANDA_MINIMA = 59.5
BANDA_MAXIMA = 60.5
MENSAJE_DESFASE = "DESFASE DETECTADO EN EL INVERSOR SOLAR"


def validar_frecuencia_red(frecuencias_nodo):
    """Valida que todas las lecturas estén en el rango seguro 59.5–60.5 Hz."""
    for frecuencia in frecuencias_nodo:
        if frecuencia < BANDA_MINIMA or frecuencia > BANDA_MAXIMA:
            print(MENSAJE_DESFASE)
            return False
    return True


def medir_rendimiento():
    """Mide el tiempo de la versión iterativa con el módulo timeit."""
    historial_freq = [60.1, 59.9, 60.0, 59.6, 60.4] * 800
    promedio_ms = timeit.timeit(
        lambda: validar_frecuencia_red(historial_freq),
        number=1000,
    ) * 1000
    print(f"Promedio por ejecución: {promedio_ms:.3f} ms")
    print(f"Resultado de validación: {validar_frecuencia_red(historial_freq)}")


if __name__ == "__main__":
    medir_rendimiento()
