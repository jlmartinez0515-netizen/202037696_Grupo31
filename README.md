# 202037696_Grupo31 — Lenguajes Interpretados (Tarea 5)

Proyecto integrador del curso **Lenguajes Interpretados** (código 202037696, Grupo 31).
El repositorio consolida los módulos desarrollados en las tareas 2, 3 y 4 bajo el
estándar de estilo PEP 8 y deja registrados los cambios con Git.

- Estudiante: José Luis Martínez Nieto
- Asesor: Juan Manuel Aldana Porras
- Programa: Ingeniería Electrónica, ECBTI, Universidad Nacional Abierta y a Distancia (UNAD)
- Repositorio: https://github.com/jlmartinez0515-netizen/202037696_Grupo31

## Estructura del repositorio

```
202037696_Grupo31/
├── README.md
├── src/
│   ├── control_destiladora.py   # Tareas 2 y 3: control de caudal (flujómetro FMI100)
│   ├── registros_sensores.py     # Tarea 3: datos del datasheet en diccionarios
│   └── validacion_frecuencia.py  # Tarea 4: validación de frecuencia (versión iterativa)
├── notebooks/
│   └── medicion_rendimiento.ipynb  # Mediciones timeit en Google Colab
└── evidencias/
    ├── foro_roles.png            # Captura: asignación de roles en el foro
    ├── commits_contributors.png  # Captura: Insights > Contributors de GitHub
    └── coevaluacion_grupo.png    # Captura: réplica al repositorio de otro grupo
```

## Requisitos

- Python 3.12 o superior.
- No se requieren librerías externas: las mediciones usan el módulo `timeit` incluido en Python.
- El cuaderno de `notebooks/` se abre en Google Colab.

## Ejecución local

```bash
python src/control_destiladora.py
python src/registros_sensores.py
python src/validacion_frecuencia.py
```

## Contexto técnico

- Escenario de planta: destiladora de bioetanol con flujómetro electromagnético FMI100
  (caudal en L/min; zona óptima 12–18 L/min; límite crítico 25 L/min; máximo 50 ciclos por lote).
- Validación de frecuencia del inversor solar: banda segura 59.5–60.5 Hz (red de Colombia, 60 Hz).
- La versión recursiva de la validación fue sustituida por un bucle iterativo; en Colab el
  tiempo bajó de aproximadamente 1.38 ms a 0.062 ms por ejecución.
