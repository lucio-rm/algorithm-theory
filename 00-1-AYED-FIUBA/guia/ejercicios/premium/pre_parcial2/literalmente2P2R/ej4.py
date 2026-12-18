
"""
ejercicio 4:
Implementar un algoritmo que reciba un grafo no dirigido y detecte si el mismo es bipartito. Si lo es, devovler los dos subconjuntos de vértices que conforman cada partición.
Si no lo es, devolver None/nil en dicho caso.
Indicar y justificar la complejidad de la funcion implementada.


"""
from collections import deque

def obtener_particiones_bipartito(grafo):
    """
    Detecta si un grafo no dirigido es bipartito. 
    Si lo es, devuelve (conjunto_A, conjunto_B). Si no, devuelve None.
    """
    colores = {}  # Mapea vértice -> color (0 o 1)
    
    # Recorremos todos los vértices para soportar grafos con componentes disconexas
    for inicio in grafo.obtener_vertices():
        if inicio in colores:
            continue
            
        # Iniciamos un BFS para la componente actual
        colores[inicio] = 0
        cola = deque([inicio])
        
        while cola:
            actual = cola.popleft()
            
            for vecino in grafo.obtener_adyacentes(actual):
                if vecino not in colores:
                    # Asignamos el color opuesto al del padre
                    colores[vecino] = 1 - colores[actual]
                    cola.append(vecino)
                elif colores[vecino] == colores[actual]:
                    # ¡Conflicto detectado! Vecinos con el mismo color -> No es bipartito
                    return None

    # Si pasamos todo el test sin conflictos, separamos los grupos según su color
    conjunto_a = []
    conjunto_b = []
    
    for v, color in colores.items():
        if color == 0:
            conjunto_a.append(v)
        else:
            conjunto_b.append(v)
            
    return conjunto_a, conjunto_b

# ===============================================================================
#                        JUSTIFICACIÓN DE LA COMPLEJIDAD TEMPORAL
# ===============================================================================
# Definimos V como la cantidad de vértices y E como la cantidad de aristas del grafo.
# 
# 1. El recorrido BFS principal visita cada nodo metiéndolo a la cola una sola vez 
#    y evalúa la totalidad de sus aristas adyacentes. En un grafo no dirigido, 
#    cada arista se explora exactamente dos veces (una por cada extremo). Las 
#    consultas e inserciones en el diccionario de colores toman tiempo O(1). 
#    Costo del BFS completo: O(V + E).
# 2. El bucle de armado final recorre el diccionario de colores que contiene 
#    exactamente los V elementos del grafo, clasificándolos en tiempo lineal O(V).
# 
# Sumando ambos costos secuenciales: O(V + E) + O(V), eliminamos términos menores 
# y la complejidad temporal final del algoritmo es de orden:
# 
# 👉 O(V + E) (Lineal respecto al tamaño total del grafo)
# ===============================================================================
