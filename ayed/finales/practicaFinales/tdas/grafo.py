class Grafo:
    # el TDAGrafo lo implemente pensandolo como lista de adyacencias


    def __init__(self, es_dirigido=False):
        
        # inicializa el grafo O(1)
        self.vertices = {} #{vertice: {vertice_adyacente: peso}}
        self.es_dirigido = es_dirigido

    def agregar_vertice(self, v):
        # agrega un vertice al grafo si no existe O(1)
        if v not in self.vertices:
            self.vertices[v] = {}


    def borrar_vertice(self, v):
        """
        borra un vertice y todas las aristas que estan sobre el
        manda ValueError si el vertice no existe  (seria como un panic en Go)
        O(V) si es dirigido, O(E_v) si no es dirigido (E_v es el grado de v)
        """
        if v not in self.vertices:
            raise ValueError(f"Ojo que el vertice {v} no existe en el grafo.")

        #si el grafo es dirigido tengo que buscar quien apuntaba a "v" para borrar esa arista
        if self.es_dirigido:
            for vertice in self.vertices:
                if v in self.vertices[vertice]:
                    del self.vertices[vertice][v]
        else:
            # si no es dirigido, se exactamente quienes se conectan a "v" mirando sus adyacentes
            for adyacente in self.vertices[v]:
                del self.vertices[adyacente][v]

        del self.vertices[v]

    def agregar_arista(self, v, w, peso=1):
        """
        agrega una arista entre v y w con un peso dado. si el grafo no es dirigido agrega la arista en los dos lados
        manda ValueError si alguno de los vertices no existe. O(1)
        """
        if v not in self.vertices or w not in self.vertices:
            raise ValueError("Los dos vertices tienen que existir en el grafo.")
        
        self.vertices[v][w] = peso
        if not self.es_dirigido:
            self.vertices[w][v] = peso

    def borrar_arista(self, v, w):
        #elimina la arista entre v y w. manda ValueError si la arista no existe o si los vertices no existen. O(1)
        if v not in self.vertices or w not in self.vertices:
            raise ValueError("Los dos vertices tienen que existir en el grafo.")
        
        if w not in self.vertices[v]:
            raise ValueError(f"No existe arista entre {v} y {w}.")
        
        
        del self.vertices[v][w]
        if not self.es_dirigido:
            del self.vertices[w][v]


    
    def estan_unidos(self, v, w):
        #devuelve True si existe una arista que va de v a w. manda ValueError si alguno de los vértices no existe. también O(1)
        if v not in self.vertices or w not in self.vertices:
            raise ValueError("Los dos vertices tienen que existir en el grafo.")
        
        return w in self.vertices[v]

    def peso_arista(self, v, w):
        # devuelve el peso de la arista entre v y w. da ValueError si la arista no existe. O(1)
        if not self.estan_unidos(v, w):
            raise ValueError(f"No existe arista entre {v} y {w}.") 
        
        return self.vertices[v][w]

    def obtener_vertices(self):
        # devuelve una lista con todos los vértices del grafo. O(V)
        return list(self.vertices.keys())

    
    def adyacentes(self, v):
        # devuelve una lista con los vertices adyacentes a v. da ValueError si el vertice no existe. O(E_v) donde E_v es el grado de salida de v
        if v not in self.vertices:
            raise ValueError(f"Ojo que el vertice {v} no existe en el grafo.")
        return list(self.vertices[v].keys())
    
    def vertice_aleatorio(self):
        """
        Devuelve un vertice cualquiera del grafo. Util para ciertos algoritmos. manda ValueError si el grafo esta vacio
        tengo entendido que es O(1) (mas que nada por la forma en que funcionan los iteradores de dicc en python)
        """
        if not self.vertices:
            raise ValueError("El grafo esta vacio.")
        
        # iter() saca un iterador de las claves, next() saca el primero que encuentra
        return next(iter(self.vertices))
