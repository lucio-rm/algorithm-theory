import heapq
from collections import deque
from grafo import Grafo
import sys

sys.setrecursionlimit(200000) # para que pase la prueba de volumen

#hago funciones auxiliares: (el guion antes de la funcion es para decir que es de uso interno (alan))
def _reconstruir_camino(padres, destino):
    # aux para reconstruir el camino minimo desde el diccionario de padres
    camino = []
    actual = destino
    while actual is not None:
        camino.append(actual)
        actual = padres[actual]
        
    camino.reverse()
    return camino

def _dfs_hierholzer(vertice, adyacencias_temporales, camino):
    # func aux recursiva (un dfs) para encontrar el ciclo euleriano
    while len(adyacencias_temporales[vertice]) > 0:
        siguiente = adyacencias_temporales[vertice].pop()
        adyacencias_temporales[siguiente].remove(vertice)
        _dfs_hierholzer(siguiente, adyacencias_temporales, camino)
    camino.append(vertice)

def camino_minimo_dijkstra(grafo_rutas, origen, destino):
    """
    el comando: ir
    calcula el camino min entre origen y destino usando Dijkstra
    uso dijkstra porque el grafo es pesado (tiene tiempos) y quiero el camino más corto
    la complejidad final es (E log V) mas que nada por sacar el minimo en O(1) gracias a que uso un Heap (la cola de prioridad)
    """
    if origen not in grafo_rutas.obtener_vertices() or destino not in grafo_rutas.obtener_vertices():
        # dejo que el main atrape el error. (el raise ValueError es como el panic en Go)
        raise ValueError("El origen o el destino no existen en el grafo.")

    distancias = {vertice: float('inf') for vertice in grafo_rutas.obtener_vertices()}
    padres = {vertice: None for vertice in grafo_rutas.obtener_vertices()}
    distancias[origen] = 0

    # heap va a guardar las tuplas de (distancia_acumulada, vertice_actual)
    cola_prioridad = [(0, origen)]

    while len(cola_prioridad) > 0:
        distancia_actual, vertice_actual = heapq.heappop(cola_prioridad) #heap.Desencolar()

        # si encuentro una ruta mas larga hacia un vertice que ya habia mejorado, la ignoro
        if distancia_actual > distancias[vertice_actual]: 
            continue
        
        # cuando saco el destino del heap, ya econtre su distancia min
        if vertice_actual == destino:
            break

        for vertice_adyacente in grafo_rutas.adyacentes(vertice_actual):
            peso_arista = grafo_rutas.peso_arista(vertice_actual, vertice_adyacente) 
            nueva_distancia = distancia_actual + peso_arista

            #si encuentro un "atajo"  actualizo y meto al heap
            if nueva_distancia < distancias[vertice_adyacente]:
                
                distancias[vertice_adyacente] = nueva_distancia
                padres[vertice_adyacente] = vertice_actual
                
                heapq.heappush(cola_prioridad, (nueva_distancia, vertice_adyacente)) # heap.Encolar()

    if distancias[destino] == float('inf'):
        return None, 0

    camino_final = _reconstruir_camino(padres, destino)
    return camino_final, distancias[destino]

def orden_topologico(grafo_dirigido):
    """
    recibe un grafo dirigido (dependencias) y devuelve un orden topológico.
    deja de leer archivos (como lo hacia antes)
    """
    grados_entrada = {vertice: 0 for vertice in grafo_dirigido.obtener_vertices()}
    
    for vertice_origen in grafo_dirigido.obtener_vertices():
        for vertice_destino in grafo_dirigido.adyacentes(vertice_origen):
            grados_entrada[vertice_destino] += 1

    cola_topologica = deque([vertice for vertice in grados_entrada if grados_entrada[vertice] == 0])
    itinerario_resultado = []

    while len(cola_topologica) > 0:
        vertice_actual = cola_topologica.popleft()
        itinerario_resultado.append(vertice_actual)
        
        for vertice_adyacente in grafo_dirigido.adyacentes(vertice_actual):
            grados_entrada[vertice_adyacente] -= 1
            if grados_entrada[vertice_adyacente] == 0:
                cola_topologica.append(vertice_adyacente)

    if len(itinerario_resultado) != len(grafo_dirigido.obtener_vertices()): 
        return None
    
    return itinerario_resultado

def ciclo_euleriano(grafo_rutas, origen): 
    if origen not in grafo_rutas.obtener_vertices():
        raise ValueError("El origen no existe.")

    # condicion de Euler es que todos los vertices tienen que tener grado par
    cantidad_total_aristas = 0
    for vertice in grafo_rutas.obtener_vertices():
        grado_vertice = len(grafo_rutas.adyacentes(vertice))
        cantidad_total_aristas += grado_vertice
        
        if grado_vertice % 2 != 0: 
            return None, 0
    
    cantidad_total_aristas //= 2  # divido por 2 porque el grafo es no dirigido y contamos el doble

    #hago una copia local de las adyacencias porque Hierholzer implica "consumir" aristas
    adyacencias_temporales = {vertice: set(grafo_rutas.adyacentes(vertice)) for vertice in grafo_rutas.obtener_vertices()} 
    
    camino_final = [] 

    # llamo a la aux nueva
    _dfs_hierholzer(origen, adyacencias_temporales, camino_final)
    camino_final.reverse()

    if len(camino_final) - 1 != cantidad_total_aristas:
        return None, 0

    tiempo_total_viaje = 0
    
    for indice_camino in range(len(camino_final) - 1):
        tiempo_total_viaje += grafo_rutas.peso_arista(camino_final[indice_camino], camino_final[indice_camino+1])

    return camino_final, tiempo_total_viaje

def arbol_tendido_minimo_prim(grafo_rutas):
    arbol_minimizado = Grafo(es_dirigido=False)
    
    for vertice in grafo_rutas.obtener_vertices():
        arbol_minimizado.agregar_vertice(vertice)

    vertice_arranque = grafo_rutas.vertice_aleatorio()  
    vertices_visitados = set([vertice_arranque])
    
    heap_aristas = []
    #guardo tuplas (peso, origen, destino) de los adyacentes del nodo inicial
    for vertice_adyacente in grafo_rutas.adyacentes(vertice_arranque):
        peso = grafo_rutas.peso_arista(vertice_arranque, vertice_adyacente)
        heapq.heappush(heap_aristas, (peso, vertice_arranque, vertice_adyacente))

    peso_total_arbol = 0 

    while len(heap_aristas) > 0:
        peso_menor, vertice_origen, vertice_destino = heapq.heappop(heap_aristas)
        
        # si el destino ya esta en el arbol, esta arista tendria que generar un ciclo asi que la ignoro
        if vertice_destino in vertices_visitados:
            continue

        vertices_visitados.add(vertice_destino)
        arbol_minimizado.agregar_arista(vertice_origen, vertice_destino, peso_menor)
        peso_total_arbol += peso_menor

        # agrego al heap las nuevas aristas descubiertas desde este nuevo vertice
        for nuevo_adyacente in grafo_rutas.adyacentes(vertice_destino):
            if nuevo_adyacente not in vertices_visitados:
                nuevo_peso = grafo_rutas.peso_arista(vertice_destino, nuevo_adyacente)
                heapq.heappush(heap_aristas, (nuevo_peso, vertice_destino, nuevo_adyacente))

    #si no llego a visitar todos los vertices, el grafo no era conexo
    if len(vertices_visitados) != len(grafo_rutas.obtener_vertices()):
        return None, 0

    return arbol_minimizado, peso_total_arbol
