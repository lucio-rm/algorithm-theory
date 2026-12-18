"""
Enunciado ejercicio 2:

Implementar el algoritmo de Dijkstra para encontrar el camino mínimo de un vértice hacia los demás vértices del grafo, con la siguiente modificación: si para llegar a un vértice tengo dos (o más) opciones de misma distancia mínima, elegir aquella cuyo primer vértice en el camino sea de menor distancia (en caso que la distancia sea la misma, por la razón que fuere, entonces se puede elegir cualquiera de aquellos).
Indicar y justificar la complejidad del algoritmo implementado.


"""

"""
PLANTEO:
Tenemos que desempatar por el PESO DE LA PRIMERA ARISTA del camino.
El error de tu código era reconstruir el camino completo (O(V)) en cada empate.
La clave: podemos ARRASTRAR Y MEMORIZAR el primer peso de cada camino en un diccionario extra, de la misma forma que memorizamos la distancia total.
Cuando procesamos al "origen", el peso de su adyacente es directamente el "primer_peso". 
Para los demás vértices, simplemente heredan el "primer_peso" de su padre. ¡Así el desempate es O(1)!
"""

from tdas import Grafo, Heap


def dijkstra_desempate(grafo, origen):
    distancias = {}
    padres = {}
    primer_peso = {} # Guarda el peso de la primera arista (origen -> hijo_directo)
    
    for v in grafo.obtener_vertices():
        distancias[v] = float("inf")
        primer_peso[v] = float("inf")
        
    distancias[origen] = 0
    padres[origen] = None
    
    # Heap almacena tuplas: (distancia, vertice)
    heap = Heap(lambda a, b: b[0] - a[0]) 
    heap.encolar((0, origen))
    
    while not heap.esta_vacio():
        dist_act, v = heap.desencolar()
        
        # Opcional pero recomendado para optimizar
        if dist_act > distancias[v]:
            continue
            
        for w in grafo.obtener_adyacentes(v):
            peso_arista = grafo.peso_arista(v, w)
            nueva_dist = distancias[v] + peso_arista
            
            # Determinamos cuál es la primera arista de este camino
            peso_inicial = peso_arista if v == origen else primer_peso[v]
            
            # Caso 1: Encontramos un camino más corto puro
            if nueva_dist < distancias[w]:
                distancias[w] = nueva_dist
                padres[w] = v
                primer_peso[w] = peso_inicial
                heap.encolar((nueva_dist, w))
                
            # Caso 2: Empate en distancia, desempate por primer_peso
            elif nueva_dist == distancias[w]:
                if peso_inicial < primer_peso[w]:
                    padres[w] = v
                    primer_peso[w] = peso_inicial
                    # Aunque la distancia no cambie, encolamos para propagar 
                    # este nuevo y mejor "camino inicial" a los hijos de w
                    heap.encolar((nueva_dist, w))
                    
    return padres

"""
COMPLEJIDAD:
Temporal: O(E log V). Como arrastramos la propiedad 'primer_peso' en los diccionarios, la comprobación cuesta O(1). Mantenemos la estructura de Dijkstra clásica: desencolamos V veces e iteramos E adyacentes, insertando en el Heap en O(log V).
Espacial: O(V) por los diccionarios de padres, distancias, primer_peso y la memoria del Heap.
"""