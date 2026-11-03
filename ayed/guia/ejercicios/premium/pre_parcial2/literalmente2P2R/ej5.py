"""
El famoso delincuente Walter El Peligroso solicita nuestra ayuda nuevamente y, dadas las bien remuneradas experiencias previas, seguiremos brindándola.
Con el crecimiento del negocio, Walter hizo un trabajo bastante completo, ha trazado un mapa con la ubicación y caminos de todas las fabricas de cristales de filtro azul que se utilizan para fabricar, digamos, lentes de descanso. Necesita que pueda haber un camino que conecte a cada par de fabricas entre si, para mantener una cadena de suministro.
De hecho, para cada par de fabricas identificó cuantos policias que nos encontramos en total. A su vez identifico 3 de esos caminos (directos entre dos fábricas) que su cuñado utiliza todos los dias para su negocio de agua mineral. Walter nos prohíbe que esos caminos sean parte de la red de suministro.

a. Modelar la información disponible en un grafo que nos ayude a resolver el problema, explicar en detalle qué representan los vértices y las aristas.

b. Dado un grafo como el modelado en el punto (a), dar un algoritmo que identifique qué caminos (directos) deben ser parte de la cadena de suministro. Indicar yjustificar la complejidad del algoritmo implementada en función de las variables del problema. Prestar atención a los detalles de este problema para dar la complejidad.


"""

class UnionFind:
    """Estructura auxiliar para el algoritmo de Kruskal"""
    def __init__(self, vertices):
        self.padre = {v: v for v in vertices}
    
    def buscar(self, v):
        if self.padre[v] == v:
            return v
        self.padre[v] = self.buscar(self.padre[v]) # Compresión de caminos
        return self.padre[v]
        
    def union(self, v, w):
        raiz_v = self.buscar(v)
        raiz_w = self.buscar(w)
        if raiz_v != raiz_w:
            self.padre[raiz_v] = raiz_w
            return True
        return False

def cadena_suministro_optima(grafo):
    """
    Identifica qué caminos deben formar la red de suministros minimizando la 
    cantidad de policías totales utilizando el algoritmo de Kruskal (MST).
    """
    caminos_elegidos = []
    aristas = []
    
    # 1. Extraemos todas las aristas únicas del grafo con sus respectivos pesos
    # Para evitar duplicados en grafo no dirigido, podemos usar un set de control
    visitados = set()
    for v in grafo.obtener_vertices():
        for vecino, peso in grafo.obtener_adyacentes_con_peso(v):
            if (vecino, v) not in visitados:
                aristas.append((peso, v, vecino))
                visitados.add((v, vecino))
                
    # 2. Ordenamos las aristas de menor a mayor peso (Menos policías primero)
    aristas.sort()
    
    # 3. Inicializamos Union-Find para controlar la conectividad sin ciclos
    vertices = grafo.obtener_vertices()
    uf = UnionFind(vertices)
    
    # 4. Procesamiento de Kruskal
    for peso, v, vecino in aristas:
        # Si v y vecino no pertenecen al mismo componente, unimos y elegimos la ruta
        if uf.union(v, vecino):
            caminos_elegidos.append((v, vecino))
            
            # Condición de parada óptima: un MST en un grafo conectado 
            # siempre tiene exactamente V - 1 aristas.
            if len(caminos_elegidos) == len(vertices) - 1:
                break
                
    return caminos_elegidos

# ===============================================================================
#                        JUSTIFICACIÓN DE LA COMPLEJIDAD TEMPORAL
# ===============================================================================
# Definimos V como la cantidad de fábricas (vértices) y E como la cantidad de 
# caminos posibles entre ellas (aristas).
# 
# Desglose del costo del algoritmo de Kruskal paso a paso:
# 
# 1. Recorrer el grafo para extraer las aristas toma tiempo O(V + E) al explorar 
#    las adyacencias del sistema físico.
# 2. El ordenamiento de las E aristas ('aristas.sort()') toma un tiempo de O(E * log E).
# 3. El ciclo principal procesa las aristas aplicando operaciones de Union-Find. 
#    Gracias a la optimización de compresión de caminos, cada operación de 'buscar' 
#    y 'union' toma tiempo constante amortizado O(α(V)), el cual es virtualmente O(1). 
#    Para las E aristas, esto toma O(E).
# 
# COMPLEJIDAD TEMPORAL TOTAL (Peor y Caso Promedio):
# T(V, E) = O(V + E) + O(E * log E) + O(E) -> Simplificando términos dominantes:
# 
# 👉 O(E * log E)
# 
# Propiedad asintótica del grafo: Dado que en el peor de los casos un grafo puede 
# tener a lo sumo E <= V² aristas, por propiedades de los logaritmos sabemos que 
# log(E) <= log(V²) -> 2 * log(V). Al descartar constantes multiplicativas, la 
# complejidad de Kruskal también se puede expresar de forma equivalente como:
# 
# 👉 O(E * log V)
# ===============================================================================
