

"""
pag 36 - 7.9: -
(***) Matías está en Barcelona y quiere recorrer un museo. 
Su idea es hacer un recorrido bastante lógico: empezar en una sala (al azar), luego ir a una adyacente a ésta, luego a una adyancente a la segunda (si no fue visitada aún), y así hasta recorrer todas las salas. 
Cuando no tiene más salas adyacentes para visitar (porque ya fueron todas visitadas), simplemente vuelve por donde vino buscando otras salas adyacentes. 

Teniendo un grafo no dirigido, que representa el mapa del museo (donde los vértices son salas, y las aristas (v, w) indican que las salas v y w se encuentran conectadas), 
implementar un algoritmo que nos devuelva una lista con un recorrido posible de la idea de Matías para visitar las salas del museo. 
Indicar el recorrido utilizado y el orden del algoritmo. Justificar.

"""




















def recorrido_museo(grafo):
    visitados = set()
    recorrido = []
    
    # Saco un origen cualquiera
    origen = list(grafo.vertices)[0]

    dfs_museo(grafo, origen, visitados, recorrido)
    return recorrido

def dfs_museo(grafo, v, visitados, recorrido):
    visitados.add(v)
    recorrido.append(v) # Anotamos que Matías pasó por acá
    
    for ady in grafo.adyacentes(v):
        if ady not in visitados:
            dfs_museo(grafo, ady, visitados, recorrido)




"""
Explicación de la complejidad para este ejercicio:
Matías utiliza un recorrido DFS. La complejidad es O(V + E).

Justificación: El algoritmo marca cada sala (V) como visitada, asegurando que se procese exactamente una vez. Desde cada sala, se iteran sus puertas/pasillos (E) hacia salas adyacentes. En un DFS en un grafo implementado con listas/diccionarios de adyacencia, el costo total es proporcional a la suma de vértices y aristas O(V + E) ya que no hay re-procesamiento de salas visitadas.


"""