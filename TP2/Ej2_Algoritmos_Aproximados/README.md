# Problema 2 — Algoritmo Aproximado (esquema arbitrariamente bueno)

## Requisitos

Python 3.10 o superior. Para generar los gráficos (`graficos.py`) se requiere `matplotlib`:

```bash
pip install matplotlib
```

El generador de instancias `crear_mochila.py` se encuentra un nivel arriba de esta carpeta (en `TP2/`), y es importado por `generar_sets.py` y `mochila_aproximada.py`.

## Instrucciones de ejecución

Parado dentro de la carpeta `TP2/Ej2_Algoritmos_Aproximados/`:

### Prueba individual

Ejecuta el algoritmo sobre una instancia de tamaño `n` con un `ε` dado, mostrando la capacidad, el beneficio obtenido, los items elegidos y el tiempo. Ambos parámetros son opcionales (por defecto `n = 100` y `ε = 0.25`):

```bash
python mochila_aproximada.py 100 0.25
```

Lee `mochila{n}.txt` de la carpeta actual y, si no existe, lo genera con `crear_mochila`.

### Medir tiempos y comparar con el óptimo

Lee los 5 sets guardados en `sets/` (n = 10, 20, 50, 100 y 200), ejecuta el algoritmo para ε = 0.9, 0.5, 0.25 y 0.1, calcula el óptimo por programación dinámica exacta y genera `resultados/resultados_aproximado.csv`. La combinación n = 200, ε = 0.1 se omite porque la tabla no entra en memoria:

```bash
python medir.py
```

### Generar los gráficos

Lee `resultados/resultados_aproximado.csv` (por lo que debe correrse después de `medir.py`) y genera en `graficos/`:

- `tiempo_vs_n.png`: tiempo medido y curva teórica c·n³/ε.
- `tiempo_vs_inv_epsilon.png`: tiempo en función de 1/ε.
- `cociente_vs_epsilon.png`: cociente aproximado/óptimo contra la cota 1 − ε.

```bash
python graficos.py
```

### Regenerar los sets de datos (opcional, ya están en `sets/`)

Genera las instancias con una semilla fija por tamaño, por lo que se obtienen siempre los mismos sets:

```bash
python generar_sets.py
```
