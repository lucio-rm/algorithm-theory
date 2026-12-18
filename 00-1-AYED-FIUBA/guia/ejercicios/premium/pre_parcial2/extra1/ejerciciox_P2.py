"""
Bipartito ↔️ 2-coloreo ↔️ sin ciclos impares (ej. 10 + ej. 22 grafos)
Un grafo es bipartito si y solo si no tiene ciclos de longitud impar.

ej10:
 (⋆⋆) Escribir una función es_bipartito(grafo) que dado un grafo no dirigido
devuelva true o false de acuerdo a si es bipartito o no. Indicar y justificar el
orden del algoritmo. ¿Qué tipo de recorrido utiliza?

ej.22
(⋆⋆⋆) Implementar una función que reciba un grafo no dirigido y determine si
el mismo no tiene ciclos de una cantidad impar de vértices. Indicar y justificar
la complejidad de la función.

"""
"""
1 - es bipartito

"""

"""
complejidad = O(V + E).
pasamos por cada vertice del grafo una única vez (en el peor de los casos). y por cada vertice entramos en sus aristas (que no son las totales del grafo).

es + 2E

"""

def esBipartitoO(grafo): 
    visitados = set()
    distancia = {}
    
    # Bucle para asegurar que revisamos TODO el grafo (incluso si está desconectado)
    for nodo_raiz in grafo.obtenerVertices(): # Suponiendo que este método te da todos los nodos
        if nodo_raiz in visitados:
            continue
            
        # Inicializamos el BFS para esta componente conexa
        cola = deque()
        visitados.add(nodo_raiz)
        distancia[nodo_raiz] = 0
        cola.append(nodo_raiz)
        
        while len(cola) > 0:
            v = cola.popleft()
            
            for w in grafo.adyacentes(v):
                if w not in visitados:
                    visitados.add(w)
                    distancia[w] = distancia[v] + 1
                    cola.append(w)
                else:
                    # Si ya está visitado, chequeamos si pertenecen al mismo "bando" (paridad)
                    # Si la distancia de ambos es par (ej: 2 % 2 == 0 y 4 % 2 == 0) o impar,
                    # significa que están en el mismo nivel del ciclo y se tocan -> Ciclo Impar!
                    if distancia[v] % 2 == listancia[w] % 2:
                        return False # No es bipartito / Tiene ciclo impar
                        
    return True # Pasó todos los filtros, es bipartito



"""
from collections import deque

def esBipartito(grafo): 
    visitados = set()
    padre = {}
    distancia = {}
    
    cola = deque()
    
    vertice = grafo.verticeAleatorio()
    visitados.add(vertice)
    padre[vertice] = None
    distancia[vertice] = 0
    cola.append(vertice)
    
    while len(cola) > 0:
        v = cola.popleft()
        for w in grafo.adyacentes(v):
            contador = 2 # sería el vertice[padre] + adyacente
            if w not in visitados:
                visitados.add(w)
                padre[w] = v
                distancia[w] = distancia[v] + 1
                cola.append(w)
            else:
                if padre[w] != v:
                    contador += 1
                    if contador % 2 != 0:
                        return False
            
    return True
"""
