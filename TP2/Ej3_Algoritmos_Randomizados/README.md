# TP2 - Problema 3: algoritmo randomizado para la mochila

Lenguaje: Python 3 (probado con 3.13). Bibliotecas: matplotlib y numpy, solo para graficos y ajuste de curvas.

    pip install matplotlib numpy

## Ejecutar el algoritmo sobre un set

    python3 mochila_randomizada.py sets/mochila100.txt 200 4 1
    # argumentos: set, iteraciones K, tamano maximo k, semilla (opcionales)

## Reproducir todo el informe

    python3 generar_sets.py   # regenera sets/ (semilla fija, mismo criterio que crear_mochila.py)
    python3 medir.py               # tiempos, calidad, semillas, barrido de K y cotas -> resultados/*.csv (~1 min)
    python3 graficos.py            # graficos/*.png y resultados/ajustes_y_resumen.txt
    python3 seguimiento.py         # seguimiento de la seccion 3.3 -> resultados/seguimiento.txt
    python3 experimento_cache.py   # experimento de memoria de la seccion 3.7 -> resultados/experimento_cache.csv
    python3 test_mochila.py        # valida contra fuerza bruta (n=12)

Los tiempos absolutos cambian de una computadora a otra; los archivos de resultados/
corresponden a la maquina descripta en el informe (seccion 3.6).

## Archivos

- mochila_randomizada.py: el algoritmo (Sahni randomizado, Monte Carlo)
- tp1_referencia.py: Greedy (TP1 Ej 2) y PD tradicional (TP1 Ej 3A), misma logica que el TP1
- cotas.py: cotas superiores de relajacion lineal y de Martello y Toth
- generar_sets.py, medir.py, graficos.py, seguimiento.py, experimento_cache.py, test_mochila.py
- sets/: sets de datos; resultados/: CSV con los resultados de cada set; graficos/: figuras del informe
