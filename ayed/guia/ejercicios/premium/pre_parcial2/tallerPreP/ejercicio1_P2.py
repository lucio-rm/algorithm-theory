
"""

Ejercicio 1: Este ejercicio es una bomba

Se está modelando un juego en el que hay personajes en casilleros.
Se quiere introducir un arma que actúa con una bomba, que cae en un casillero y afecta a todos las
casilleros que están a n pasos o menos del objetivo.

Sabiendo que el nivel se modela como un grafo no pesado y no dirigido en el que cada casillero es
un vértice, implementar la función obtener_por_distancia que recibe un grafo, un identificador de un
verfice objetivo y un valor n y devuelva una lista con todos los vértices afectados por el impacto.
Indicar y justificar la complejidad del mismo.



"""

"""
USAMOS BFS

complejidad: 
Por cada vértice pasamos por sus aristas, que no va a terminar siendo las totales del grafo. Si por cada vértice vemos sus aristas (y no las de todo el grafo), en total estamos viendo todas las aristas del grafo, dos veces (una por cada extremo). 
Entonces, el orden será O(V + 2E) = O(V + E). Todo esto, considerando que la implementación es con listas de adyacencias 
"""
from collections import deque

def obtener_por_distancia(grafo, idOrigen, n):
    if n < 0:
        return []
    
    padres = {}
    distancia = {}
    visitados = set()
    
    afectados = set()
    cola = deque
    
    padres[idOrigen] = None
    distancia[idOrigen] = 0
    visitados.add(idOrigen)
    afectados.add(idOrigen)
    cola.append(idOrigen)
    
    while len(cola) > 0:
        v = cola.popleft() # Desencolo()
        for w in grafo.adyacentes(v):
            if w not in visitados:
                visitados.add(w)
                padres[w] = v
                distancia[w] = distancia[v] + 1
                if distancia[w] <= n:
                    afectados.add(w)
    
    return afectados