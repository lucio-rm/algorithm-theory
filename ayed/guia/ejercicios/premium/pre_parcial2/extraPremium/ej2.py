"""
ejercicio 2: BFS Puro (Variante Distancia Exacta)
Una red social modela las amistades de sus usuarios como un grafo no dirigido.
Se dice que dos personas pertenecen al mismo "Círculo Íntimo" si la distancia de amistades entre ellos es exactamente 2 (es decir, son "amigos de amigos", pero NO son amigos directos).
Implementar un algoritmo que reciba el grafo y el nombre de un usuario, y devuelva una lista con los nombres de todas las personas que pertenecen a su Circulo Intimo.
Indicar y justificar la complejidad temporal y espacial.
"""

"""
planteo:
"Círculo íntimo es distancia EXACTAMENTE 2". Grafo no pesado. 
¿Qué usar? Si pide "distancia" o "saltos" y no hay pesos, ES BFS SI O SI. 
El BFS recorre radialmente (como tirar una piedra al agua), entonces te garantiza la distancia más corta.
hay que tener cuidado de no seguir encolando si la distancia ya es 2, porque si no vas a recorrer a los amigos de nivel 3, 4, 5 al pedo.
"""
from tdas import Grafo
from collections import deque

def pertenecen_circulo_intimo(grafo, usuario):
    # Si el usuario ni siquiera existe, no tiene círculo íntimo
    if usuario not in grafo.obtener_vertices():
        return []

    visitados = set()
    distancias = {}
    circulo = []
    cola = deque()
    
    visitados.add(usuario)
    distancias[usuario] = 0
    cola.append(usuario)
    
    while len(cola) > 0:
        v = cola.popleft()
        
        # Si el vértice actual ya está a distancia 2, NO agrego sus adyacentes,
        # porque sus adyacentes van a estar a distancia 3. (Podamos el BFS).
        if distancias[v] == 2:
            continue
            
        for w in grafo.adyacentes(v):
            if w not in visitados:
                visitados.add(w)
                distancias[w] = distancias[v] + 1
                
                if distancias[w] == 2:
                    circulo.append(w)
                
                cola.append(w)
                
    return circulo

"""
Complejidad:
Temporal: O(V + E). En el peor de los casos (que todos sean amigos de amigos), el BFS encola en O(1) y desencola en O(1). Visita a cada vértice 1 vez y mira cada arista conectada a lo sumo 2 veces. Las búsquedas en el diccionario y el set de Python son O(1) promedio.
Espacial: O(V) por el diccionario de distancias, el set de visitados y la cola.
"""