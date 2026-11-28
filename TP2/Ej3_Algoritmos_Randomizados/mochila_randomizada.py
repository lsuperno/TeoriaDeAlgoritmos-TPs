"""
TP2 - Problema 3: algoritmo randomizado (Monte Carlo) para el problema de la mochila.

Idea: "Sahni randomizado". Sahni (1975) prueba TODOS los subconjuntos de hasta k elementos
como parte inicial de la mochila y completa cada uno con greedy: O(n^(k+1)). Aca se sortean
`iteraciones` subconjuntos iniciales (de tamano 1 a k) en vez de probarlos todos.

Uso:  python3 mochila_randomizada.py sets/mochila100.txt [iteraciones] [k] [semilla]

Formato del set (el mismo de crear_mochila.py del TP1):
    primera linea: capacidad
    siguientes:    peso,beneficio
"""

import random
import sys


def leer_mochila(nombre):
    with open(nombre) as arch:
        capacidad = int(arch.readline())
        elementos = []
        for linea in arch:
            peso, beneficio = linea.strip().split(",")
            elementos.append((int(peso), int(beneficio)))
    return capacidad, elementos


def ordenar_por_ratio(elementos):
    """Devuelve los indices de los elementos ordenados por beneficio/peso decreciente."""
    return sorted(range(len(elementos)), key=lambda i: elementos[i][1] / elementos[i][0], reverse=True)


def greedy_completo(capacidad, elementos, orden):
    """Greedy del TP1 (todo lo que entra por ratio, o el mejor elemento solo).
    Devuelve (beneficio, lista de indices elegidos)."""
    peso_actual = 0
    beneficio_total = 0
    elegidos = []
    mejor_indice = -1
    mejor_beneficio = 0

    for i in orden:
        peso, beneficio = elementos[i]
        if peso_actual + peso <= capacidad:
            peso_actual += peso
            beneficio_total += beneficio
            elegidos.append(i)
        if peso <= capacidad and beneficio > mejor_beneficio:
            mejor_beneficio = beneficio
            mejor_indice = i

    if mejor_beneficio > beneficio_total:
        beneficio_total = mejor_beneficio
        elegidos = [mejor_indice]
    return beneficio_total, elegidos


def completar_con_greedy(capacidad, elementos, orden, forzados):
    """Arranca con los elementos forzados y recorre el resto por ratio decreciente
    agregando los que entren. Devuelve (beneficio, marca[i] = True si esta adentro)."""
    marca = [False] * len(elementos)
    peso_actual = 0
    beneficio_total = 0

    for i in forzados:
        marca[i] = True
        peso_actual += elementos[i][0]
        beneficio_total += elementos[i][1]

    for i in orden:
        peso, beneficio = elementos[i]
        if not marca[i] and peso_actual + peso <= capacidad:
            marca[i] = True
            peso_actual += peso
            beneficio_total += beneficio

    return beneficio_total, marca


def mochila_randomizada(capacidad, elementos, iteraciones=200, k=4, semilla=None):
    """Devuelve (beneficio, lista de indices elegidos). Siempre es una mochila valida y
    nunca es peor que la del Greedy (se parte de su solucion)."""
    n = len(elementos)
    generador = random.Random(semilla)
    orden = ordenar_por_ratio(elementos)

    mejor_beneficio, mejor_solucion = greedy_completo(capacidad, elementos, orden)

    tamano_maximo = min(k, n)
    forzados = []
    peso_forzado = 0
    beneficio = 0
    marca = []
    mejor_marca = None

    for _ in range(iteraciones):
        tamano = generador.randint(1, tamano_maximo)
        forzados = generador.sample(range(n), tamano)
        peso_forzado = sum(elementos[i][0] for i in forzados)
        if peso_forzado <= capacidad:
            beneficio, marca = completar_con_greedy(capacidad, elementos, orden, forzados)
            if beneficio > mejor_beneficio:
                mejor_beneficio = beneficio
                mejor_marca = marca

    if mejor_marca is not None:
        mejor_solucion = [i for i in range(n) if mejor_marca[i]]
    return mejor_beneficio, mejor_solucion


def main():
    nombre = sys.argv[1] if len(sys.argv) > 1 else "sets/mochila100.txt"
    iteraciones = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    k = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    semilla = int(sys.argv[4]) if len(sys.argv) > 4 else None

    capacidad, elementos = leer_mochila(nombre)
    beneficio, elegidos = mochila_randomizada(capacidad, elementos, iteraciones, k, semilla)
    peso = sum(elementos[i][0] for i in elegidos)
    print(f"Capacidad de la mochila: {capacidad}")
    print(f"Beneficio obtenido: {beneficio}")
    print(f"Peso usado: {peso}")
    print(f"Elementos elegidos: {len(elegidos)}")


if __name__ == "__main__":
    main()
