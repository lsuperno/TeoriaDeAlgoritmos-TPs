"""Seguimiento de la seccion 3.3 sobre sets/seguimiento.txt. Repite, paso a paso y con la misma
semilla, el ciclo de mochila_randomizada (usa sus mismas funciones) para poder imprimir cada
iteracion. Al final verifica que el resultado sea igual al de mochila_randomizada.
Escribe la salida en resultados/seguimiento.txt."""
import random
from mochila_randomizada import leer_mochila, ordenar_por_ratio, greedy_completo, completar_con_greedy, mochila_randomizada

NOMBRES = "ABCD"


def escribir(lineas, texto):
    print(texto)
    lineas.append(texto)


def main():
    lineas = []
    capacidad, elementos = leer_mochila("sets/seguimiento.txt")
    K, k, semilla = 4, 2, 7
    n = len(elementos)
    generador = random.Random(semilla)
    orden = ordenar_por_ratio(elementos)
    escribir(lineas, "orden: %s" % [NOMBRES[i] for i in orden])
    mejor, sol = greedy_completo(capacidad, elementos, orden)
    escribir(lineas, "greedy: %i %s" % (mejor, [NOMBRES[i] for i in sol]))
    for it in range(1, K + 1):
        tamano = generador.randint(1, min(k, n))
        forzados = generador.sample(range(n), tamano)
        peso = sum(elementos[i][0] for i in forzados)
        if peso > capacidad:
            escribir(lineas, "iteracion %i: tamano %i, forzados %s, peso %i -> descartado" % (it, tamano, [NOMBRES[i] for i in forzados], peso))
            continue
        b, marca = completar_con_greedy(capacidad, elementos, orden, forzados)
        dentro = [NOMBRES[i] for i in range(n) if marca[i]]
        pt = sum(elementos[i][0] for i in range(n) if marca[i])
        nuevo = b > mejor
        if nuevo:
            mejor = b
        escribir(lineas, "iteracion %i: tamano %i, forzados %s, peso %i -> mochila %s, peso %i, beneficio %i%s, mejor %i" % (it, tamano, [NOMBRES[i] for i in forzados], peso, dentro, pt, b, " (nuevo mejor)" if nuevo else "", mejor))

    assert mochila_randomizada(capacidad, elementos, K, k, semilla)[0] == mejor
    escribir(lineas, "resultado final: %i (coincide con mochila_randomizada)" % mejor)
    with open("resultados/seguimiento.txt", "w") as arch:
        arch.write("\n".join(lineas) + "\n")


if __name__ == "__main__":
    main()
