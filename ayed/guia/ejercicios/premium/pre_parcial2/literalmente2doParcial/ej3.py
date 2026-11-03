'''
Enunciado ej3:
Se posee un grafo (no dirigido) bipartito en el cual uno de los grupos son oyentes de la plataforma 'Melodía' y el otro grupo son canciones de la misma plataforma. Un oyente y una canción están unidas por una arista en el caso de que el oyente haya escuchado al menos una vez dicha canción. Implementar una función que reciba dicho grafo bipartito que retorne las 'k' canciones escuchadas por mas oyentes, considerando que se posee una función 'esCancion(v Vertice) bool' la cual devuelve en O(1) si el vertice v es una canción o no.
Indicar y justificar la complejidad del algoritmo.

'''

import heapq

def k_canciones_mas_escuchadas(grafo, k, es_cancion):
    """
    Retorna las 'k' canciones escuchadas por más oyentes en el grafo bipartito.
    
    Parámetros:
    - grafo: Objeto Grafo con los métodos obtener_vertices() y grado(v)
    - k: Cantidad de elementos del Top deseado
    - es_cancion: Función que devuelve True si el vértice es una canción en O(1)
    """
    if k <= 0:
        return []

    # El heap almacenará tuplas de la forma: (grado, id_cancion)
    # Python por defecto implementa un Heap de MÍNIMOS basándose en el 
    # primer elemento de la tupla (el grado).
    heap_minimos = []

    # 1. Recorremos todos los vértices del grafo
    vertices = grafo.obtener_vertices()
    for v in vertices:
        # Filtramos únicamente los vértices que representan canciones en O(1)
        if es_cancion(v):
            # En el grafo bipartito, el grado es la cantidad de oyentes únicos
            cant_oyentes = grafo.grado(v)
            
            # Estrategia de Heap acotado a tamaño K
            if len(heap_minimos) < k:
                # Si no está lleno, insertamos directo
                heapq.heappush(heap_minimos, (cant_oyentes, v))
            elif cant_oyentes > heap_minimos[0][0]:
                # Si está lleno y el grado actual supera al mínimo del heap (la raíz),
                # extraemos la raíz e insertamos la nueva canción.
                heapq.heappop(heap_minimos)
                heapq.heappush(heap_minimos, (cant_oyentes, v))

    # 2. Construimos el resultado ordenado de mayor a menor grado
    resultado = []
    # Al ir vaciando el heap de mínimos, nos dará los elementos de menor a mayor.
    while heap_minimos:
        _, id_cancion = heapq.heappop(heap_minimos)
        resultado.append(id_cancion)
        
    # Invertimos la lista para que quede ordenada del más escuchado al menos escuchado
    resultado.reverse()
    
    return resultado

# ===============================================================================
#                        JUSTIFICACIÓN DE LA COMPLEJIDAD TEMPORAL
# ===============================================================================
# 
# Definimos las siguientes variables asintóticas:
# - V: Cantidad total de vértices en el grafo (Oyentes + Canciones).
# - C: Cantidad de canciones presentes en el grafo (donde C <= V).
# - K: Cantidad de canciones más escuchadas solicitadas por parámetro.
# 
# Desglose del costo del algoritmo paso a paso:
# 
# 1. Obtención de vértices: 'grafo.obtener_vertices()' toma tiempo O(V) al 
#    retornar el listado completo de nodos del sistema.
# 
# 2. Bucle de filtrado y procesamiento Top-K:
#    - El ciclo principal itera exactamente V veces.
#    - La validación 'es_cancion(v)' toma costo constante O(1).
#    - El método 'grafo.grado(v)' en estructuras eficientes de grafos 
#      (como listas de adyacencia implementadas con diccionarios) toma tiempo O(1).
#    - Operaciones sobre el Heap:
#      * Durante las primeras K canciones evaluadas, 'heappush' cuesta O(log K).
#      * Para las restantes (C - K) canciones, en el peor escenario donde cada 
#        una califique para el Top-K, se ejecuta un 'heappop' de costo O(log K) 
#        y un 'heappush' de costo O(log K).
# 
#    Costo de esta etapa: O(V) por la exploración física de los vértices + 
#    O(C * log K) debido a las reestructuraciones del Heap acotado.
# 
# 3. Construcción del resultado final:
#    Se vacía el heap de tamaño K mediante K operaciones de desapilado: O(K * log K).
#    La inversión de la lista de tamaño K toma tiempo lineal respecto a su tamaño: O(K).
# 
# COMPLEJIDAD TEMPORAL TOTAL (Caso Promedio y Peor Caso):
# T(V, C, K) = O(V) + O(C * log K) + O(K * log K) + O(K)
# 
# Simplificando la expresión asintótica mediante términos dominantes (sabiendo que K <= C),
# el orden final de complejidad temporal resulta en:
# 
# 👉 O(V + C * log K)
# 
# Esta solución es óptima porque evita tener que ordenar la totalidad de las canciones 
# del sistema, una operación que hubiese costado O(C * log C). Si K es un valor pequeño 
# y constante (por ejemplo, el "Top 10" de canciones más escuchadas), la complejidad 
# temporal se vuelve completamente lineal O(V + C), la velocidad máxima posible.
# ===============================================================================
