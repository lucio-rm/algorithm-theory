"""
ejercicio 5:
Una empresa de microservicios tiene su infraestructura modelada como un grafo NO dirigido, donde cada vértice es un servidor y las aristas son conexiones directas entre ellos.
Recientemente han sufrido caídas y notaron que si ciertos servidores se apagan, la red se divide en fragmentos aislados que no pueden comunicarse entre sí.
Implementar un algoritmo que reciba este grafo y devuelva una lista con los nombres de aquellos servidores "críticos" (aquellos cuya caída fragmentaría la red).
Indicar y justificar la complejidad de la función implementada.
"""

def servidores_criticos(grafo):
    visitados = set()
    orden = {}
    mb = {} # minimum back-edge (más bajo alcanzable)
    criticos = set()
    
    # Suponemos grafo conexo, arrancamos de un vertice cualquiera
    origen = grafo.obtener_vertice_aleatorio()
    
    # DFS recursivo con estado
    def dfs_tarjan(v, padre, tiempo):
        visitados.add(v)
        orden[v] = tiempo
        mb[v] = tiempo
        hijos = 0
        
        for w in grafo.adyacentes(v):
            if w == padre:
                continue
                
            if w in visitados: # Hay una arista de retroceso (ciclo)
                mb[v] = min(mb[v], orden[w])
            else:
                hijos += 1
                dfs_tarjan(w, v, tiempo + 1)
                
                # Al volver de la recursión, actualizo mi MB con el de mi hijo
                mb[v] = min(mb[v], mb[w])
                
                # Condición de Punto de Articulación:
                # Si el hijo no puede alcanzar un ancestro de 'v', 'v' es crítico
                if padre is not None and mb[w] >= orden[v]:
                    criticos.add(v)
                    
        # Caso especial para la raíz del DFS
        if padre is None and hijos >= 2:
            criticos.add(v)
            
    dfs_tarjan(origen, None, 0)
    return list(criticos)