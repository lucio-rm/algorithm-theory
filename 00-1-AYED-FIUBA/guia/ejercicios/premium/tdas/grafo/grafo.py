class Grafo:
    def __init__(self):
        # Un diccionario que guarda { vertice: { adyacente: peso, ... } }
        self.vertices = {} 

    def agregarVertice(self, v):
        if v not in self.vertices:
            self.vertices[v] = {} # O(1)

    def agregarArista(self, v, w, peso=1):
        # En un grafo dirigido, v apunta a w
        self.vertices[v][w] = peso # O(1)

    def adyacentes(self, v):
        return list(self.vertices[v].keys()) # O(1) obtener las claves

    def peso(self, v, w):
        return self.vertices[v][w] # O(1)