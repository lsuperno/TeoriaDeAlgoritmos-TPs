"""
Logica del TP1 (Ej 2 Greedy y Ej 3A PD tradicional) para poder compararla con el
algoritmo randomizado. Diferencias con el codigo del TP1:
  - las funciones reciben (capacidad, elementos) ya cargados y no ejecutan nada al
    importarse (en el TP1 el main del greedy y crear_mochila(1000) corren al importar);
  - el Greedy incluye el ordenamiento dentro de la funcion, asi el tiempo medido es el
    O(n log n) completo;
  - la PD devuelve solo el valor optimo, sin reconstruir los elementos elegidos. El
    llenado de la matriz (W+1)x(n+1) es identico; la reconstruccion del TP1 es Theta(n)
    y no cambia los tiempos.

elementos = lista de tuplas (peso, beneficio)
"""


def mochila_greedy(capacidad, elementos):
    """Greedy con garantia 1/2 (TP1 Ej 2). Ordena por beneficio/peso, agrega todo lo que
    entra y devuelve el maximo entre eso y el mejor elemento individual."""
    ordenados = sorted(elementos, key=lambda x: x[1] / x[0], reverse=True)

    peso_actual = 0
    beneficio_total = 0
    for peso, beneficio in ordenados:
        if peso_actual + peso <= capacidad:
            peso_actual += peso
            beneficio_total += beneficio

    mejor_elemento = 0
    for peso, beneficio in ordenados:
        if peso <= capacidad:
            if beneficio > mejor_elemento:
                mejor_elemento = beneficio

    return max(beneficio_total, mejor_elemento)


def mochila_pd_tradicional(capacidad, elementos):
    """PD tradicional (TP1 Ej 3A): matriz[w][i] = maximo beneficio con capacidad w
    usando los primeros i elementos. O(n*W) en tiempo y en espacio."""
    n = len(elementos)
    matriz = [[0 for _ in range(n + 1)] for _ in range(capacidad + 1)]

    for i in range(1, n + 1):
        peso_actual, beneficio_actual = elementos[i - 1]
        for w in range(capacidad + 1):
            if peso_actual > w:
                matriz[w][i] = matriz[w][i - 1]
            else:
                no_incluir = matriz[w][i - 1]
                incluir = beneficio_actual + matriz[w - peso_actual][i - 1]
                matriz[w][i] = max(no_incluir, incluir)

    return matriz[capacidad][n]


def mochila_pd_valor_rapida(capacidad, elementos):
    """Misma PD pero con un solo arreglo de tamano W+1 (espacio O(W)). Se usa solo para
    obtener el optimo en instancias donde la matriz del TP1 no entra en memoria."""
    pd = [0] * (capacidad + 1)
    for peso, beneficio in elementos:
        for w in range(capacidad, peso - 1, -1):
            candidato = pd[w - peso] + beneficio
            if candidato > pd[w]:
                pd[w] = candidato
    return pd[capacidad]
