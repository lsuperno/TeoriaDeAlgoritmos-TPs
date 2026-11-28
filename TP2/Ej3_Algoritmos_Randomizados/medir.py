"""Mide tiempos y calidad. Escribe los resultados en resultados/*.csv"""
import statistics
import time

from mochila_randomizada import leer_mochila, mochila_randomizada
from cotas import cota_relajacion_lineal, cota_martello_toth
from tp1_referencia import mochila_greedy, mochila_pd_tradicional, mochila_pd_valor_rapida
from generar_sets import TAMANOS_TIEMPO, TAMANOS_CALIDAD, INSTANCIAS_POR_TAMANO

ITERACIONES = 200
K = 4
REPETICIONES = 5
MAX_N_PD_MATRIZ = 300      # la matriz del TP1 (W+1)x(n+1) con W=50n
MAX_N_OPTIMO = 800         # optimo con la PD de un arreglo


def tiempo(funcion, repeticiones):
    muestras = []
    resultado = None
    inicio = 0.0
    for _ in range(repeticiones):
        inicio = time.perf_counter()
        resultado = funcion()
        muestras.append(time.perf_counter() - inicio)
    return statistics.median(muestras), resultado


def medir_tiempos():
    filas = ["n,capacidad,t_greedy,t_random,t_pd,beneficio_greedy,beneficio_random,beneficio_optimo,cota_relajacion_lineal,cota_martello_toth,iteraciones,k"]
    capacidad = 0
    elementos = []
    t_g = t_r = t_pd = 0.0
    b_g = b_r = 0
    b_opt = ""
    t_pd_texto = ""
    for n in TAMANOS_TIEMPO:
        capacidad, elementos = leer_mochila("sets/mochila%i.txt" % n)
        t_g, b_g = tiempo(lambda: mochila_greedy(capacidad, elementos), REPETICIONES)
        t_r, resultado = tiempo(lambda: mochila_randomizada(capacidad, elementos, ITERACIONES, K, 1), REPETICIONES)
        b_r = resultado[0]
        t_pd_texto = ""
        b_opt = ""
        if n <= MAX_N_PD_MATRIZ:
            t_pd, b_opt = tiempo(lambda: mochila_pd_tradicional(capacidad, elementos), 3)
            t_pd_texto = "%.6f" % t_pd
        elif n <= MAX_N_OPTIMO:
            b_opt = mochila_pd_valor_rapida(capacidad, elementos)
        filas.append("%i,%i,%.6f,%.6f,%s,%i,%i,%s,%i,%i,%i,%i" % (n, capacidad, t_g, t_r, t_pd_texto, b_g, b_r, b_opt, cota_relajacion_lineal(capacidad, elementos), cota_martello_toth(capacidad, elementos), ITERACIONES, K))
        print(filas[-1], flush=True)
    with open("resultados/tiempos.csv", "w") as arch:
        arch.write("\n".join(filas) + "\n")


def medir_calidad():
    filas = ["n,instancia,optimo,greedy,random,ratio_greedy,ratio_random,cota_relajacion_lineal,cota_martello_toth"]
    capacidad = 0
    elementos = []
    optimo = b_g = b_r = 0
    for n in TAMANOS_CALIDAD:
        for s in range(INSTANCIAS_POR_TAMANO):
            capacidad, elementos = leer_mochila("sets/calidad/mochila%i_s%i.txt" % (n, s))
            optimo = mochila_pd_valor_rapida(capacidad, elementos)
            b_g = mochila_greedy(capacidad, elementos)
            b_r = mochila_randomizada(capacidad, elementos, ITERACIONES, K, s)[0]
            assert b_g <= b_r <= optimo
            filas.append("%i,%i,%i,%i,%i,%.6f,%.6f,%i,%i" % (n, s, optimo, b_g, b_r, b_g / optimo, b_r / optimo, cota_relajacion_lineal(capacidad, elementos), cota_martello_toth(capacidad, elementos)))
    with open("resultados/calidad.csv", "w") as arch:
        arch.write("\n".join(filas) + "\n")


def medir_barrido_iteraciones():
    filas = ["n,iteraciones,k,ratio_medio,ratio_minimo,aciertos_optimo,t_medio"]
    valores_iter = [1, 5, 10, 50, 200, 1000]
    opt = {}
    ratios = []
    tiempos = []
    aciertos = 0
    capacidad = 0
    elementos = []
    t = 0.0
    b = 0
    for n in [100, 400]:
        for s in range(INSTANCIAS_POR_TAMANO):
            capacidad, elementos = leer_mochila("sets/calidad/mochila%i_s%i.txt" % (n, s))
            opt[(n, s)] = mochila_pd_valor_rapida(capacidad, elementos)
        for it in valores_iter:
            ratios = []
            tiempos = []
            aciertos = 0
            for s in range(INSTANCIAS_POR_TAMANO):
                capacidad, elementos = leer_mochila("sets/calidad/mochila%i_s%i.txt" % (n, s))
                t, resultado = tiempo(lambda: mochila_randomizada(capacidad, elementos, it, K, s), 1)
                b = resultado[0]
                ratios.append(b / opt[(n, s)])
                tiempos.append(t)
                if b == opt[(n, s)]:
                    aciertos += 1
            filas.append("%i,%i,%i,%.6f,%.6f,%i,%.6f" % (n, it, K, statistics.mean(ratios), min(ratios), aciertos, statistics.mean(tiempos)))
            print(filas[-1], flush=True)
    with open("resultados/barrido_iteraciones.csv", "w") as arch:
        arch.write("\n".join(filas) + "\n")


def medir_semillas():
    """Repite el randomizado con 10 semillas distintas sobre cada set de calidad chico, para
    ver cuanto cambia el resultado segun la semilla."""
    filas = ["n,instancia,optimo,greedy,random_min,random_media,random_max,semillas_que_llegan_al_optimo"]
    capacidad = 0
    elementos = []
    optimo = b_g = 0
    resultados = []
    for n in [10, 20, 50]:
        for s in range(INSTANCIAS_POR_TAMANO):
            capacidad, elementos = leer_mochila("sets/calidad/mochila%i_s%i.txt" % (n, s))
            optimo = mochila_pd_valor_rapida(capacidad, elementos)
            b_g = mochila_greedy(capacidad, elementos)
            resultados = [mochila_randomizada(capacidad, elementos, ITERACIONES, K, semilla)[0] for semilla in range(10)]
            filas.append("%i,%i,%i,%i,%i,%.1f,%i,%i" % (n, s, optimo, b_g, min(resultados), statistics.mean(resultados), max(resultados), sum(1 for r in resultados if r == optimo)))
    with open("resultados/semillas.csv", "w") as arch:
        arch.write("\n".join(filas) + "\n")


def main():
    medir_semillas()
    medir_calidad()
    medir_barrido_iteraciones()
    medir_tiempos()


if __name__ == "__main__":
    main()
