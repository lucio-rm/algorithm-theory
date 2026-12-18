"""
ejercicio 4: Bellman-Ford (Variante Ciclo Negativo)
En un videojuego, el mapa es un grafo dirigido pesado. Los vertices son zonas y las aristas son portales. El peso de cada arista representa el cambio en los Puntos de Vida (HP) del jugador al cruzarlo (pesos positivos te curan, pesos negativos te lastiman).
Implementar un algoritmo que determine si el jugador puede quedar atrapado en un "Bucle Mortal": un ciclo de portales tal que, si el jugador da una vuelta completa al ciclo, su HP total disminuye indefinidamente.
Devolver True si existe un Bucle Mortal, False si no. Indicar complejidad.
"""

"""
planteo:
Tu análisis fue casi perfecto. Grafo dirigido pesado, con posibilidad de "curarte o hacerte concha" (pesos negativos). Pide detectar un "Bucle Mortal" (ciclo de peso negativo).
Tu pregunta fue: "¿Qué es la i en el for?". 
Respuesta: En un grafo de V vértices, el camino más largo posible SIN REPETIR vértices tiene exactamente V-1 aristas. Por eso, el algoritmo relaja todas las aristas V-1 veces. Si al dar una vuelta MÁS (la vuelta V) alguna distancia sigue bajando, es porque encontraste un ciclo que te resta infinitamente.
Detalle de tu código: Si hacés Bellman Ford desde un solo origen aleatorio, podés no llegar a una zona del mapa que esté desconectada. El truco (para no poner un origen falso) es inicializar TODAS las distancias en 0 en lugar de infinito. Así, simulas que arrancaste al mismo tiempo de todos lados.
"""
from tdas import Grafo

def tiene_bucle_mortal(grafo):
    distancias = {}
    
    # Inicializo todas las distancias en 0. 
    # Esto simula un super-vertice origen conectado a todos con peso 0.
    for v in grafo.obtener_vertices():
        distancias[v] = 0
        
    vertices = grafo.obtener_vertices()
    V = len(vertices)
    
    # Armo una lista de aristas plana: (origen, destino, peso)
    aristas = []
    for v in vertices:
        for w in grafo.adyacentes(v):
            aristas.append((v, w, grafo.peso_arista(v, w)))
            
    # Relajacion: V - 1 veces
    for i in range(V - 1):
        hubo_cambios = False
        for origen, destino, peso in aristas:
            if distancias[origen] + peso < distancias[destino]:
                distancias[destino] = distancias[origen] + peso
                hubo_cambios = True
        
        # Optimizacion: si en una vuelta entera no cambio nada, ya termino
        if not hubo_cambios:
            break
            
    # Vuelta V: Chequeo de ciclo negativo
    for origen, destino, peso in aristas:
        if distancias[origen] + peso < distancias[destino]:
            return True # ¡Bucle mortal detectado!
            
    return False

"""
Complejidad:
Temporal: O(V * E). Explicación paso a paso: El algoritmo tiene dos loops anidados. El loop exterior se ejecuta V - 1 veces. El loop interior itera sobre una lista pre-armada que contiene exactamente E aristas. En cada paso se hace una suma y una comparación, lo cual es O(1) constante. Al multiplicar el loop externo por el interno nos da O(V * E). El chequeo final es un for de O(E). Total: O(V * E) + O(E) = O(V * E).
Espacial: O(V + E) porque armé una lista auxiliar con las E aristas y un diccionario con las V distancias.
"""