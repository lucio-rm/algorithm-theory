"""

--------------------------------------------------------------------------------
[BT - EJERCICIO 5] Dominating Set Minimo
--------------------------------------------------------------------------------
Dado un grafo no dirigido G = (V, E), un Dominating Set es un subconjunto D de
vertices tal que todo vertice del grafo o bien pertenece a D, o bien es
adyacente a al menos un vertice de D.

Implementar un algoritmo por backtracking que obtenga un Dominating Set de
tamanio minimo. (Prestar especial atencion a como deshacer la cobertura de
vertices al retroceder en la recursion).

Ejemplo: En un camino A - B - C - D - E, el Dominating Set minimo tiene
tamanio 2 (por ejemplo, {B, D} o {B, E}).

"""

"""
planteo:


"""

def min_domitaing_set(G):
    if not G:
        return []

    solucion = _bt(G, G.obtener_vertices(), 0, set(), set())

def _bt(grafo, vertices, indice, sol_parcial, sol_optima):
    if indice == len(vertices):
        # ya recorrio todos los vertices, me fijo cual de las dos soluciones tiene menos vertices
        if len(sol_parcial) < len(sol_optima):
            return sol_parcial[:]
        else:
            return sol_optima

    vertice = vertices[indice]

    # o lo pongo, o no lo pongo.
    # si ya todos sus adyacentes estan cubiertos, no lo voy a poner
    pasa = True
    for ady in grafo.adyacentes(vertice):
        if ady in sol_parcial:
            pasa = False

    if pasa:
        # si ya esta cubierto, salteo
        return _bt(grafo, vertices, indice+1, sol_parcial, sol_optima)

    # si al menos uno de sus ady no estaba, esta la incertidumbre si me conviene meter a este, o no.
    # como busco el minimo (en el caso base), le mando mecha
    sol_optima = _bt(grafo, vertices, indice+1, sol_parcial.add(vertice), sol_optima)


    # backtracking
    sol_optima = _bt(grafo, vertices, indice+1, sol_parcial.delete(vertice), sol_optima)

    return sol_optima
