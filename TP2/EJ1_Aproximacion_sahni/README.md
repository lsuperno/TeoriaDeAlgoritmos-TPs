# Problema 1 – Algoritmo Aproximado de Sahni

## Requisitos

Python 3.10 o superior. Para correr el script de mediciones y gráficos (`graficadora.py`) se requieren `numpy` y `matplotlib`:

```bash
pip install numpy matplotlib
```

## Instrucciones de ejecución

Parado dentro de la carpeta `TP2/EJ1_Aproximacion_sahni/`:

### Prueba individual interactiva

Genera una instancia de tamaño `n` ingresado por consola, ejecuta Sahni (`k = 1`) mostrando el beneficio aproximado y el tiempo, y luego calcula las cotas superiores:

```bash
python mochila_sahni.py
```

### Medir tiempos, comparar cotas y generar el gráfico

Lee los 14 sets ya guardados en `sets/` y genera `resultados/resultados_sahni.csv` y `graficos/sahni_tiempos.png`:

```bash
python graficadora.py
```

### Regenerar los sets de datos (opcional, ya están en `sets/`)

```bash
python generar_sets.py
```