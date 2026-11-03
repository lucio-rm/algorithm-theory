"""
Implementar un algoritmo que determine si en un grafo hay ciclos de cantidad impar de vertices, o si únicamente tiene de cantidad par (si los tuviera). 
Indicar y justificar la complejidad del algoritmo implementado.

"""
"""
Planteo:
Este es un clásico teórico que te faltó estudiar: Los Grafos Bipartitos.
La teoría de grafos dicta que un grafo es Bipartito si y SOLO SI no contiene ciclos de longitud impar.
¿Cómo se detecta si es bipartito? Con un BFS (o DFS). Tratás de "pintar" los vértices con 2 colores (0 y 1). Tomas un vértice, lo pintas de 0. A sus adyacentes los pintas de 1. A los adyacentes de estos los pintas de 0. Si en algún momento, un adyacente YA está visitado y TIENE EL MISMO COLOR que el vértice actual... ¡Pum! Encontraste un ciclo impar.
"""

from tdas import Grafo, Cola

def tiene_solo_ciclos_pares(grafo):
    color = {} # Actuará como nuestro diccionario de visitados y colores (0 o 1)
    
    for vertice in grafo.obtener_vertices():
        if vertice not in color:
            color[vertice] = 0
            cola = Cola()
            cola.encolar(vertice)
            
            while not cola.esta_vacia():
                v_actual = cola.desencolar()
                
                for ady in grafo.obtener_adyacentes(v_actual):
                    if ady not in color:
                        # Si no lo visitamos, le ponemos el color opuesto al actual
                        color[ady] = 1 - color[v_actual]
                        cola.encolar(ady)
                    elif color[ady] == color[v_actual]:
                        # Si ya estaba visitado y es del mismo color, hay un ciclo impar
                        return "Hay ciclos de cantidad impar"
                        
    return "Únicamente tiene ciclos pares (o no tiene ciclos)"

"""
Complejidad:
Temporal: O(V + E), siendo V la cantidad de vértices y E las aristas. Es un recorrido BFS estándar donde visitamos cada vértice a lo sumo una vez y recorremos todas sus adyacencias.
Espacial: O(V) para almacenar el diccionario de colores y la memoria de la Cola, la cual en el peor caso guardará una capa del BFS (acotado superiormente por V).
"""