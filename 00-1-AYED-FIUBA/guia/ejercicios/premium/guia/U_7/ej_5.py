'''

pag 36 - 7.5: -
(***) Implementar un algoritmo que, dado un grafo dirigido, nos devuelva un ciclo dentro del mismo, si es que lo tiene. Indicar el orden del algoritmo.

'''


def tiene_ciclo_dirigido(grafo):
    visitados = set()
    en_camino = set() # Los nodos "Gris" (los que estoy pisando en esta rama)
    
    for v in grafo.vertices:
        if v not in visitados:
            if dfs_ciclo_dirigido(grafo, v, visitados, en_camino):
                return True
    return False

def dfs_ciclo_dirigido(grafo, v, visitados, en_camino):
    # 1. Piso el vértice AHORA MISMO
    en_camino.add(v)
    
    for w in grafo.adyacentes(v):
        # 2. Si veo un vecino que AHORA MISMO estoy pisando... ¡Muerde la cola! ¡Ciclo!
        if w in en_camino:
            return True
            
        if w not in visitados:
            if dfs_ciclo_dirigido(grafo, w, visitados, en_camino):
                return True
                
    # 3. Terminé de explorar toda esta rama. Me retiro del vértice.
    en_camino.remove(v)
    visitados.add(v)
    return False


"""
COMPLEJIDAD?

"""