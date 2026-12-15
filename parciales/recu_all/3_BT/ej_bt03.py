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

    solucion = _bt(G, K, 0, 0, set(), set())

    return list(solucion)

def _bt(grafo, K, indice, relajacion, sol_parcial, sol_optima):
    vertices = grafo.obtener_vertices()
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
