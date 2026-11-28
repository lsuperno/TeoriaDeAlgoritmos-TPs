"""Cotas superiores para la mochila 0/1 (vistas en clase, Aproximacion I):
  - relajacion lineal (Dantzig): se completa con una fraccion del elemento critico
  - Martello y Toth (1990): el elemento critico entra entero (sacando lugar con el anterior)
    o no entra (y se rellena con una fraccion del siguiente); se toma el maximo de ambas.
elementos = lista de (peso, beneficio)."""
import math


def elemento_critico(capacidad, elementos):
    """Devuelve (orden, s, peso_prefijo, beneficio_prefijo). s es la posicion (en orden)
    del primer elemento que no entra; s = n si entran todos."""
    orden = sorted(range(len(elementos)), key=lambda i: elementos[i][1] / elementos[i][0], reverse=True)
    peso_prefijo = 0
    beneficio_prefijo = 0
    s = 0
    while s < len(orden) and peso_prefijo + elementos[orden[s]][0] <= capacidad:
        peso_prefijo += elementos[orden[s]][0]
        beneficio_prefijo += elementos[orden[s]][1]
        s += 1
    return orden, s, peso_prefijo, beneficio_prefijo


def cota_relajacion_lineal(capacidad, elementos):
    orden, s, peso_prefijo, beneficio_prefijo = elemento_critico(capacidad, elementos)
    if s == len(orden):
        return beneficio_prefijo
    restante = capacidad - peso_prefijo
    peso_s, beneficio_s = elementos[orden[s]]
    return beneficio_prefijo + math.floor(restante * beneficio_s / peso_s)


def cota_martello_toth(capacidad, elementos):
    orden, s, peso_prefijo, beneficio_prefijo = elemento_critico(capacidad, elementos)
    n = len(orden)
    if s == n:
        return beneficio_prefijo
    restante = capacidad - peso_prefijo
    peso_s, beneficio_s = elementos[orden[s]]
    # U0: el critico NO entra -> se rellena con fraccion del siguiente
    u0 = beneficio_prefijo
    if s + 1 < n:
        peso_sig, benef_sig = elementos[orden[s + 1]]
        u0 += math.floor(restante * benef_sig / peso_sig)
    # U1: el critico entra entero -> se libera lugar sacando fraccion del anterior
    if s >= 1:
        peso_ant, benef_ant = elementos[orden[s - 1]]
        u1 = beneficio_prefijo + math.floor(beneficio_s - (peso_s - restante) * benef_ant / peso_ant)
    else:
        u1 = 0  # el critico solo ya no entra: no puede estar en ninguna solucion
    return max(u0, u1)
