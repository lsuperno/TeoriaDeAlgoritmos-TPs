# Problema 4 – Comparación con los algoritmos del TP1

## Requisitos

Python 3.10 o superior. Para correr las mediciones y los gráficos se requieren `numpy` y `matplotlib`:

```bash
pip install numpy matplotlib
```

La carpeta tiene que estar dentro de `TP2/`, junto a los otros ejercicios: `medir.py` importa el código de `EJ1_Aproximacion_sahni`, `Ej2_Algoritmos_Aproximados` y `Ej3_Algoritmos_Randomizados`.

Los tiempos de los algoritmos del TP1 no se vuelven a ejecutar: son los publicados en el informe del TP1 y están en `datos_tp1/tiempos_tp1.csv`.

## Instrucciones de ejecución

Parado dentro de la carpeta `TP2/Ej4_Comparacion/`:

### Medir los algoritmos del TP2

Ejecuta Sahni (`k = 1`), el FPTAS (`ε = 0.5` y `ε = 0.1`) y el randomizado (`K = 200`, `k = 4`, semilla 1) sobre los sets de `sets/`, y calcula el óptimo y las cotas superiores. Genera `resultados/tiempos_tp2.csv` y `resultados/optimo_y_cotas.csv`:

```bash
python medir.py
```

### Generar los gráficos

Lee los tiempos del TP1 y los resultados anteriores, y genera los gráficos en `graficos/` y los ajustes en `resultados/ajustes.txt`:

```bash
python graficos.py
```

### Regenerar los sets de datos (opcional, ya están en `sets/`)

```bash
python generar_sets.py
```
