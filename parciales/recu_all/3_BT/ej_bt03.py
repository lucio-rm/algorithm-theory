"""

--------------------------------------------------------------------------------
[BT - EJERCICIO 3] Independent Set Relajado Maximo
--------------------------------------------------------------------------------
Dado un grafo no dirigido G = (V, E) y un entero no negativo K, un Independent
Set Relajado es un subconjunto de vertices S tal que existen a lo sumo K aristas
en el grafo que tengan ambos extremos dentro de S. (Recordar que si dos vertices
adyacentes estan en S, esa arista cuenta 1 sola vez, no 2).

Implementar un algoritmo por backtracking que obtenga un Independent Set
Relajado de tamanio maximo.

Ejemplo: En un triangulo (A-B-C) con K = 0, el maximo tiene tamanio 1. Con
K = 1, el maximo tiene tamanio 2 (por ejemplo, {A, B}). Con K = 2, sigue siendo
2 (porque tomar los 3 vertices genera 3 aristas internas).

"""

"""
planteo:


"""

def max_independent_set(G, K):
    if not G:
        return []

    solucion = _bt(G, K, G.obtener_vertices(), 0, 0, set(), set())

    return list(solucion)

def _bt(grafo, K, vertices, indice, relajacion, sol_parcial, sol_optima):

    if indice == len(vertices):
        # ya no hay mas vertices por investigar.
        if len(sol_parcial) > len(sol_optima):
            return sol_parcial[:] # una copia de la solucion parcial porque puede seguir mejorando.
        else:
            return sol_optima
    else:
        # poda de optimalidad
        # si ni poniendo todos los vertices que quedan, no llego a la sol_optima, ni cubro esta rama
        contador = len(vertices[indice:])
        if len(sol_parcial) + contador <= sol_optima:
            return sol_optima

    # ahora, voy a tener branches de manera que: o pongo el vertice y me fijo si es adyacente a alguno ya puesto, o no.
    vertice = vertices[indice]
    for ady in grafo.adyacentes(vertice):
        if ady in sol_parcial:
            relajacion += 1

    if relajacion > K:
        # si poner ese vertice, me hace concha K, no lo pongo.
        return _bt(grafo, K, indice+1, relajacion, sol_parcial, sol_optima)

    # pongo el vertice
    sol_optima = _bt(grafo, K, indice+1, relajacion, sol_parcial.add(vertice), sol_optima)

    # deshago (backtracking)
    for ady in grafo.adyacentes(vertice):
        if ady in sol_parcial:
            relajacion -= 1

    sol_optima = _bt(grafo, K, indice+1, relajacion, sol_parcial.remove(vertice), sol_optima)

    return sol_optima




# no me termina de convencer el poner sol_optima = recursion
# y arriba de eso, hacer el backtracking (y no crear 2 variables distintas, de ramaA o ramaB). pero al ser copias, creo que estaba bien.
# osea me acuerdo hacer el profesor algo asi, y de ahi me copie.












# CORRECCION:


def max_is_relajado(G, K):
    if not G:
        return []
    vertices = G.obtener_vertices()
    return list(_bt_isr(G, K, vertices, 0, 0, set(), set()))

def _bt_isr(grafo, K, vertices, indice, relajacion, sol_parcial, sol_optima):
    # 1. Poda de optimalidad (MAX)
    if len(sol_parcial) + (len(vertices) - indice) <= len(sol_optima):
        return sol_optima

    # 2. Caso base
    if indice == len(vertices):
        if len(sol_parcial) > len(sol_optima):
            return sol_parcial.copy()
        return sol_optima

    v = vertices[indice]
    nuevas = sum(1 for ady in grafo.adyacentes(v) if ady in sol_parcial)

    # 3. Rama 1: incluir v (poda de factibilidad: no pasar K)
    if relajacion + nuevas <= K:
        sol_parcial.add(v)
        sol_optima = _bt_isr(grafo, K, vertices, indice + 1, relajacion + nuevas, sol_parcial, sol_optima)
        sol_parcial.remove(v)

    # 4. Rama 2: no incluir v (relajacion sigue intacto)
    sol_optima = _bt_isr(grafo, K, vertices, indice + 1, relajacion, sol_parcial, sol_optima)
    return sol_optima


