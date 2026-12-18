"""
Ejercicio 3: AlgoConnect (error 404: chiste not etiquetado)

La exitosa empresa AlgoConnect está desarrollando dos aplicaciones:

. AlgoFriends: Es una red social en donde los usuarios pueden subir imágenes y entablar relaciones. Cualquier usuario puede conectarse con cualquier otro.

. AlgoBuy: Es una plataforma de ventas, en donde cada usuario se registra como comprador o vendedor. El único motivo de conexión posible entre usuarios es hacer consultas sobre un producto, es por esto que los compradores sólo pueden interactuar con vendedores, y viceversa.

Cada aplicación cuenta con su propio grafo, en ambos casos los grafos son no dirigidos, no pesados, en donde los vértices son los usuarios y las aristas representan que dos usuarios se han conectado.
Lamentablemente hubo un error en el software que borró las etiquetas de estos grafos, por lo que debemos re-etiquetarlos para saber si cada grafo corresponde a AlgoFriends o a AlgoBuy. 

Implementar una función que dado dos grafos nos devuelva dos Strings que correspondan a la asignación de cada uno de los grafos. Debe devolver "AlgoFriends", "AlgoBuy" si el primero correspondería al de AlgoFriends y el segundo al de AlgoBuy, "AlgoBuy", "AlgoFriends", si es lo contrario, o directamente None, None si no es posible determinar. Indicar y justificar la complejidad de la función.

"""


from collections import deque

def es_bipartito(grafo):
    """
    Determina si un grafo no dirigido es bipartito utilizando BFS.
    """
    colores = {} # Diccionario para almacenar el color de cada nodo (0 o 1)
    
    # Manejamos componentes disconexas recorriendo todos los vértices
    for inicio in grafo.obtener_vertices():
        if inicio in colores:
            continue
            
        # Arrancamos un BFS para esta componente
        colores[inicio] = 0
        cola = deque([inicio])
        
        while cola:
            actual = cola.popleft()
            
            for vecino in grafo.obtener_adyacentes(actual):
                if vecino not in colores:
                    # Si el vecino no tiene color, le asignamos el opuesto
                    colores[vecino] = 1 - colores[actual]
                    cola.append(vecino)
                elif colores[vecino] == colores[actual]:
                    # ¡Conflicto de colores! Dos vecinos tienen el mismo color,
                    # por ende NO es bipartito.
                    return False
    return True

def identificar_grafos(grafo_a, grafo_b):
    """
    Identifica cuál grafo corresponde a AlgoFriends y cuál a AlgoBuy.
    """
    bipartito_a = es_bipartito(grafo_a)
    bipartito_b = es_bipartito(grafo_b)
    
    # Si ambos son bipartitos o ninguno lo es, no se puede determinar la asignación
    if bipartito_a == bipartito_b:
        return None, None
        
    if bipartito_a:
        return "AlgoBuy", "AlgoFriends"
    else:
        return "AlgoFriends", "AlgoBuy"

# ===============================================================================
#                        JUSTIFICACIÓN DE LA COMPLEJIDAD TEMPORAL
# ===============================================================================
# Definimos V como la cantidad de vértices y E como la cantidad de aristas.
# 
# Para determinar si un grafo es bipartito, ejecutamos un recorrido BFS adaptado.
# El algoritmo visita cada vértice exactamente una vez al meterlo en la cola y, 
# para cada uno, explora la totalidad de sus aristas adyacentes. En un grafo no 
# dirigido, cada arista se inspecciona exactamente dos veces (una desde cada extremo).
# Todas las operaciones internas (guardar en diccionario, validar colores) toman O(1).
# 
# El costo de ejecutar 'es_bipartito' sobre un grafo es estrictamente O(V + E).
# Como ejecutamos esta función de manera secuencial sobre el grafo A y el grafo B,
# la complejidad temporal final de la función es lineal respecto al tamaño de los
# grafos procesados: 
# 
# 👉 O(V_a + E_a + V_b + E_b)
# ===============================================================================
