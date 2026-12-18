"""
Se cuenta con un grafo que representa un árbol genealógico. Dicho grafo es un grafo dirigido y aciclico (para este ejercicio consideramos un universo sin viajes en el tiempo).
Los vértices representan personas de una familia, y una arista (v, w) indica que 'v' es antepasado directo de 'w'. 
Implementar una función que reciba un grafo de dichas características y un vértice (es decir, persona) y devuelva una lista con todos los *antepasados* de dicha persona. 
Indicar y justificar la complejidad de la función implementada.

"""
"""
planteo original tuyo:
"tengo que buscar a los que apuntan al origen, y los que apuntan a estos. (bfs o dfs?) como encuentor al que le apunta al origen? no es adyacente. pero Origen es adyacente de ese. no se."

Tu traba es un problema clásico de representación de grafos. En una Lista de Adyacencias (la representación estándar), vos sabes a quién apuntas, pero NO sabes quién te apunta a vos. Es decir, podes saber quiénes son los "hijos" de una persona, pero no podés saber directamente quiénes son sus "padres" (antepasados).

¿Cómo se resuelve en un parcial?
¡Pidiendo el Grafo Invertido! (O "Traspuesto").
Si vos tenés A -> B (A es padre de B), en el grafo invertido vas a tener B -> A (B viene de A).
Una vez que invertiste el grafo, tu "origen" ahora sí tiene como adyacentes directos a sus padres. Y los adyacentes de sus padres son sus abuelos, etc.
Simplemente corrés un BFS o DFS desde tu origen sobre el GRAFO INVERTIDO, metiendo en una lista a todos los visitados.

Nota: El enunciado dice que es un Grafo Dirigido Acíclico (DAG). Esto te garantiza que, al buscar hacia atrás, nunca vas a entrar en un bucle infinito (nadie es su propio abuelo).
"""
from tdas import Grafo
from collections import deque

def obtener_antepasados(grafo, origen):
    # Paso 1: Crear el grafo invertido
    # Esto es una funcion auxiliar muy comun en parciales
    grafo_invertido = invertir_grafo(grafo)

    # Si la persona no existe en el grafo
    if origen not in grafo_invertido.obtener_vertices():
        return []
        
    antepasados = []
    visitados = set()
    cola = deque()

    # Empezamos desde el origen, pero el origen NO es antepasado de si mismo
    visitados.add(origen)
    cola.append(origen)

    # Paso 2: BFS sobre el grafo invertido
    while len(cola) > 0:
        actual = cola.popleft()
        
        # Sus adyacentes (en el invertido) son sus padres/abuelos
        for ancestro in grafo_invertido.adyacentes(actual):
            if ancestro not in visitados:
                visitados.add(ancestro)
                antepasados.append(ancestro)
                cola.append(ancestro)
    return antepasados

def invertir_grafo(grafo):

    invertido = Grafo(es_dirigido=True)

    for v in grafo.obtener_vertices():
        invertido.agregar_vertice(v)
        
    for v in grafo.obtener_vertices():
        for w in grafo.adyacentes(v):
            # Si en el original es v -> w, aca agrego w -> v
            invertido.agregar_arista(w, v)
            
    return invertido
"""
Complejidad:
Temporal: O(V + E)
Justificación: Invertir el grafo requiere recorrer todos los vértices y todas sus aristas, lo que cuesta O(V + E) donde V es la cantidad de personas y E es la cantidad de relaciones parentales.
Luego, realizamos un BFS comenzando desde el nodo origen sobre el grafo invertido. En el peor de los casos (donde el origen es descendiente de todo el resto del árbol genealógico), visitaremos todos los vértices y aristas del grafo invertido. Un recorrido BFS completo toma O(V + E) asumiendo operaciones constantes de encolado/desencolado y búsqueda en Set.
Por lo tanto, O(V + E) + O(V + E) = O(V + E).

Espacial: O(V + E)
Justificación: La creación del grafo invertido requiere instanciar una nueva estructura completa en memoria, lo que ocupa O(V + E) espacio. Adicionalmente, el Set de 'visitados', la cola del BFS y la lista de retorno 'antepasados' ocuparán a lo sumo O(V) espacio. Asintóticamente domina O(V + E).
"""