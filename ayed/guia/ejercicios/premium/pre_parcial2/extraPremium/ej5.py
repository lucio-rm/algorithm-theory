"""
ejercicio 5: Diametro de Red (Grafo no pesado)
El "tiempo de propagacion" de un virus informatico en una red de computadoras (grafo no dirigido y no pesado) es la distancia entre la computadora donde se inicio el virus y la computadora mas lejana a ella.
El "Diametro" de la red es el PEOR tiempo de propagacion posible (el maximo tiempo que podria tardar asumiendo que arranca en la peor computadora posible).
Implementar un algoritmo que devuelva el Diametro de la red. 
Indicar y justificar la complejidad.
"""

"""
"tiempo de propagacion" = distancia entre computadora donde se inicio virus y computadora mas lejana (dfs?)
"diametro" = peor tiempo de propagacion posible (maximo tiempo que tarda asumiendo que arranca en la peor compu)

planteo:
Tenés que usar BFS porque hace el mismo trabajo mucho más rápido (O(V+E) contra el O(E log V) de Dijkstra).
El diámetro es "la mayor de las distancias mínimas".
Algoritmo: Hacés un for que recorre TODOS los vértices. Por cada vértice, lanzás un BFS para ver a qué distancia llega el vértice más lejano. Te guardás el máximo histórico y lo devolvés al final.
"""
from tdas import Grafo
from collections import deque

def diametro_red(grafo):
    diametro_maximo = 0
    
    for v in grafo.obtener_vertices():
        # Por cada nodo, tiro un BFS y me devuelve su distancia maxima
        max_dist_desde_v = bfs_distancia_maxima(grafo, v)
        
        if max_dist_desde_v > diametro_maximo:
            diametro_maximo = max_dist_desde_v
            
    return diametro_maximo

def bfs_distancia_maxima(grafo, origen):
    visitados = set()
    distancias = {}
    cola = deque()
    
    visitados.add(origen)
    distancias[origen] = 0
    cola.append(origen)
    
    maxima_local = 0
    
    while len(cola) > 0:
        v = cola.popleft()
        
        for w in grafo.adyacentes(v):
            if w not in visitados:
                visitados.add(w)
                distancias[w] = distancias[v] + 1
                
                # Como el BFS avanza por niveles, el ultimo que agregue
                # siempre va a tener la distancia mayor o igual a los anteriores.
                maxima_local = distancias[w]
                
                cola.append(w)
                
    return maxima_local

"""
Complejidad:
Temporal: O(V * (V + E)). 
Explicación de por qué: La función bfs_distancia_maxima ejecuta un BFS clásico. El BFS usa un diccionario, set y deque donde todo cuesta O(1). Su costo por sí solo es O(V + E) porque visita V nodos y E aristas en total. 
AHORA, la función diametro_red tiene un for que llama a este BFS exactamente V veces (una vez desde cada nodo origen posible). Al ejecutar algo que cuesta (V+E) un total de V veces, las complejidades se multiplican. Resultando en O(V * (V + E)).
Espacial: O(V) porque adentro de cada BFS instanciamos un set de visitados, diccionario y cola que a lo sumo guardan V elementos, y la basura se limpia (Garbage Collector) en cada iteración.
"""