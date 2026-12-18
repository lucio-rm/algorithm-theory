"""
Enunciado ejercicio 5:

Implementar un algoritmo que reciba un grafo no dirigido y determine si para cada par de vértices del grafo existe y es único el camino entre ellos. 
El algoritmo implementado debe ser lineal en la cantidad de vértices y aristas. 
Justificar la complejidad del algoritmo.

"""

"""
PLANTEO:
Que exista un camino entre TODO par de vértices significa que el grafo es CONEXO.
Que dicho camino sea ÚNICO significa que el grafo NO TIENE CICLOS.
Un grafo no dirigido, conexo y sin ciclos es, por definición de teoría de grafos, un ÁRBOL.
Una propiedad fundamental de los árboles es que tienen exactamente V - 1 aristas.
Por lo tanto, el algoritmo es simple: 
1. Verificamos que la cantidad de aristas sea igual a V - 1.
2. Verificamos que el grafo sea completamente conexo mediante un BFS o DFS (que visite todos los V vértices).
"""

from tdas import Grafo, Cola

def camino_unico(grafo):
    vertices = grafo.obtener_vertices()
    V = len(vertices)
    
    if V == 0:
        return True # Grafo vacío
        
    # Contamos la cantidad real de aristas E
    # Como es no dirigido, la suma de los adyacentes es 2*E
    suma_grados = 0
    for v in vertices:
        suma_grados += len(grafo.obtener_adyacentes(v))
        
    E = suma_grados // 2
    
    # Condición 1: Si no tiene V - 1 aristas, no es un árbol
    if E != V - 1:
        return False
        
    # Condición 2: Verificar que sea conexo (un solo BFS debe alcanzar a todos)
    visitados = set()
    origen = vertices[0]
    visitados.add(origen)
    
    cola = Cola()
    cola.encolar(origen)
    
    while not cola.esta_vacia():
        actual = cola.desencolar()
        for ady in grafo.obtener_adyacentes(actual):
            if ady not in visitados:
                visitados.add(ady)
                cola.encolar(ady)
                
    # Si visitamos todos los vértices, es conexo. 
    return len(visitados) == V

"""
COMPLEJIDAD:
Temporal: O(V + E). Contar los grados recorre V vértices y mira todos sus adyacentes (2E), lo cual es O(V+E). Luego el BFS recorre a lo sumo V vértices y E aristas, costando O(V+E). Total: O(V+E).
Espacial: O(V). El conjunto de visitados almacena a lo sumo V elementos, y la cola en el peor de los casos almacena V elementos.
"""