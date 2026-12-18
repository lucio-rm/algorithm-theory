"""
Ejercicio 4: Camino Mínimo más forzado que tu relación con tu ex

Implementar un algoritmo que, dado un grafo pesado, un vértice v, uno w y otro z, nos devuelva el camino mínimo entre v y w, pasando sí o sí por el vértice z. 

Indicar y justificar la complejidad del algoritmo. 

"""



import heapq

def dijkstra_clasico(grafo, origen, destino):
    """
    Algoritmo de Dijkstra estándar que devuelve el camino mínimo como lista de nodos.
    """
    distancias = {nodo: float('inf') for nodo in grafo.obtener_vertices()}
    padres = {nodo: None for nodo in grafo.obtener_vertices()}
    
    distancias[origen] = 0
    heap = [(0, origen)]
    
    while heap:
        dist_actual, nodo_actual = heapq.heappop(heap)
        
        if nodo_actual == destino:
            break
            
        if dist_actual > distancias[nodo_actual]:
            continue
            
        for vecino, peso in grafo.obtener_adyacentes_con_peso(nodo_actual):
            nueva_dist = dist_actual + peso
            if nueva_dist < distancias[vecino]:
                distancias[vecino] = nueva_dist
                padres[vecino] = nodo_actual
                heapq.heappush(heap, (nueva_dist, vecino))
                
    # Reconstrucción del camino
    if distancias[destino] == float('inf'):
        return None # Destino inalcanzable
        
    camino = []
    actual = destino
    while actual is not None:
        camino.append(actual)
        actual = padres[actual]
    camino.reverse()
    return camino

def camino_minimo_forzado(grafo, v, w, z):
    """
    Calcula el camino mínimo de v a w pasando obligatoriamente por z.
    """
    # Tramo 1: De origen 'v' a intermedio 'z'
    tramo_1 = dijkstra_clasico(grafo, v, z)
    if not tramo_1:
        return None
        
    # Tramo 2: De intermedio 'z' a destino 'w'
    tramo_2 = dijkstra_clasico(grafo, z, w)
    if not tramo_2:
        return None
        
    # Concatenamos los caminos. Usamos tramo_2[1:] para no repetir el vértice 'z' 
    # que está al final del tramo_1 y al principio del tramo_2.
    return tramo_1 + tramo_2[1:]

# ===============================================================================
#                        JUSTIFICACIÓN DE LA COMPLEJIDAD TEMPORAL
# ===============================================================================
# Definimos V como la cantidad de vértices y E como la cantidad de aristas del grafo.
# 
# El algoritmo consiste en la ejecución consecutiva de dos búsquedas de Dijkstra.
# Utilizando una implementación óptima con un Heap binario de prioridad:
# - Cada extracción del vértice mínimo de la cola de prioridad cuesta O(log V), 
#   acumulando O(V * log V) para todos los nodos.
# - Cada arista del grafo puede potencialmente realizar una operación de relajación 
#   e inserción en el heap, costando O(log V) por evento, acumulando O(E * log V).
# 
# Por lo tanto, el costo de una ejecución individual de Dijkstra es O((V + E) * log V).
# Como el algoritmo ejecuta Dijkstra exactamente dos veces de forma independiente, 
# la complejidad temporal final se mantiene en el mismo orden asintótico:
# 
# 👉 O((V + E) * log V)
# ===============================================================================
