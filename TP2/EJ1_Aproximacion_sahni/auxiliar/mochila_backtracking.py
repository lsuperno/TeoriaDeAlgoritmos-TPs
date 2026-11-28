import sys

sys.setrecursionlimit(10000)


def cota_superior(idx: int, peso_acum: int, pesos: list[int], beneficios: list[int], capacidad: int) -> float:
    """Maximo beneficio alcanzable desde idx permitiendo fracciones."""
    cap_restante = capacidad - peso_acum
    cota = 0.0
    for i in range(idx, len(pesos)):
        if pesos[i] <= cap_restante:
            cota += beneficios[i]
            cap_restante -= pesos[i]
        else:
            cota += beneficios[i] * (cap_restante / pesos[i])
            break
    return cota


def bt(
    idx: int,
    peso_acum: int,
    benef_acum: int,
    seleccion: list[int],
    mejor: list,
    capacidad: int,
    pesos: list[int],
    beneficios: list[int],
) -> None:
    if idx == len(pesos):
        if benef_acum > mejor[0]:
            mejor[0] = benef_acum
            mejor[1] = seleccion.copy()
        return

    if benef_acum + cota_superior(idx, peso_acum, pesos, beneficios, capacidad) <= mejor[0]:
        return

    if peso_acum + pesos[idx] <= capacidad:
        seleccion.append(idx)
        bt(idx + 1, peso_acum + pesos[idx], benef_acum + beneficios[idx], seleccion, mejor, capacidad, pesos, beneficios)
        seleccion.pop()

    bt(idx + 1, peso_acum, benef_acum, seleccion, mejor, capacidad, pesos, beneficios)


def mochila_backtracking(capacidad: int, pesos: list[int], beneficios: list[int]) -> tuple[int, list[int]]:
    """Resuelve la mochila 0-1 de forma exacta mediante Backtracking."""
    n = len(pesos)
    orden = sorted(range(n), key=lambda i: beneficios[i] / pesos[i], reverse=True)
    pesos_ord = [pesos[i] for i in orden]
    beneficios_ord = [beneficios[i] for i in orden]

    mejor = [0, []]
    bt(0, 0, 0, [], mejor, capacidad, pesos_ord, beneficios_ord)

    items = sorted(orden[i] for i in mejor[1])
    return mejor[0], items
