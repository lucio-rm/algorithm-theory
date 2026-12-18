"""

--------------------------------------------------------------------------------
[BT - EJERCICIO 8] Edge Bipartization Minimo
--------------------------------------------------------------------------------
Dado un grafo no dirigido G = (V, E), el problema de Edge Bipartization en su
version de optimizacion consiste en encontrar la menor cantidad posible de
aristas a eliminar del grafo de tal manera que el grafo resultante sea
bipartito.

Implementar un algoritmo por backtracking que devuelva la cantidad minima de
aristas a eliminar y cuales son dichas aristas. Pueden asumir implementada una
funcion es_bipartito(grafo) que devuelve True si el grafo es bipartito y False
en caso contrario (o bien implementarla aparte con BFS).

Ejemplo: En un triangulo (A-B, B-C, A-C) basta eliminar 1 arista cualquiera.
En un grafo completo K4 (4 vertices todos conectados entre si), la solucion
optima elimina 2 aristas (por ejemplo, (A,B) y (C,D), dejando un ciclo de 4).

"""

"""
planteo:


"""

def bipartization(grafo):
    if not grafo:
        return []

    return _bt(grafo, grafo.obtener_vertices(), 0, [], None, set()) if not None else [] # puede no poder ser bipartito.

def _bt(grafo, vertices, indice, sol_parcial, sol_optima, descartadas):
    if sol_optima is None and _es_bipartito(grafo, sol_parcial):
        sol_optima = sol_parcial[:] # si no hay sol_optima y sol_parcial es bipartito, saco una foto.

    if sol_optima is not None and len(sol_optima) < len(sol_parcial):
        return sol_optima # si sigue la rama, solo va a empeorar

    if indice == len(vertices):
        if len(sol_parcial) < len(sol_optima):
            return sol_parcial[:]
        else:
            return sol_optima

    vertice = vertices[indice]

    # por cada arista, ady que tenga, tengo una rama posible. de eliminar esa, o no.
    
    for ady in grafo.adyacentes(vertice):
        if [vertice, ady] in descartadas or [ady, vertice] in descartadas:
            continue # ya esta cubierto

        sol_parcial.append([vertice, ady])
        descartadas.add([vertice, ady])
        descartadas.add([ady, vertice])
        
        sol_optima = _bt(grafo, vertices, indice+1, sol_parcial, sol_optima, descartadas)

        # backtracking
        sol_parcial.pop()
        descartadas.delete([vertice, ady])
        descartadas.delete([ady, vertice])


    # no puede haber otra rama de no poner al vertice, porque sino irian aristas por no cubrir
    return sol_optima

from collections import deque

def _es_bipartito(grafo, conjunto):
    aux = grafo
    for u, v in conjunto:
        if not aux.estan_unidos(v, u): # si ya elimine la otra arista (porque es no dirigido)
            continue
        
        aux.eliminar_arista(u, v)


    colores = {}
    origen = aux.obtener_vertice_aleatorio()
    cola = deque([origen])
    colores[origen] = 0
    
    while cola:
        vertice = cola.popleft()
        for ady in aux.adyacentes(vertice):
            if ady not in colores:
                cola.append(ady)
                colores[ady] = 1 - colores[vertice]

            else:
                if colores[ady] == colores[vertice]:
                    return False

    return True
