"""Sistema de control del flujo de la destiladora de bioetanol.

Escenario 4: flujómetro electromagnético FMI100 (caudal en litros por minuto).
Módulo consolidado de las tareas 2 y 3 del curso Lenguajes Interpretados,
normalizado bajo el estándar PEP 8.
"""

# Parámetros físicos del proceso (unidad: L/min)
CAUDAL_INICIAL = 10.0
MAX_CICLOS = 50
LIM_CRITICO = 25.0
LIM_INFERIOR = 12.0
LIM_SUPERIOR = 18.0

AJUSTE_APERTURA = 1.5
AJUSTE_ESTABLE = 0.1
AJUSTE_CIERRE = 2.0


def controlar_ciclo(caudal):
    """Evalúa el caudal de un ciclo y devuelve la acción y el nuevo valor.

    accion: "descartar", "abrir_valvula", "zona_optima" o "cerrar_compuerta".
    """
    if caudal > LIM_CRITICO:
        return "descartar", caudal
    if caudal < LIM_INFERIOR:
        return "abrir_valvula", caudal + AJUSTE_APERTURA
    if caudal <= LIM_SUPERIOR:
        return "zona_optima", caudal + AJUSTE_ESTABLE
    return "cerrar_compuerta", caudal - AJUSTE_CIERRE


def ejecutar_proceso():
    """Recorre los ciclos de control del lote y muestra cada decisión."""
    caudal = CAUDAL_INICIAL
    print("=" * 55)
    print("INICIO DE PROCESO — ESCENARIO 4")
    print(f"Caudal inicial: {caudal:.2f} L/min | Lote: {MAX_CICLOS} ciclos")
    print("=" * 55)

    for ciclo in range(1, MAX_CICLOS + 1):
        accion, nuevo_caudal = controlar_ciclo(caudal)
        print(f"\n[{ciclo:2d}/{MAX_CICLOS}] Caudal: {caudal:.2f} L/min")

        if accion == "descartar":
            print("    VALIDACIÓN: lote descartado por turbulencia destructiva")
            print("    PROCESO DETENIDO")
            return
        if accion == "abrir_valvula":
            print("    ↗ Ajuste: abriendo electroválvula de entrada (+1.5 L/min)")
        elif accion == "zona_optima":
            print("    Ajuste: caudal en zona óptima (+0.1 L/min)")
        else:
            print("    ↘ Ajuste: cerrando compuerta por exceso de flujo (-2.0 L/min)")

        caudal = nuevo_caudal

    print("\n" + "=" * 55)
    print("PROCESO CONCLUIDO: 50 ciclos completados")
    print(f"    Caudal final: {caudal:.2f} L/min")
    print("=" * 55)


if __name__ == "__main__":
    ejecutar_proceso()
