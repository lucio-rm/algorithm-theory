"""
Enunciado ej4:
Implementar un algoritmo que reciba un grafo dirigido y devuelva un posible orden topologico dentro del mismo. Si no es posible obtener dicho orden, que devuelva None/nil en ese caso.
Indicar y justificar la complejidad de la función implementada.

"""

from collections import deque

def orden_topologico(grafo):
    """
    Determina un orden topológico posible para un grafo dirigido.
    Si el grafo contiene ciclos, retorna None.
    
    Se asume que 'grafo' tiene las siguientes primitivas estándar:
    - grafo.obtener_vertices(): Devuelve una lista con todos los vértices.
    - grafo.obtener_adyacentes(v): Devuelve los vecinos salientes del vértice v.
    """
    # 1. Calcular el grado de entrada de todos los vértices
    grados_entrada = {v: 0 for v in grafo.obtener_vertices()}
    
    for v in grafo.obtener_vertices():
        for ady in grafo.obtener_adyacentes(v):
            grados_entrada[ady] += 1
            
    # 2. Encolar todos los vértices que no tengan dependencias (grado de entrada == 0)
    cola = deque([v for v, grado in grados_entrada.items() if grado == 0])
    
    resultado = []
    
    # 3. Procesamiento principal (Algoritmo de Kahn)
    while cola:
        v = cola.popleft()
        resultado.append(v)
        
        # Reducimos el grado de entrada de sus adyacentes
        for ady in grafo.obtener_adyacentes(v):
            grados_entrada[ady] -= 1
            # Si se liberaron todas sus dependencias, va a la cola
            if grados_entrada[ady] == 0:
                cola.append(ady)
                
    # DETECCIÓN DE CICLOS:
    # Si la cantidad de elementos en el resultado es menor a la cantidad de 
    # vértices totales del grafo, significa que hubo nodos que nunca pudieron 
    # bajar su grado a 0 debido a una dependencia circular (un ciclo).
    if len(resultado) != len(grados_entrada):
        return None
        
    return resultado

# ===============================================================================
#                        JUSTIFICACIÓN DE LA COMPLEJIDAD TEMPORAL
# ===============================================================================
# 
# Definimos las variables estándar de la teoría de grafos:
# - V: Cantidad de vértices (nodos) del grafo.
# - E: Cantidad de aristas (uniones dirigidas) del grafo.
# 
# Desglose del costo del algoritmo paso a paso:
# 
# 1. Inicialización y cálculo de grados de entrada:
#    - Crear el diccionario base recorre todos los vértices: O(V).
#    - El doble bucle para contar los grados recorre cada vértice y, para cada uno, 
#      explora sus aristas salientes. Al final de los dos bucles, se habrán mirado 
#      exactamente todas las aristas del grafo una sola vez.
#    - Costo de esta etapa: O(V + E).
# 
# 2. Filtrado inicial de la cola:
#    - Se inspecciona el diccionario de tamaño V para encontrar los grados cero: O(V).
# 
# 3. Bucle principal (Procesamiento de la cola):
#    - Cada vértice entra y sale de la cola exactamente una sola vez (en el peor 
#      caso donde no hay ciclos), lo que da un total de V iteraciones del 'while'.
#    - Dentro del 'while', extraer de la cola ('popleft') toma tiempo constante O(1).
#    - El bucle interno 'for ady in grafo.obtener_adyacentes(v)' recorre las aristas 
#      salientes del nodo actual. Sumando las iteraciones de este bucle interno a lo 
#      largo de toda la ejecución del programa, cada arista se procesa exactamente una vez.
#    - Costo de esta etapa: O(V + E).
# 
# 4. Verificación final:
#    - La comparación de longitudes 'len()' toma tiempo constante O(1).
# 
# COMPLEJIDAD TEMPORAL TOTAL (Peor, mejor y caso promedio):
# T(V, E) = O(V) + O(V + E) + O(V) + O(V + E) + O(1)
# 
# Agrupando términos dominantes y eliminando constantes multiplicativas, la 
# complejidad asintótica final del algoritmo es de orden:
# 
# 👉 O(V + E) (Lineal respecto al tamaño del grafo)
# 
# Esta complejidad es óptima, ya que para determinar un orden secuencial válido 
# o detectar la presencia de ciclos es estrictamente obligatorio inspeccionar 
# todos los nodos y todas las relaciones de dependencia (aristas) del sistema.
# ===============================================================================
