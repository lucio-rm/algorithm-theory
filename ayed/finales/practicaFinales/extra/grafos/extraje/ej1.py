"""
Enunciado ejercicio:
Escribí un algoritmo que, dado un grafo dirigido que representa la red de importaciones de paquetes en un proyecto de Go, devuelva True si existen dependencias circulares complejas (más de un módulo envuelto en un ciclo) usando el algoritmo para hallar las Componentes Fuertemente Conexas (CFC) de Tarjan. 
Si alguna CFC tiene más de 1 vértice, devolvé True, si todas tienen 1, devolvé False. 
No te olvides del set de "apilados".
Pista: Solo tenés que adaptar mínimamente la receta estándar de Tarjan.

"""

"""
PLANTEO: Tarjan Estándar
Hacemos un DFS iterando por todos los vértices (para soportar grafos desconexos).
Usamos un arreglo/lista `contador` (para simular un puntero/referencia al reloj).
En el post-order del DFS (después de visitar a los hijos), actualizamos el `mas_bajo` de los padres.
"""
from tdas import Grafo, Pila

def tarjan_cfc(grafo):
    visitados = set()
    apilados = set()
    pila = Pila()
    orden = {}
    mas_bajo = {}
    todas_las_cfc = []
    reloj = [0] # Usamos una lista para mutarlo por referencia en Python
    
    for v in grafo.obtener_vertices():
        if v not in visitados:
            _dfs_tarjan(grafo, v, visitados, apilados, pila, orden, mas_bajo, reloj, todas_las_cfc)
            
    return todas_las_cfc

def _dfs_tarjan(grafo, v, visitados, apilados, pila, orden, mas_bajo, reloj, todas_las_cfc):
    orden[v] = mas_bajo[v] = reloj[0]
    reloj[0] += 1
    visitados.add(v)
    apilados.add(v)
    pila.apilar(v)
    
    for w in grafo.obtener_adyacentes(v):
        if w not in visitados:
            _dfs_tarjan(grafo, w, visitados, apilados, pila, orden, mas_bajo, reloj, todas_las_cfc)
            # Al volver del hijo, me quedo con el mas bajo entre el mio y el de mi hijo
            mas_bajo[v] = min(mas_bajo[v], mas_bajo[w])
        elif w in apilados:
            # Arista de retroceso: me actualizo con el ORDEN de la arista visitada
            mas_bajo[v] = min(mas_bajo[v], orden[w])
            
    # Si soy la raíz de una CFC, desapilo
    if orden[v] == mas_bajo[v]:
        nueva_cfc = []
        while True:
            u = pila.desapilar()
            apilados.remove(u)
            nueva_cfc.append(u)
            if u == v:
                break
        todas_las_cfc.append(nueva_cfc)

"""
COMPLEJIDAD: O(V + E)
Temporal: El for principal y el DFS aseguran que visitamos cada vértice a lo sumo 1 vez O(V) y cada arista a lo sumo 1 vez O(E). Las operaciones de Sets y Pilas son O(1).
Espacial: O(V) por los diccionarios, sets, la pila y la recursividad.
"""



"""
PLANTEO: Dependencia Circular
Es exactamente igual a Tarjan, pero con una pequeña modificación:
Si en el momento de crear la `nueva_cfc` contamos que desapilamos MÁS DE UN elemento, entonces existe un ciclo real. Retornamos True cortando todo.
"""
def tiene_dependencia_circular(grafo):
    visitados = set()
    apilados = set()
    pila = Pila()
    orden = {}
    mas_bajo = {}
    reloj = [0]
    
    for v in grafo.obtener_vertices():
        if v not in visitados:
            if _dfs_ciclos(grafo, v, visitados, apilados, pila, orden, mas_bajo, reloj):
                return True
    return False

def _dfs_ciclos(grafo, v, visitados, apilados, pila, orden, mas_bajo, reloj):
    orden[v] = mas_bajo[v] = reloj[0]
    reloj[0] += 1
    visitados.add(v)
    apilados.add(v)
    pila.apilar(v)
    
    for w in grafo.obtener_adyacentes(v):
        if w not in visitados:
            if _dfs_ciclos(grafo, w, visitados, apilados, pila, orden, mas_bajo, reloj):
                return True
            mas_bajo[v] = min(mas_bajo[v], mas_bajo[w])
        elif w in apilados:
            mas_bajo[v] = min(mas_bajo[v], orden[w])
            
    if orden[v] == mas_bajo[v]:
        elementos_cfc = 0
        while True:
            u = pila.desapilar()
            apilados.remove(u)
            elementos_cfc += 1
            if u == v:
                break
        # LA MAGIA DEL EJERCICIO:
        if elementos_cfc > 1:
            return True
            
    return False
    
"""
COMPLEJIDAD: Igual que el estándar, O(V + E) en tiempo y O(V) en espacio. Cortar antes solo mejora el caso promedio.
"""