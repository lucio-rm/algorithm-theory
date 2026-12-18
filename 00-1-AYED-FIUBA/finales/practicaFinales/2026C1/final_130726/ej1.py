"""
Enunciado ejercicio 1:

Como entrada en calor: Escribir el algoritmo de Prim para obtener el árbol de tendido mínimo de un grafo. 
Indicar y justificar su complejidad

Se espera que respondas: Explicar para qué nos sirve utilizar un Heap para el algoritmo de Prim. ¿Qué ventajas tiene? ¿Por qué no se hace otra cosa (como ordenar previamente como en Kruskal; ir buscando el mínimo sobre un arreglo; o alguna otra idea...)? Se espera un desarrollo que demuestre los conocimientos aprendidos durante la cursada, además del entendimiento del algoritmo.


"""

"""
Comentario del planteo:

- Tu error MÁS grave de Prim: desencolás del Heap y lo metés directamente al MST sin preguntar si ese vértice YA FUE VISITADO. En el Heap podés tener el mismo vértice encolado 5 veces con distintos pesos porque lo viste desde distintos vecinos. Si no verificás si ya está en el MST al desencolar, vas a meter ciclos y aristas repetidas.

- Un MST es un árbol de tendido mínimo, por ende se forma por ARISTAS (origen, destino, peso). Vos estás devolviendo una lista de vértices. Eso no es un árbol.

- Te pedían justificar POR QUÉ usar un Heap. Tu respuesta fue muy vaga. La respuesta real: Prim necesita obtener la arista de menor peso disponible de forma constante. Si usáramos un arreglo, buscar el mínimo tomaría O(V) por cada paso, haciendo que el algoritmo sea O(V^2). El Heap nos da el mínimo en O(1) y desencolar cuesta O(log V), logrando O(E log V). No ordenamos todo al principio (como Kruskal) porque en Prim las aristas disponibles van cambiando a medida que el árbol crece (no conocemos todas las aristas válidas desde el día 1, descubrimos el grafo paso a paso).
"""

from tdas import Grafo, Heap

def prim(grafo):
    if grafo.esta_vacio():
        return []
    
    origen = grafo.obtener_vertice_aleatorio()
    visitados = set()
    visitados.add(origen)
    
    mst = [] # Guardaremos tuplas (origen, destino, peso)
    
    """
    fMin = func(a, b int) int {
        return a - b 
    }
    y poner fMin en lo de crearHeap.
    se puede hacer , porque es el final.
    ---> lo digo para que no te compliques con lo de lambda
    """
    
    
    # Heap de minimos comparando por el peso de la arista (indice 2 de la tupla)
    heap = Heap.crear_heap_minimos(lambda a, b: a[2] - b[2])
    
    # Encolamos las aristas iniciales
    for ady in grafo.obtener_adyacentes(origen):
        heap.encolar((origen, ady, grafo.obtener_peso(origen, ady)))
        
    while not heap.esta_vacio():
        v_origen, v_destino, peso = heap.desencolar()
        
        # ACA ESTA LA CLAVE QUE TE FALTO:
        if v_destino in visitados:
            continue
            
        visitados.add(v_destino)
        mst.append((v_origen, v_destino, peso))
        
        for ady in grafo.obtener_adyacentes(v_destino):
            if ady not in visitados:
                heap.encolar((v_destino, ady, grafo.obtener_peso(v_destino, ady)))
                
    return mst
"""
Complejidad:
Temporal: O(E log V). siendo E las aristas, y V los vertices del grafo.
En el peor caso, encolamos todas las E aristas del grafo en el Heap. 
Desencolar y encolar en un Heap de tamaño E cuesta O(log E). 
Como E a lo sumo llega a ser V^2, log(E) <= log(V^2) = 2 log(V) = O(log V). Por ende, E operaciones de Heap cuestan O(E log V).
Espacial: O(V + E) para el Set de visitados y el Heap que puede llegar a almacenar E aristas.

"""
