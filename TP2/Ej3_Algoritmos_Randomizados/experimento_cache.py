"""Experimento de la seccion 3.7: costo de UNA pasada de completar_con_greedy por elemento,
recorriendo los elementos en el orden por rendimiento (saltando por la memoria) y con los
elementos reacomodados en memoria para que el recorrido sea contiguo. Mismo trabajo en ambos
casos. Escribe resultados/experimento_cache.csv"""
import statistics
import time

from mochila_randomizada import leer_mochila, ordenar_por_ratio, completar_con_greedy

TAMANOS = [800, 1600, 3200, 6400, 12800, 25600]
PASADAS = 100
REPETICIONES = 9


def ns_por_elemento(capacidad, elementos, orden):
    muestras = []
    inicio = 0.0
    for _ in range(REPETICIONES):
        inicio = time.perf_counter()
        for _ in range(PASADAS):
            completar_con_greedy(capacidad, elementos, orden, [0])
        muestras.append((time.perf_counter() - inicio) / PASADAS / len(elementos) * 1e9)
    return statistics.median(muestras)


def main():
    filas = ["n,ns_por_elemento_orden_ratio,ns_por_elemento_contiguo"]
    for n in TAMANOS:
        capacidad, elementos = leer_mochila("sets/mochila%i.txt" % n)
        orden = ordenar_por_ratio(elementos)
        contiguos = [elementos[i] for i in orden]
        saltos = ns_por_elemento(capacidad, elementos, orden)
        contiguo = ns_por_elemento(capacidad, contiguos, list(range(n)))
        filas.append("%i,%.1f,%.1f" % (n, saltos, contiguo))
        print(filas[-1])
    with open("resultados/experimento_cache.csv", "w") as arch:
        arch.write("\n".join(filas) + "\n")


if __name__ == "__main__":
    main()
