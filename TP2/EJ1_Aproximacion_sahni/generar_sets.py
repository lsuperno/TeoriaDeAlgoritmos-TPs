"""
Generacion de los sets de datos para el Problema 1 (Algoritmo de Sahni).

Usa la funcion crear_mochila de la catedra y guarda los archivos en la carpeta sets/.

Uso (desde TP2/EJ1_Aproximacion_sahni):
    python generar_sets.py
"""

import os

from mochila_sahni import crear_mochila

TAMANIOS = [20, 50, 100, 200, 400, 600, 800, 1000, 1500, 2000, 2500, 3000, 4000, 5000]
DIR_BASE = os.path.dirname(os.path.abspath(__file__))
CARPETA_SETS = os.path.join(DIR_BASE, "sets")


def main() -> None:
    os.makedirs(CARPETA_SETS, exist_ok=True)
    carpeta_original = os.getcwd()
    os.chdir(CARPETA_SETS)
    try:
        for n in TAMANIOS:
            crear_mochila(n)
            print(f"Generado sets/mochila{n}.txt (n = {n}, C = {50 * n})")
    finally:
        os.chdir(carpeta_original)


if __name__ == "__main__":
    main()
