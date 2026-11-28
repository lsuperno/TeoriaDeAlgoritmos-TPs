"""
Mide tiempos y resultados de Sahni (k=1), cotas superiores (U1 y U2) y optimo exacto.
Guarda resultados/resultados_sahni.csv y graficos/sahni_tiempos.png.

Uso:
    python graficadora.py
"""

import csv
import os
import time

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from auxiliar.mochila_backtracking import mochila_backtracking
from mochila_sahni import calcular_cotas_superiores, sahni

TAMANIOS = [20, 50, 100, 200, 400, 600, 800, 1000, 1500, 2000, 2500, 3000, 4000, 5000]
K = 1

DIR_BASE = os.path.dirname(os.path.abspath(__file__))
CARPETA_SETS = os.path.join(DIR_BASE, "sets")
CARPETA_RES = os.path.join(DIR_BASE, "resultados")
CARPETA_GRAF = os.path.join(DIR_BASE, "graficos")


def leer_set(ruta: str) -> tuple[list[tuple[int, int]], int]:
    """Lee un archivo mochilaN.txt y devuelve (items, capacidad)."""
    items = []
    with open(ruta, "r", encoding="utf-8") as arch:
        capacidad = int(arch.readline().strip())
        for linea in arch:
            peso, benef = linea.strip().split(",")
            items.append((int(peso), int(benef)))
    return items, capacidad


def medir_sahni(
    items: list[tuple[int, int]], capacidad: int, k: int
) -> tuple[float, int]:
    """Corre Sahni una vez y devuelve (tiempo, beneficio)."""
    inicio = time.perf_counter()
    beneficio, _ = sahni(items, capacidad, k)
    return time.perf_counter() - inicio, beneficio


def ajustar_teorica(ns: list[int], tiempos: list[float], k: int) -> tuple[float, float]:
    """Ajusta t = c * n^(k+1) por cuadrados minimos y devuelve (c, R^2)."""
    t = np.array(tiempos, dtype=float)
    f = np.array([n ** (k + 1) for n in ns], dtype=float)
    c = float(np.sum(t * f) / np.sum(f * f))
    r2 = 1.0 - float(np.sum((t - c * f) ** 2) / np.sum((t - t.mean()) ** 2))
    return c, r2


def graficar(ns: list[int], tiempos: list[float], c: float, r2: float, k: int) -> None:
    """Guarda el grafico de tiempo medido vs. curva teorica."""
    xs = np.linspace(min(ns), max(ns), 300)
    plt.figure(figsize=(8, 4.8))
    plt.plot(ns, tiempos, "o-", label="Tiempo medido")
    plt.plot(xs, c * (xs ** (k + 1)), "--", label=f"Teórica O(n^{k + 1})")
    plt.xlabel("Cantidad de items (n)")
    plt.ylabel("Tiempo de ejecución (s)")
    plt.title(f"Algoritmo de Sahni (k = {k})")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(CARPETA_GRAF, "sahni_tiempos.png"), dpi=150)
    plt.close()


def main() -> None:
    os.makedirs(CARPETA_RES, exist_ok=True)
    os.makedirs(CARPETA_GRAF, exist_ok=True)

    filas = []
    for n in TAMANIOS:
        items, capacidad = leer_set(os.path.join(CARPETA_SETS, f"mochila{n}.txt"))

        tiempo, benef_sahni = medir_sahni(items, capacidad, K)
        u1, u2 = calcular_cotas_superiores(items, capacidad)
        optimo, _ = mochila_backtracking(
            capacidad, [p for p, _ in items], [b for _, b in items]
        )

        error_pct = ((optimo - benef_sahni) / optimo) * 100

        filas.append(
            (n, capacidad, benef_sahni, optimo, u2, u1, round(error_pct, 4), tiempo)
        )
        print(
            f"n={n:<4} Sahni={benef_sahni:<7} Opt={optimo:<7} U2={u2:<7} U1={u1:<7} t={tiempo:.6f}s"
        )

    ruta_csv = os.path.join(CARPETA_RES, "resultados_sahni.csv")
    with open(ruta_csv, "w", newline="", encoding="utf-8") as arch:
        writer = csv.writer(arch)
        writer.writerow(
            [
                "n",
                "capacidad",
                "sahni",
                "optimo",
                "u2_martello_toth",
                "u1_relajacion_lineal",
                "error_relativo_pct",
                "tiempo_s",
            ]
        )
        writer.writerows(filas)

    ns = [f[0] for f in filas]
    tiempos = [f[7] for f in filas]
    c, r2 = ajustar_teorica(ns, tiempos, K)
    graficar(ns, tiempos, c, r2, K)


if __name__ == "__main__":
    main()
