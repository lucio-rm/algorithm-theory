"""
Enunciado ejercicio 4:

Implementar un algoritmo que dado un grafo no dirigido determine si el mismo es conexo.
Se pide implementar utilizando un recorrido DFS.
Indicar y justificar la complejidad del algoritmo.

"""

"""
PLANTEO:
Un grafo no dirigido es conexo si, al lanzar un recorrido desde cualquier vértice, logramos visitar absolutamente todos los vértices del grafo.
Utilizamos DFS para el recorrido. Iniciamos en un vértice, acumulamos los visitados y al final comparamos las cantidades.
"""

def es_conexo(grafo):
    vertices = grafo.obtener_vertices()
    if len(vertices) <= 1:
        return True # Un grafo vacío o de 1 vértice es trivialmente conexo
        
    visitados = set()
    origen = vertices[0] # Tomamos cualquier vértice válido
    
    _dfs_conexo(grafo, origen, visitados)
    
    return len(visitados) == len(vertices)

def _dfs_conexo(grafo, v, visitados):
    visitados.add(v)
    for ady in grafo.obtener_adyacentes(v):
        if ady not in visitados:
            _dfs_conexo(grafo, ady, visitados)

"""
COMPLEJIDAD:
Temporal: O(V + E). El DFS recorrerá a lo sumo los V vértices y evaluará las E aristas de la componente conexa del vértice inicial. Luego la comparación de longitudes es O(1).
Espacial: O(V). El conjunto de visitados ocupará a lo sumo O(V) espacio. La pila de llamadas de la recursividad (el call stack) también ocupará O(V) en el peor caso (grafo en forma de lista enlazada).
"""