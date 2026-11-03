"""
Enunciado ejercicio 3:

Un vértice madre de un grafo dirigido es un vértice desde el cual podemos llegar a todos los vértices del grafo (no necesariamente vale que de todos podamos ir a dicho vértice). 
Un grafo puede tener más de un vértice madre, así como tener ninguno. Diseñar un algoritmo que permita encontrar el o los vértices madre (si existen) de un grafo dirigido, en tiempo lineal a la cantidad de vértices y aristas. 
No es necesario programarlo (aunque podés poner porciones de código, o programarlo por completo si así lo deseás), sino que quede bien explicado cómo harías para resolverlo. 

Se recomienda fuertemente hacerse dibujos y pensar en diferentes problemas y
algoritmos vistos en clase que pudieran simplificar la tarea.

"""

"""
PLANTEO:
Un vértice madre es aquel que puede llegar a todos los vértices mediante un CAMINO, no necesariamente de forma directa.
El algoritmo óptimo O(V+E) se basa en la misma lógica que Kosaraju (Componentes Fuertemente Conexas).
1. Hacemos un DFS por todo el grafo guardando el orden en el que "terminan" de procesarse los vértices (post-order).
2. El ÚLTIMO vértice en procesarse es nuestro "candidato" a vértice madre. Si existe un vértice madre en el grafo, sí o sí tiene que ser este (o pertenecer a su misma CFC).
3. Hacemos un simple BFS (o DFS) desde ese candidato para verificar si efectivamente visita a todos los V vértices. Si los visita, es vértice madre. Si no, entonces no hay ningún vértice madre en el grafo.
"""

from tdas import Grafo, Cola

def dfs_post_order(grafo, v, visitados, pila):
    visitados.add(v)
    for ady in grafo.obtener_adyacentes(v):
        if ady not in visitados:
            dfs_post_order(grafo, ady, visitados, pila)
    # Lo agregamos al terminar de procesar a sus hijos
    pila.append(v)

def bfs_verificacion(grafo, origen):
    visitados = set([origen])
    cola = Cola()
    cola.encolar(origen)
    
    while not cola.esta_vacia():
        v = cola.desencolar()
        for ady in grafo.obtener_adyacentes(v):
            if ady not in visitados:
                visitados.add(ady)
                cola.encolar(ady)
                
    return len(visitados)

def encontrar_vertice_madre(grafo):
    if not grafo.obtener_vertices():
        return None
        
    visitados = set()
    pila_post_order = []
    
    # 1. Obtenemos el candidato
    for v in grafo.obtener_vertices():
        if v not in visitados:
            dfs_post_order(grafo, v, visitados, pila_post_order)
            
    candidato = pila_post_order[-1] # El último en terminar
    
    # 2. Verificamos el candidato
    cantidad_alcanzable = bfs_verificacion(grafo, candidato)
    
    if cantidad_alcanzable == len(grafo.obtener_vertices()):
        return candidato
    else:
        return None # No hay vértice madre

"""
COMPLEJIDAD:
Temporal: O(V + E). El primer paso hace un recorrido DFS completo por todo el grafo, lo que cuesta O(V + E). El segundo paso hace un recorrido BFS completo desde un único vértice, que en el peor de los casos también cuesta O(V + E). Sumando: O(V+E) + O(V+E) = O(V+E).
Espacial: O(V) por las estructuras auxiliares (Conjunto de visitados, Pila de recursión/post-order, y la Cola del BFS).
"""