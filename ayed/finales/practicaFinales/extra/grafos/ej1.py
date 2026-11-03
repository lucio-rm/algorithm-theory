"""
ejercicio 1: El Atajo del Viajante (Dijkstra por Niveles)
Se tiene un mapa de rutas comerciales modelado como un grafo dirigido y pesado, donde los vertices son ciudades y las aristas son rutas con su respectivo tiempo de viaje en horas.
Contamos con un vehiculo que tiene una habilidad especial: el "Salto Hiperespacial". Este salto permite recorrer exactamente UNA arista del grafo reduciendo su tiempo de viaje a la mitad (division entera). Esta habilidad se puede utilizar a lo sumo UNA vez en todo el trayecto.
Implementar un algoritmo que reciba este grafo, una ciudad de origen y una ciudad de destino, y devuelva el tiempo minimo posible para realizar el viaje.
Indicar y justificar la complejidad del algoritmo propuesto.
"""

"""
planteo:
Como existe una condicion que cambia el peso de una ruta ("puedo dividir a la mitad el peso UNA sola vez"), el vertice normal "A" ya no me alcanza para saber como llegue ahi.
Tengo que desdoblar mi universo en dos "capas" o "niveles":
- Capa 0: Todavia NO use el salto. Mi estado es (vertice, False).
- Capa 1: YA use el salto. Mi estado es (vertice, True).

Entonces, mi diccionario de distancias no va a guardar distancias[vertice]. Va a guardar distancias[(vertice, estado_salto)].
Cuando evalue a mis vecinos, siempre voy a tener 2 opciones:
Opcion 1: Camino normal. Si no use el salto, sigo sin usarlo. Si ya lo use, sigo igual. El peso es el peso normal.
Opcion 2: ¡SALTO HIPERESPACIAL! Solo puedo hacerlo si mi estado actual es False. Si salto, mi nuevo estado pasa a True, y el peso se divide a la mitad.

El primero que llegue al destino (ya sea con estado True o False) habiendolo sacado del Heap, me garantiza el tiempo minimo absoluto.
"""

import heapq

def tiempo_minimo_hiperespacial(grafo, origen, destino):
    distancias = {}
    
    # Inicializo las distancias para ambos estados posibles
    for v in grafo.obtener_vertices():
        distancias[(v, False)] = float('inf') # (vertice, ya_use_salto)
        distancias[(v, True)] = float('inf')
        
    distancias[(origen, False)] = 0
    
    # El heap guarda tuplas de: (distancia_acumulada, vertice_actual, estado_salto)
    heap = []
    heapq.heappush(heap, (0, origen, False))
    
    while len(heap) > 0:
        dist_actual, v, use_salto = heapq.heappop(heap)
        
        # Si saque el destino del heap, como es Dijkstra, ya encontre el camino mas corto absoluto
        if v == destino:
            return dist_actual
            
        # Optimizacion: si encuentro un camino viejo y peor en el heap, lo ignoro
        if dist_actual > distancias[(v, use_salto)]:
            continue
            
        for w in grafo.adyacentes(v):
            peso_normal = grafo.peso_arista(v, w)
            
            # OPCION 1: Avanzo caminando normalmente (mantengo mi estado de salto intacto)
            if dist_actual + peso_normal < distancias[(w, use_salto)]:
                distancias[(w, use_salto)] = dist_actual + peso_normal
                heapq.heappush(heap, (distancias[(w, use_salto)], w, use_salto))
                
            # OPCION 2: Activo el Salto Hiperespacial AHORA MISMO
            # Solo puedo hacerlo si mi estado actual indica que NO lo use todavia (use_salto == False)
            if use_salto == False:
                peso_con_salto = peso_normal // 2
                
                # Al usar el salto, mi estado para el vecino 'w' pasa a ser True
                if dist_actual + peso_con_salto < distancias[(w, True)]:
                    distancias[(w, True)] = dist_actual + peso_con_salto
                    heapq.heappush(heap, (distancias[(w, True)], w, True))
                    
    # Si se vacia el heap y no llegue al destino
    return -1


"""
Complejidad:
Temporal: O(E log V). 
Justificacion: Estamos ejecutando el algoritmo de Dijkstra. La diferencia es que al desdoblar el grafo en estados, la cantidad de vertices en nuestra logica se duplica (ahora tenemos 2V vertices posibles, el estado False y el estado True) y la cantidad de aristas se triplica (las normales de la capa 0, las normales de la capa 1, y los saltos que conectan la capa 0 con la 1).
La complejidad original de Dijkstra es O(E log V). Reemplazando por nuestras nuevas dimensiones nos queda O(3E log 2V). Como las constantes (el 3 y el 2) se desprecian en la notacion Big-O, la complejidad temporal se mantiene exactamente igual al Dijkstra original: O(E log V).

Espacial: O(V)
Justificacion: El diccionario de distancias guarda 2 valores por cada vertice (estado True y False), lo que da 2V elementos. El Heap en el peor caso tendra aristas proporcionales, pero el espacio extra principal de las estructuras se mantiene acotado en O(V).
"""

