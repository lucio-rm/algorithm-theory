"""
PRIMITIVAS DEL TDA GRAFO:
agregar_vertice(self, v) # O(1)
agregar_arista(self, v, w, peso=1) # En un grafo dirigido, v apunta a w # O(1)
adyacentes(self, v) # O(1) obtener las claves
peso(self, v, w) # O(1)


Ejercicio resuelto: - pag 32
Implementar un algoritmo que, dado un grafo no dirigido, nos devuelva un ciclo dentro del mismo, si es que los tiene. Indicar el orden del algoritmo.




grafo no dirigido.
si tengo

	  A
   / \
  B---C

grafo(A) = [B, C] ?
un diccionario de listas es?
grafo = {A: [B, C], B: [A, C], C: [A, B]} asi seria?


"""
from tdas.grafo.grafo import Grafo

def tiene_ciclo(grafo):

    visitados = set()
    padre = {}
    for v in grafo.vertices:
        if v not in visitados:
            padre[v] = None
            if averiguoCiclo(grafo, v, visitados, padre):
                return True
    
    return False 

def averiguoCiclo(grafo, v, visitados, padre):
    visitados.add(v)
    for w in grafo.adyacentes(v):
        if w not in visitados:
            padre[w] = v
            if averiguoCiclo(grafo, w, visitados, padre):
                return True
        else:
            if w != padre[v]:
                return True
    return False




"""
de la guia:
"""
def obtener_ciclo_dfs(grafo):
    visitados = {}
    padre = {}
    for v in grafo:
        if v not in visitados:
            ciclo = dfs_ciclo(grafo, v, visitados, padre)
            if ciclo is not None:
                return ciclo
    return None

def dfs_ciclo(grafo, v, visitados, padre):
    visitados[v] = True
    for w in grafo.adyacentes(v):
        if w in visitados:
            if w != padre[v]:
                return reconstruir_ciclo(padre, w, v)
        else:
            padre[w] = v
            ciclo = dfs_ciclo(grafo, w, visitados, padre)
            if ciclo is not None:
                return ciclo
            
    return None

def reconstruir_ciclo(padre, inicio, fin):
    v = fin
    camino = []
    while v != inicio:
        camino.append(v)
        v = padre[v]
    camino.append(inicio)
    return camino.invertir()


"""
ORDEN:

vamos a pasar por cada vértice una vez, y solo una vez (a fin de cuentas, no volvemos a estar sobre un vértice ya visitado). 
Por cada vértice vemos sus aristas. Recordar que es muy importante no caer en la tentación de decir que entonces el algoritmo es O(V × E), porque si bien es cierto, es una muy mala cota. Por cada vértice pasamos por sus aristas, que distan de ser las totales del grafo. Si por cada vértice vemos sus aristas (y no las de todo el grafo), en total estamos viendo todas las aristas del grafo, dos veces (una por cada
extremo). Entonces, el orden será O(V + 2E) = O(V + E). Todo esto, considerando
que la implementación es con listas de adyacencias (implementadas con diccionarios, o bien siendo los vértices valores numéricos para indexar en un arreglo). 
Si fuera otra la implementación, obtener los adyacentes a un vértice dado nos costará más (O(V ), en el caso de una matriz de adyacencia, u O(E) en el caso de una matriz de incidencia).


Haciendo un poco más de análisis: ¿es acaso el caso de no tener ciclos nuestro peor
caso? Supongamos que el grafo es conexo, por simplifcación. Si el grafo no tiene
ciclos, y es conexo, necesariamente se trata de un árbol. Para este caso, |E| = |V|-1
por ende nuestro orden a fin de cuentas terminaría siendo O(V). 
¿Esto implica que entonces nuestro algoritmo es en realidad O(V )?
No, significa que ese, que a priori podíamos pensar que era nuestro peor caso, en realidad no lo es. 
Nuestro peor caso implica que haya un ciclo, pero tener la mala suerte de tardar en encontrarlo. 
Ya sea porque el vértice en el que se empieza el recorrido está lejos del ciclo, o por el orden aleatorio de las cosas.


"""

from collections import deque



def tieneCiclo(grafo, origen):
    visitados = set()
    
    padres = {}
    orden = {}
    
    cola = deque()
    
    padres[origen] = None
    orden[origen] = 0
    cola.append(origen)
    visitados.add(origen)
    
    while len(cola) > 0:
        v = cola.popleft()
        visitadosEmi = 0
        for w in grafo.adyacentes(v):
            if w not in visitados:
                
                visitados.add(w)
                orden[w] = orden[v] + 1
                padres[w] = v
                cola.append(w)
            else:
                visitadosEmi + 1
                if visitadosEmi > 1:
                    return True
                # if w != padres[v]:
                #     return True
    return False
    




graFO = {
    1: [3, 7]
    
}

