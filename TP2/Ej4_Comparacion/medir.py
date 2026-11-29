import csv
import os
import platform
import sys
import tempfile
import time

BASE = os.path.dirname(os.path.abspath(__file__))
TP2 = os.path.dirname(BASE)
for carpeta in ["EJ1_Aproximacion_sahni", os.path.join("EJ1_Aproximacion_sahni", "auxiliar"),
                "Ej2_Algoritmos_Aproximados", "Ej3_Algoritmos_Randomizados", ""]:
    sys.path.insert(0, os.path.join(TP2, carpeta))

_directorio = os.getcwd()
with tempfile.TemporaryDirectory() as _tmp:
    os.chdir(_tmp)
    from mochila_aproximada import mochila_aproximada
    os.chdir(_directorio)

from mochila_sahni import sahni, calcular_cotas_superiores
from mochila_randomizada import mochila_randomizada
from mochila_backtracking import mochila_backtracking
from tp1_referencia import mochila_greedy

TAMANIOS = [10, 22, 100, 200, 500, 1000, 2000]
K_SAHNI = 1
EPSILONS = [0.5, 0.1]
ITERACIONES, K_RAND, SEMILLA = 200, 4, 1
LIMITE_CELDAS = 40_000_000
REPETICIONES = 5
CARPETA_SETS = os.path.join(BASE, "sets")
CARPETA_RES = os.path.join(BASE, "resultados")


def leer_set(n):
    with open(os.path.join(CARPETA_SETS, f"mochila{n}.txt")) as arch:
        capacidad = int(arch.readline())
        items = []
        for linea in arch:
            if linea.strip():
                peso, benef = linea.strip().split(",")
                items.append((int(peso), int(benef)))
    return capacidad, items


def medir(funcion):
    inicio = time.perf_counter()
    resultado = funcion()
    t = time.perf_counter() - inicio
    repeticiones = 1
    if t < 0.5:
        for _ in range(REPETICIONES - 1):
            inicio = time.perf_counter()
            funcion()
            t = min(t, time.perf_counter() - inicio)
            repeticiones += 1
    return resultado, t, repeticiones


def beneficio(resultado):
    return resultado[0] if isinstance(resultado, tuple) else resultado


def escribir(nombre, encabezado, filas):
    with open(os.path.join(CARPETA_RES, nombre), "w", newline="") as arch:
        escritor = csv.writer(arch)
        escritor.writerow(encabezado)
        escritor.writerows(filas)


def main():
    os.makedirs(CARPETA_RES, exist_ok=True)
    tiempos, calidad = [], []

    for n in TAMANIOS:
        cap, items = leer_set(n)
        pesos = [p for p, _ in items]
        benefs = [b for _, b in items]

        algoritmos = [(f"Sahni (k={K_SAHNI})", lambda: sahni(items, cap, K_SAHNI))]
        for eps in EPSILONS:
            if n ** 3 / eps <= LIMITE_CELDAS:
                algoritmos.append((f"FPTAS (eps={eps})", lambda eps=eps: mochila_aproximada(cap, items, eps)))
        algoritmos.append(("Randomizado", lambda: mochila_randomizada(cap, items, ITERACIONES, K_RAND, SEMILLA)))

        for nombre, funcion in algoritmos:
            resultado, t, reps = medir(funcion)
            tiempos.append([nombre, n, beneficio(resultado), f"{t:.9f}", reps])
            print(f"n={n:>5}  {nombre:<16} beneficio={beneficio(resultado):>7}  t={t:.6f} s", flush=True)

        optimo = mochila_backtracking(cap, pesos, benefs)[0]
        u1, u2 = calcular_cotas_superiores(items, cap)
        calidad.append([n, optimo, mochila_greedy(cap, items), u1, u2])

    encabezado = ["algoritmo", "n", "beneficio", "tiempo_s", "repeticiones"]
    escribir("tiempos_tp2.csv", encabezado, tiempos)
    escribir("optimo_y_cotas.csv",
             ["n", "optimo", "greedy", "cota_relajacion_lineal", "cota_martello_toth"], calidad)
    with open(os.path.join(CARPETA_RES, "entorno_tp2.txt"), "w") as arch:
        arch.write(f"Python {platform.python_version()} | {platform.platform()}\n")
    print("Resultados en resultados/")


if __name__ == "__main__":
    main()
