"""
ejercicio 3: Deteccion de Ciclo (DFS)
El sistema de dependencias de Linux (apt-get) represento los paquetes a instalar como un grafo dirigido. Un vertice es un paquete, y una arista de A hacia B indica que el paquete A requiere que el paquete B se instale primero.
Si existe una dependencia circular (ej: A requiere B, B requiere C, C requiere A), el sistema se trabara para siempre.
Implementar un algoritmo que reciba este grafo y devuelva True si existe al menos una dependencia circular, o False en caso contrario. 
Indicar y justificar la complejidad.
"""

"""
planteo:
"A requiere B". Grafo Dirigido. "Dependencia circular" = Ciclo.
usar el diccionario de "padres" NO SIRVE para detectar ciclos. 
Imaginate esto: A -> B y A -> C -> B. 
Llegaste a B por dos caminos distintos. B va a tener distinto padre. ¡Pero eso no es un ciclo! Es solo una bifurcación que se vuelve a unir. 
Para detectar ciclos DIRIGIDOS, se usa un Set adicional llamado 'apilados' que representa "los nodos que están AHORA MISMO en la pila de recursión". Si un nodo le apunta a otro que está "apilado", significa que la flecha vuelve hacia atrás: ¡Hay ciclo!
"""
from tdas import Grafo

def dependencia_circular(grafo):
    visitados = set()
    apilados = set() # Este es el clave para dirigidos
    
    for v in grafo.obtener_vertices():
        if v not in visitados:
            if dfs_ciclo(grafo, v, visitados, apilados):
                return True # Encontre ciclo
                
    return False

def dfs_ciclo(grafo, v, visitados, apilados):
    visitados.add(v)
    apilados.add(v) # Lo meto en el stack actual
    
    for w in grafo.adyacentes(v):
        if w not in visitados:
            # Si el hijo encuentra un ciclo, le paso el True para arriba
            if dfs_ciclo(grafo, w, visitados, apilados):
                return True
        elif w in apilados:
            # Si mi vecino ya fue visitado Y ADEMAS esta en mi camino actual... CICLO!
            return True
            
    apilados.remove(v) # Ya termine con este nodo, lo saco del stack
    return False

"""
Complejidad:
Temporal: O(V + E). El ciclo for exterior recorre todos los V vértices para asegurar que no queden componentes aisladas sin revisar. La recursión DFS visita cada vértice exactamente 1 vez (porque lo marca en el set 'visitados'). Adentro del DFS se miran las aristas de salida. La suma de todas las aristas de salida en un grafo dirigido es E. Agregar, buscar y borrar de un Set cuesta O(1).
Espacial: O(V). El set de visitados y el set de apilados guardan a lo sumo V elementos. La pila de ejecución (la recursión del sistema) puede llegar a profundidad V si el grafo es una línea recta.
"""