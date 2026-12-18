"""
--------------------------------------------------------------------------------
[BT - EJERCICIO 9] Coloreo de Boquita (Optimizacion)
--------------------------------------------------------------------------------
Dado un grafo no dirigido G = (V, E) donde cada vertice v tiene un peso
positivo w(v), se desea pintar cada vertice con uno de 4 colores: Azul,
Amarillo, Rojo o Blanco, de forma que ningun par de vertices adyacentes
comparta color.

Pintar un vertice de Azul o Amarillo tiene penalidad 0; pintarlo de Rojo o
Blanco suma una penalidad igual a w(v). Implementar un algoritmo por
backtracking que obtenga un 4-coloreo valido que minimice la suma total de
penalidades (o devuelva None si el grafo no es 4-coloreable).

Ejemplo: En un triangulo (A-B-C) con pesos A: 10, B: 5, C: 2, el optimo pinta
A de Azul (0), B de Amarillo (0) y C de Rojo (2), logrando penalidad minima 2.

"""

"""
planteo:


"""

def coloreo_boquita(grafo, pesos):
    if not grafo or not pesos:
        return None
    vertices = grafo.obtener_vertices()
    vacios = {v: [0, ""] for v in vertices}
    sol, _ = _bt(grafo, vertices, pesos, 0, vacios, 0, None, 0)
    return sol

def _bt(grafo, vertices, pesos, indice, sol_parcial, suma_parcial, sol_optima, suma_optima):
    if sol_optima is None and _es_4coloreable(grafo, sol_parcial):
        sol_optima = sol_parcial.copy()
        suma_optima = suma_parcial

    if sol_optima is not None and suma_parcial >= suma_optima:
        # si ya pasó, no a a poder ser mejor
        return sol_optima, suma_optima

    if indice == len(vertices):
        if suma_parcial < suma_optima:
            return sol_parcial.copy(), suma_parcial
        else:
            return sol_optima, suma_optima

    vertice = vertices[indice]
    # tengo 4 opciones: le pongo azul o amarillo. o le pongo rojo o blanco
    AZUL = [0, "A"]
    AMARILLO = [0, "M"]
    ROJO = [pesos[vertice], "R"]
    BLANCO = [pesos[vertice], "B"]

    # azul
    sol_parcial[vertice] = AZUL
    sol_optima, suma_optima = _bt(grafo, vertices, pesos, indice+1, sol_parcial, suma_parcial, sol_optima, suma_optima)

    # amarillo
    sol_parcial[vertice] = AMARILLO
    sol_optima, suma_optima = _bt(grafo, vertices, pesos, indice+1, sol_parcial, suma_parcial, sol_optima, suma_optima)

    # rojo
    sol_parcial[vertice] = ROJO
    sol_optima, suma_optima = _bt(grafo, vertices, pesos, indice+1, sol_parcial, suma_parcial + pesos[vertice], sol_optima, suma_optima)

    # blanco
    sol_parcial[vertice] = BLANCO
    sol_optima, suma_optima = _bt(grafo, vertices, pesos, indice+1, sol_parcial, suma_parcial + pesos[vertice], sol_optima, suma_optima)

    # si o si tiene que estar coloreado, y si no es 4col- termina devolviendo None
    return sol_optima, suma_optima


def _es_4coloreable(grafo, sol_parcial):
    colores = {v: v[1] for v in sol_parcial}

    for v in grafo.obtener_vertices():
        for ady in grafo.adyacentes(v):
            if colores[v] == colores[ady]:
                return False

    return True

