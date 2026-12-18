"""
ejercicio 4:
Walter El Peligroso está huyendo de la policía en su vehículo desde la fábrica origen 'O' hasta su búnker 'B'. Tiene mapeada la ciudad en un grafo dirigido y pesado, donde los pesos son los minutos que se tarda en recorrer cada cuadra.
Walter cuenta con un dispositivo hackeador que le permite cambiar a verde todos los semáforos de UNA sola cuadra, reduciendo el tiempo de viaje de esa cuadra exactamente a 0 minutos. Solo tiene batería para usarlo UNA vez.
a. Explicar cómo modificar el grafo o el algoritmo para obtener el tiempo mínimo de escape, considerando que puede usar el hack a lo sumo una vez.
b. Indicar la complejidad del algoritmo propuesto.

"""
import heapq

def tiempo_minimo_escape_walter(grafo, origen, bunker):
    """
    Calcula el tiempo mínimo de viaje desde 'origen' hasta 'bunker' en un grafo pesado,
    considerando que se puede reducir el peso de EXACTAMENTE UNA arista a 0 minutos.
    
    Parámetros:
    - grafo: Objeto Grafo Dirigido con la primitiva:
             grafo.obtener_vertices() y grafo.obtener_adyacentes_con_peso(nodo)
    - origen: Vértice de salida ('O')
    - bunker: Vértice de destino final ('B')
    """
    # Estructura del estado: (nodo, uso_hack)
    # uso_hack = 0 -> Aún no usó el dispositivo (Capa 0)
    # uso_hack = 1 -> Ya usó el dispositivo (Capa 1)
    
    # Inicializamos todas las distancias en infinito para ambas capas
    distancias = {}
    for nodo in grafo.obtener_vertices():
        distancias[(nodo, 0)] = float('inf')
        distancias[(nodo, 1)] = float('inf')
        
    # El punto de partida en la Capa 0 tiene distancia 0
    distancias[(origen, 0)] = 0
    
    # Heap de prioridad: (distancia_acumulada, nodo, uso_hack)
    heap_prioridad = [(0, origen, 0)]
    
    while heap_prioridad:
        dist_actual, nodo_actual, uso_hack = heapq.heappop(heap_prioridad)
        
        # Si llegamos al búnker en la capa que sea, NO podemos cortar inmediatamente
        # a menos que sepamos que es el mínimo absoluto sacado del heap.
        if nodo_actual == bunker and uso_hack == 1:
            # Si llegamos al búnker habiendo usado el hack, ya tenemos el óptimo potencial.
            # No cortamos por completo por si la distancia en capa 0 resulta menor (aunque matemáticamente
            # capa 1 siempre será menor o igual).
            pass
            
        # Si encontramos una distancia mejor registrada, ignoramos este estado viejo
        if dist_actual > distancias[(nodo_actual, uso_hack)]:
            continue
            
        # Exploramos los vecinos salientes del nodo actual
        for vecino, peso in grafo.obtener_adyacentes_con_peso(nodo_actual):
            
            # --- CASO 1: TRANSICIÓN NORMAL (Mantenerse en la misma capa) ---
            # Si estamos en Capa 0 seguimos en Capa 0, si estamos en Capa 1 seguimos en Capa 1.
            dist_normal = dist_actual + peso
            if dist_normal < distancias[(vecino, uso_hack)]:
                distancias[(vecino, uso_hack)] = dist_normal
                heapq.heappush(heap_prioridad, (dist_normal, vecino, uso_hack))
                
            # --- CASO 2: TRANSICIÓN USANDO EL HACK (Saltar de Capa 0 a Capa 1) ---
            # Solo podemos aplicar el hack si actualmente estamos en la Capa 0 (uso_hack == 0)
            if uso_hack == 0:
                # El peso de esta cuadra en particular se reduce exactamente a 0 minutos
                dist_con_hack = dist_actual + 0 
                if dist_con_hack < distancias[(vecino, 1)]:
                    distancias[(vecino, 1)] = dist_con_hack
                    heapq.heappush(heap_prioridad, (dist_con_hack, vecino, 1))

    # El resultado final será el mínimo entre haber usado el hack o no haberlo necesitado
    tiempo_final = min(distancias[(bunker, 0)], distancias[(bunker, 1)])
    
    return tiempo_final if tiempo_final != float('inf') else None

# ===============================================================================
#                        JUSTIFICACIÓN DE LA COMPLEJIDAD TEMPORAL
# ===============================================================================
# 
# Definimos las variables estándar para la teoría de grafos:
# - V: Cantidad total de vértices (esquinas) del grafo original.
# - E: Cantidad total de aristas (cuadras dirigidas) del grafo original.
# 
# Desglose del costo del algoritmo por niveles simulado:
# 
# 1. Inicialización de estructuras:
#    - Crear el diccionario de distancias para los 2*V estados toma tiempo O(V).
# 
# 2. Bucle principal de Dijkstra Modificado:
#    - Vértices virtuales (Estados): Al duplicar el grafo en dos capas (con y sin hack), 
#      la cantidad efectiva de estados a procesar es V' = 2 * V. 
#      Cada estado se extrae del heap binario a lo sumo una vez. La operación 
#      'heappop' toma tiempo O(log V') -> O(log(2V)) -> O(log V). 
#      Para todos los estados, esto acumula un costo de O(V * log V).
# 
#    - Aristas virtuales (Transiciones): Por cada arista original evaluamos dos 
#      caminos: seguir en la misma capa (Capa 0->0 o Capa 1->1) o saltar de nivel 
#      con costo 0 (Capa 0->1). Esto genera una cantidad de aristas virtuales 
#      E' = 3 * E.
#      Cada una de estas transiciones puede potencialmente ejecutar un 'heappush' 
#      de costo O(log V') -> O(log V).
#      Para todas las transiciones, esto acumula un costo de O(E * log V).
# 
# COMPLEJIDAD TEMPORAL TOTAL (Peor Caso y Caso Promedio):
# T(V, E) = O(V) + O((2V + 3E) * log(2V)) 
# 
# Al eliminar las constantes multiplicativas de la notación asintótica Big-O, 
# la complejidad temporal final del algoritmo se define como:
# 
# 👉 O((V + E) * log V)
# 
# Conclusión:
# La complejidad asintótica se mantiene idéntica a la de un algoritmo de Dijkstra 
# tradicional, demostrando que simular el espacio de estados mediante tuplas es 
# óptimo tanto en tiempo como en memoria, resolviendo el problema sin necesidad 
# de duplicar físicamente las estructuras del grafo en el sistema.
# ===============================================================================
