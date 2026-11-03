"""
Enunciado ejercicio 2:

Se tiene un arreglo rutas, donde cada posición rutas[i] nos da la la ruta del colectivo de la línea i, que se repite para siempre.
Por ejemplo, si rutas[0] = [4, 7, 9, 6], significa que
la ruta de los colectivos de la línea 0 es 4 -> 7 -> 9 -> 6 -> 4 -> 7 -> 9 -> 6 -> 4 -> ...,
donde cada número es un número de parada, definido de alguna manera no relevante a este enunciado.
Sólamente se puede trasladar entre paradas utilizando colectivos (es decir, nada de a pie ni por otros medios).
Por ejemplo, si rutas[8] contiene la parada 9, entonces podríamos hacer un trasbordo de la línea 0 a la 8 en dicha parada. Se quiere, dada una parada inicial y una parada final, obtener la cantidad mínima de paradas a realizar para llegar desde la parada inicial a la final.
Teniendo todas  las rutas de todas las líneas de colectivo, modelar el problema con grafos (explicando claramente qué son los vértice y aristas, y sus características), enunciar y explicar un algoritmo que nos permita obtener lo deseado (no es necesario implementar).

Indicar y justificar la complejidad en función de las variables del problema.

"""


"""
PLANTEO:
Vértices: Paradas de colectivo.
Aristas: Dirigidas (u, v) de peso 1, indicando que desde la parada 'u' se puede ir a la parada 'v' usando alguna línea.
Algoritmo: Como queremos la CANTIDAD MÍNIMA de paradas, y todas las aristas tienen el mismo "peso" (1 viaje), usamos BFS.
Hacemos un BFS desde el origen e iremos guardando el camino usando un diccionario de padres.
"""
from tdas import Grafo, Cola

def paradas_minimas(grafo, origen, destino):
    if origen not in grafo.obtener_vertices() or destino not in grafo.obtener_vertices():
        raise ValueError("Paradas no válidas")

    visitados = set()
    padres = {}
    
    visitados.add(origen)
    padres[origen] = None
    
    cola = Cola()
    cola.encolar(origen)
    
    while not cola.esta_vacia():
        actual = cola.desencolar()
        
        if actual == destino:
            break
            
        for ady in grafo.obtener_adyacentes(actual):
            if ady not in visitados:
                visitados.add(ady)
                padres[ady] = actual
                cola.encolar(ady)
                
    # Si el destino no se visitó, no hay forma de llegar
    if destino not in visitados:
        raise ValueError("No se puede llegar al destino")
        
    # Reconstrucción del camino
    camino = []
    nodo = destino
    while nodo is not None:
        camino.append(nodo)
        nodo = padres[nodo]
        
    camino.reverse() # Invertimos para que quede de Origen a Destino
    return camino

"""
COMPLEJIDAD:
Temporal: O(V + E). Es un recorrido BFS estándar que visita en el peor caso cada parada (V) y verifica cada viaje directo posible (E). Invertir la lista final toma O(V). Total: O(V+E).
Espacial: O(V). Los diccionarios/sets de 'visitados', 'padres' y la 'cola' guardan a lo sumo V elementos.
"""