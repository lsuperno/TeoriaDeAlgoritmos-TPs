"""Genera los sets del Problema 4 en los tamaños de la tabla comparativa del TP1, con el
criterio de crear_mochila.py (capacidad 50n, pesos 1..200, beneficios 1..1000) y semilla 2026 + n.

Los sets de n = 100, 200, 1000 y 2000 que genera son idénticos a los de
EJ1_Aproximacion_sahni/sets/; n = 10, 22 y 500 se generan con el mismo procedimiento.

Uso (desde TP2/Ej4_Comparacion):  python3 generar_sets.py
"""

import os
import random

TAMANIOS = [10, 22, 100, 200, 500, 1000, 2000]
CARPETA_SETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sets")


def main():
    os.makedirs(CARPETA_SETS, exist_ok=True)
    for n in TAMANIOS:
        generador = random.Random(2026 + n)
        with open(os.path.join(CARPETA_SETS, f"mochila{n}.txt"), "w") as arch:
            arch.write(f"{50 * n}\n")
            for _ in range(n):
                arch.write(f"{generador.randint(1, 200)},{generador.randint(1, 1000)}\n")
        print(f"Generado sets/mochila{n}.txt")


if __name__ == "__main__":
    main()
