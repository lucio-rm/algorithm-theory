"""
ejercicio 1: Componentes Conexas (Variante)
El Ministerio de Obras Publicas tiene un mapa de un archipielago modelado como un grafo NO dirigido, donde los vertices son islas y las aristas son puentes existentes entre ellas. 
Actualmente, no todas las islas estan conectadas entre si. 
Implementar un algoritmo que reciba este grafo y devuelva la CANTIDAD MINIMA de puentes nuevos que el Ministerio necesita construir para que sea posible viajar desde cualquier isla a cualquier otra.
Indicar y justificar la complejidad del algoritmo.
"""

"""
planteo:
"No todas las islas están conectadas" = hay varias componentes conexas.
"Cantidad mínima de puentes para conectar todo" = (Cantidad de componentes conexas) - 1.
¿Cómo te das cuenta de qué usar? Siempre que el problema hable de "islas", "grupos aislados", "llegar a todos"
 la base es contar Componentes Conexas con un for que recorre todos los vértices y llama a un BFS o DFS por cada vértice no visitado.
"""
from tdas import Grafos
from collections import deque

def cantidad_puentes(grafo):
    visitados = set()
    componentes = 0
    
    for v in grafo.obtener_vertices():
        if v not in visitados:
            componentes += 1
            bfs_islas(grafo, v, visitados)
            
    # Si hay 1 sola componente, necesito 0 puentes. Si hay 3, necesito 2.
    return componentes - 1

def bfs_islas(grafo, origen, visitados):
    cola = deque()
    cola.append(origen)
    visitados.add(origen)
    
    while len(cola) > 0:
        v = cola.popleft()
        for w in grafo.adyacentes(v):
            if w not in visitados:
                visitados.add(w)
                cola.append(w)

"""
Complejidad:
Temporal: O(V + E) donde V son las islas y E los puentes existentes. 
Por qué: El for principal pasa por todos los V vértices. Adentro llama al BFS. El BFS usa una deque donde append y popleft cuestan O(1) constante. El for interno mira los adyacentes. Como entre todos los llamados al BFS cada arista se recorre a lo sumo 2 veces (una de ida y otra de vuelta), el tiempo total de procesar adyacentes es O(E). Por ende, sumar los V vértices y las E aristas nos da O(V + E).
Espacial: O(V) porque el Set de visitados y la Cola pueden llegar a guardar todos los vértices del grafo.
"""