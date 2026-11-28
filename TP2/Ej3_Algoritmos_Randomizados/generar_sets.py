"""Genera los sets de datos del Ej 3 del TP2 con el mismo criterio que crear_mochila.py del TP1:
capacidad = n*50, pesos en [1,200], beneficios en [1,1000]. Se usa semilla fija para poder reproducirlos.
  sets/mochilaN.txt               un set por tamano (para tiempos)
  sets/calidad/mochilaN_sS.txt    20 sets por tamano chico (para calidad promedio)
"""
import os
import random

TAMANOS_TIEMPO = [25, 50, 100, 150, 200, 300, 400, 800, 1600, 3200, 6400, 12800, 25600]
TAMANOS_CALIDAD = [10, 20, 50, 100, 200, 400]
INSTANCIAS_POR_TAMANO = 20


def escribir_set(ruta, n, semilla):
    generador = random.Random(semilla)
    with open(ruta, "w") as arch:
        arch.write(str(n * 50) + "\n")
        for _ in range(n):
            peso = generador.randint(1, 200)
            benef = generador.randint(1, 1000)
            arch.write(str(peso) + "," + str(benef) + "\n")


def main():
    os.makedirs("sets/calidad", exist_ok=True)
    for n in TAMANOS_TIEMPO:
        escribir_set("sets/mochila%i.txt" % n, n, 1000 + n)
    for n in TAMANOS_CALIDAD:
        for s in range(INSTANCIAS_POR_TAMANO):
            escribir_set("sets/calidad/mochila%i_s%i.txt" % (n, s), n, 100000 + n * 100 + s)


if __name__ == "__main__":
    main()
