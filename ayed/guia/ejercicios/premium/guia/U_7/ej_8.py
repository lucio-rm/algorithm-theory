"""

pag 36 - 7.8: -
(***) La teoría de los 6 grados de separación dice que cualquiera en la Tierra puede estar conectado a cualquier otra persona del planeta a través de una cadena de conocidos que no tiene más de cinco intermediarios (conectando a ambas personas con solo seis enlaces). 
Suponiendo que se tiene un grafo Gen el que cada vértice es una persona y cada arista conecta gente que se conoce (el grafo es no dirigido): 
a. Implementar un algoritmo para comprobar si se cumple tal teoría para todo el conjunto de personas representadas en el grafo G. Indicar el orden del algoritmo. 
b. Suponiendo que en el grafo G no habrán altas ni bajas de vértices, pero podrían haberla de aristas (la gente se va conociendo), explicar las ventajas y desventajas que tendría implementar al grafo G con una matriz de adyacencia.




"""






















from collections import deque

def cumpleSeisGrados(grafo):
    # pruebo con cada vertice
    for v in grafo.vertices():# O(V)
        # el bfs me devuelve un diccionario
        distancias = calculoDistanciasBFS(grafo, v)# O(V+E)
        
        if distancias != len(grafo.vertices):
            return False # habría vertices desconectados.
        
        for dist in distancias.values():
            if dist > 6:
                return False
            
    # si nada falló, todo ok.
    return True

def calculoDistanciasBFS(grafo, origen):
    visitados = set()
    distancias = {}
    cola = deque() # CreoCola
    
    visitados.add(origen)
    distancias[origen] = 0
    cola.append(origen) # Encolar(origen)
    
    while len(cola) > 0: # while !cola.EstaVacia()
        vertice = cola.popleft() # desencolar
        for w in grafo.adyacentes(vertice):
            if w not in visitados:
                
                visitados.add(w)
                distancias[w] = distancias[vertice] + 1
                cola.append(w) # encolo los adyacentes
    
    return distancias


"""
La justificación del Orden de Complejidad:

Un BFS cuesta O(V + E) porque encolo y desencolo cada vértice una vez (O(V)) y adentro hago un for por sus adyacentes, mirando cada arista (O(E)).

En este ejercicio, estamos llamando a la función bfs_distancias ADENTRO de un for que itera todos los Vértices.
Por lo tanto, multiplicás V x O(V+E).Complejidad Final: O(V² + V x E).


"""