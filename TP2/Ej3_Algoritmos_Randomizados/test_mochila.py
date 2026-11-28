"""Validacion contra fuerza bruta en instancias chicas (n = 12):
  - la PD tradicional (TP1), la PD de un arreglo y la fuerza bruta dan el mismo optimo
  - el Greedy cumple la garantia 1/2
  - el randomizado devuelve una mochila valida, con Greedy <= randomizado <= optimo
  - las cotas cumplen optimo <= Martello y Toth <= relajacion lineal"""
import random

from cotas import cota_martello_toth, cota_relajacion_lineal
from mochila_randomizada import mochila_randomizada
from tp1_referencia import mochila_greedy, mochila_pd_tradicional, mochila_pd_valor_rapida

CANTIDAD_INSTANCIAS = 150
TAMANO = 12


def generar_instancia(n, semilla):
    generador = random.Random(semilla)
    elementos = [(generador.randint(1, 200), generador.randint(1, 1000)) for _ in range(n)]
    capacidad = sum(peso for peso, _ in elementos) // 2
    return capacidad, elementos


def fuerza_bruta(capacidad, elementos):
    n = len(elementos)
    mejor = 0
    peso = 0
    beneficio = 0
    for mascara in range(1 << n):
        peso = sum(elementos[i][0] for i in range(n) if mascara >> i & 1)
        if peso <= capacidad:
            beneficio = sum(elementos[i][1] for i in range(n) if mascara >> i & 1)
            if beneficio > mejor:
                mejor = beneficio
    return mejor


def main():
    capacidad = 0
    elementos = []
    optimo = greedy = beneficio = 0
    solucion = []
    for semilla in range(CANTIDAD_INSTANCIAS):
        capacidad, elementos = generar_instancia(TAMANO, semilla)
        optimo = fuerza_bruta(capacidad, elementos)
        assert mochila_pd_tradicional(capacidad, elementos) == optimo
        assert mochila_pd_valor_rapida(capacidad, elementos) == optimo
        greedy = mochila_greedy(capacidad, elementos)
        assert 2 * greedy >= optimo
        beneficio, solucion = mochila_randomizada(capacidad, elementos, 50, 3, semilla)
        assert greedy <= beneficio <= optimo
        assert sum(elementos[i][0] for i in solucion) <= capacidad
        assert sum(elementos[i][1] for i in solucion) == beneficio
        assert len(set(solucion)) == len(solucion)
        assert optimo <= cota_martello_toth(capacidad, elementos) <= cota_relajacion_lineal(capacidad, elementos)
    print("tests ok (%i instancias de %i elementos)" % (CANTIDAD_INSTANCIAS, TAMANO))


if __name__ == "__main__":
    main()
