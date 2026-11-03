"""
Enunciado ej5:
El famoso delincuente 'Walter El Peligroso' nos pide nuestra ayuda y, como nos ofrece mucho dinero, vamos a ayudarlo a pesar de que vaya en contra de nuestra moral. Resulta que Walter se encuentra en la ubicación 'v' y quiere llegar hasta su búnker, que es un lugar seguro, 'w'. Como su cuñado, que es policía, sabe que hay malechores por la zona cercana a 'v', dispuso que él y sus compañeros corten algunas rutas por las cuales deberían pasar eventualmente la gente que viene desde 'v'. Walter necesita escapar rápido, por lo cual nos pide que encontremos el camino mínimo (o uno de ellos) por los cuales puede llegar de 'v' a 'w' sin pasar por ninguno de los 'p' puntos estratégicos donde su cuñado ha colocado oficiales de la ley. 
Implementar una función que obtenga dicho camino, considerando que existe 'al menos' una solución posible. No modificar el grafo original.
Indicar y justificar la complejidad del algoritmo.

Considerar que:
1- Se tiene una funcion 'esPuntoEstrategico(v Vertice) bool' la cual devuelve en O(1) si en el punto 'v' hay oficiales de la ley o no.
2- Se debe implementar el algoritmo que reconstruya el camino mínimo.
3- el grafo es pesado.

"""


import heapq

def camino_escape_walter(grafo, v, w, es_punto_estrategico):
    """
    Encuentra el camino mínimo de costo desde 'v' hasta 'w' en un grafo pesado
    evitando los puntos estratégicos con oficiales de la ley.
    
    Parámetros:
    - grafo: Objeto Grafo Dirigido/No Dirigido con las primitivas:
             grafo.obtener_vertices() y grafo.obtener_adyacentes_con_peso(nodo)
    - v: Vértice de origen (ubicación actual de Walter)
    - w: Vértice de destino (el búnker seguro)
    - es_punto_estrategico: Función O(1) que devuelve True si hay policías en el nodo.
    """
    # Si el origen o el destino tienen policías, no hay camino posible
    if es_punto_estrategico(v) or es_punto_estrategico(w):
        return None

    # Diccionarios de distancias y padres para reconstruir el camino
    distancias = {nodo: float('inf') for nodo in grafo.obtener_vertices()}
    padres = {nodo: None for nodo in grafo.obtener_vertices()}
    
    distancias[v] = 0
    
    # Heap de prioridad de Python (guarda tuplas: (distancia_acumulada, nodo))
    heap_prioridad = [(0, v)]
    
    while heap_prioridad:
        dist_actual, nodo_actual = heapq.heappop(heap_prioridad)
        
        # Si ya llegamos al búnker, podemos cortar el Dijkstra antes
        if nodo_actual == w:
            break
            
        # Si encontramos un camino más corto al procesar este nodo en el heap, ignoramos el viejo
        if dist_actual > distancias[nodo_actual]:
            continue
            
        # Exploramos los vecinos. Asumimos que devuelve tuplas (vecino, peso_arista)
        for vecino, peso in grafo.obtener_adyacentes_con_peso(nodo_actual):
            
            # FILTRO CRUCIAL: Si el vecino tiene policías, Walter NO pasa por ahí
            if es_punto_estrategico(vecino):
                continue
                
            nueva_distancia = dist_actual + peso
            
            # Relajación de aristas clásica de Dijkstra
            if nueva_distancia < distancias[vecino]:
                distancias[vecino] = nueva_distancia
                padres[vecino] = nodo_actual
                heapq.heappush(heap_prioridad, (nueva_distancia, vecino))
                
    # RECONSTRUCCIÓN DEL CAMINO (Desde el destino 'w' hacia el origen 'v')
    camino = []
    actual = w
    
    # Vamos hacia atrás usando el diccionario de padres
    while actual is not None:
        camino.append(actual)
        actual = padres[actual]
        
    # Como lo armamos al revés (búnker -> origen), lo invertimos
    camino.reverse()
    
    return camino

# ===============================================================================
#                        JUSTIFICACIÓN DE LA COMPLEJIDAD TEMPORAL
# ===============================================================================
# 
# Definimos las variables estándar para el análisis de grafos:
# - V: Cantidad total de vértices (ubicaciones) en el grafo.
# - E: Cantidad total de aristas (rutas/caminos pesados) en el grafo.
# 
# Desglose del costo del algoritmo utilizando un Heap binario:
# 
# 1. Inicialización de estructuras:
#    - Crear los diccionarios de distancias y padres toma tiempo O(V).
# 
# 2. Bucle principal de Dijkstra:
#    - En el peor de los casos, cada vértice del grafo se extrae del heap de 
#      prioridad exactamente una vez. La operación 'heappop' toma O(log V). 
#      Para los V vértices, esto acumula un costo de O(V * log V).
#    - Por cada vértice procesado, se exploran todas sus aristas salientes. A lo 
#      largo de toda la ejecución del programa, cada arista 'E' se evalúa una sola vez.
#    - Dentro del bucle de aristas:
#      * La función 'es_punto_estrategico(vecino)' toma costo constante O(1).
#      * La inserción 'heappush' en el peor caso ocurre por cada arista que logra 
#        hacer una relajación exitosa, tomando un costo de O(log V). 
#        Para las E aristas, esto acumula un costo máximo de O(E * log V).
# 
#    Costo acumulado de la exploración: O(V * log V + E * log V) -> O((V + E) * log V).
# 
# 3. Reconstrucción del camino final:
#    - El bucle recorre el camino hacia atrás. Como no hay ciclos gracias a la 
#      naturaleza del camino mínimo, este recorrido está acotado por la cantidad 
#      máxima de vértices en el peor de los casos: O(V).
#    - Invertir la lista de tamaño máximo V toma tiempo lineal O(V).
# 
# COMPLEJIDAD TEMPORAL TOTAL (Peor Caso y Caso Promedio):
# T(V, E) = O(V) + O((V + E) * log V) + O(V)
# 
# Dominando los términos asintóticos de mayor crecimiento en Big-O, la complejidad 
# temporal final del algoritmo implementado es de orden:
# 
# 👉 O((V + E) * log V)
# 
# Esta complejidad es óptima para grafos pesados con pesos positivos. Al usar el 
# filtro 'es_punto_estrategico' directo en las transiciones, evitamos clonar el grafo 
# o modificar sus estructuras en memoria, manteniendo la eficiencia nativa de Dijkstra.
# ===============================================================================








"""
Explicacion para inutiles
Entendiendo el Ejercicio 5: El Escape de Walter (Dijkstra con Filtro)

Imaginate que usás Google Maps para ir de tu casa (v) a la casa de un amigo (w). Como la ciudad tiene lomas de burro, semáforos y avenidas, cada calle tiene un "peso" (tiempo en minutos). Google Maps usa Dijkstra para calcular el camino más rápido sumando esos minutos.

Ahora bien, supongamos que hay una manifestación gigante o un control policial en la Avenida Rivadavia. 
Vos sabés que si pasás por ahí te vas a quedar atrapado.

¿Cómo lo resuelve el algoritmo sin romper el mapa?
Cuando Dijkstra está parado en una esquina, mira las calles habilitadas y calcula: "Si voy por la calle A tardo 5 minutos, si voy por la calle B tardo 10".En el ejercicio de Walter hacemos exactamente lo mismo, pero le agregamos un patovica en la puerta de cada esquina (if es_punto_estrategico(vecino): continue).

Walter está en la esquina X.
Mira que puede ir a la esquina Y o a la esquina Z.
Le pregunta a la aplicación: ¿En la esquina Y hay policías? La función dice SÍ.

Walter borra esa opción de su mente, ni siquiera calcula cuántos minutos tardaría en llegar ahí. 
Directamente salta a mirar la esquina Z.
Al hacer este descarte en cada esquina, el algoritmo de Dijkstra sigue funcionando exactamente igual que siempre (buscando el camino más corto sumando los pesos de las calles), pero caminando únicamente por el "laberinto" de calles libres que dejaron los policías. Al llegar al búnker w, solo miramos el diccionario de padres hacia atrás para escribir la ruta de escape en un papel.

¿Lograste ver cómo el Orden Topológico es solo ir tachando materias sin correlativas, y el Escape de Walter es un GPS común que ignora las calles con piquetes? Si querés, podemos repasar qué parte técnica del código te cuesta unir con estas analogías.

"""