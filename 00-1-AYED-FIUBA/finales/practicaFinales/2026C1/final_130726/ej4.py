"""
Enunciado ejercicio 4:

Quique tiene que comunicarle a su familia, amigos y allegados que será padre. Como sabe que esta noticia es muy impactante, quiere imponer una serie de restricciones para difundirla. Sabe, por ejemplo, que su madre debe saberlo antes que nadie, y es importante que su mejor amigo de la facultad se entere antes que los del grupo de fútbol, y así con varias dependencias más. Quiere determinar un orden correcto en el cuál comunicar la noticia, que mantenga estas restricciones.

Explicar cómo modelarías este problema con grafos (ser detallados en esto). Implementar un algoritmo que reciba dicho grafo y devuelva un orden correcto. 

Indicar y justificar la complejidad del algoritmo implementado, en función de las variables del problema.



"""

"""
Comentario del planteo:
Un BFS NO HACE UN ORDEN TOPOLÓGICO a menos que uses el algoritmo de Kahn (Grados de entrada). Si hacés un BFS normal encolando un adyacente apenas lo ves, podés imprimir a un amigo al que había que avisarle después de la madre, simplemente porque la arista es directa.

Vertices: Personas.
Aristas: X -> Y significa "X debe enterarse antes que Y". (Arista dirigida).

Algoritmo: Calculamos los grados de entrada (cuántas dependencias previas tiene cada nodo). Encolamos los que tienen grado 0. Al desencolar, restamos 1 al grado de sus adyacentes.
"""

from tdas import Grafo, Cola

def orden_comunicacion(grafo):
    grados_entrada = {}
    
    # 1. Inicializo todos los grados en 0
    for v in grafo.obtener_vertices():
        grados_entrada[v] = 0
        
    # 2. Cuento los grados de entrada reales
    for v in grafo.obtener_vertices():
        for ady in grafo.obtener_adyacentes(v):
            grados_entrada[ady] += 1
            
    cola = Cola()
    orden = []
    
    # 3. Encolo a los que no tienen dependencias (ej: Quique)
    for v in grados_entrada:
        if grados_entrada[v] == 0:
            cola.encolar(v)
            
    # 4. Proceso la cola
    while not cola.esta_vacia():
        actual = cola.desencolar()
        orden.append(actual)
        
        for ady in grafo.obtener_adyacentes(actual):
            grados_entrada[ady] -= 1
            if grados_entrada[ady] == 0:
                cola.encolar(ady)
                
    # Verificación de ciclos (si hay un ciclo, no se encolaron todos)
    if len(orden) != len(grafo.obtener_vertices()):
        raise ValueError("Hay ciclo. No hay orden posible.")
        
    return orden
"""
Complejidad:
Temporal: O(V + E). Calcular grados de entrada es iterar todos los vértices y sus adyacencias. Luego, el ciclo While desencola cada vértice como mucho 1 vez y recorre cada arista como mucho 1 vez. Todo es O(V+E).
Espacial: O(V) para el diccionario de grados de entrada, la cola y el arreglo resultante.
"""