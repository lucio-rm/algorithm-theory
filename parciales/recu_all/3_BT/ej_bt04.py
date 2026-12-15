"""

--------------------------------------------------------------------------------
[BT - EJERCICIO 4] Vertex Cover Ponderado Minimo
--------------------------------------------------------------------------------
Dado un grafo no dirigido G = (V, E) donde cada vertice v tiene un peso
estrictamente positivo w(v) (recibido en un diccionario pesos[v]), un Vertex
Cover es un subconjunto de vertices S tal que toda arista del grafo tiene al
menos uno de sus extremos en S.

Implementar un algoritmo por backtracking que obtenga el Vertex Cover de suma
de pesos minima (devolviendo el conjunto de vertices elegido).

Ejemplo: En un camino A - B - C con pesos A: 10, B: 25, C: 10, el Vertex Cover
de menor cantidad de vertices es {B} (peso 25), pero el Vertex Cover de peso
minimo es {A, C} (peso 20).

"""

"""
planteo:


"""

def min_vc_ponderado(G, pesos):
    if not G:
        return []

    solucion = _bt(G, G.obtener_vertices(), pesos, 0, 0, set(), set())

    return list(solucion) if solucion is not None else []

def _bt(grafo, vertices, pesos, indice, suma_actual, sol_parcial, sol_optima):
    if indice == len(vertices):
        # llegué a recorrer todo, me fijo cuál hace una mayor suma ( y si cubre todo (osea, es un vertex cover) )
        cant_aristas = len(grafo.obtener_aristas())

        cant_parcial = _aristas_cubiertas(grafo, sol_parcial)
        cant_optima = _aristas_cubiertas(grafo, sol_optima)

        if cant_parcial != cant_aristas and cant_optima != cant_aristas:
            return None
        if cant_parcial != cant_aristas:
            return sol_optima
        if cant_optima != cant_aristas:
            return sol_parcial[:]

        suma_parcial = sum(sol_parcial)
        suma_optima = sum(sol_optima)
        if suma_parcial < suma_optima:
            return sol_parcial[:]
        else:
            return sol_optima

    vertice = vertices[indice]

    # 2 opciones: lo pongo o no. si lo pongo, tendría que sumar el peso, sino no.
    sol_optima = _bt(grafo, vertices, pesos, indice+1, suma_actual + pesos[vertice], sol_parcial.add(vertice), sol_optima)

    # backtracking
    sol_optima = _bt(grafo, vertices, pesos, indice+1, suma_actual - pesos[vertice], sol_parcial.delete(vertice), sol_optima)

    return sol_optima

def _aristas_cubiertas(grafo, conjunto):
    a_visitadas = set()
    for v in conjunto:
        for ady in grafo.adyacentes(v):
            if [v, ady] not in a_visitadas:
                a_visitadas.add([v, ady])
    return len(a_visitadas)



# en este, no se me ocurrieron podas. no se como podar
# también, no me estoy dando cuenta si estoy indicando bien que estoy buscando la minima suma, el cubrir todas las aristas, idk.
# osea, me quede con la mentalidad de PL, que le *exigias* eso y listo. pero aca, me olvide un poco como era la movida.
