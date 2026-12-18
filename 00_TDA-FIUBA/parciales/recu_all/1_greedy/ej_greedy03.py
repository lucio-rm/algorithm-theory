"""
--------------------------------------------------------------------------------
[GREEDY - EJERCICIO 3] Minima Cantidad de Caminos Disjuntos en un Arbol
--------------------------------------------------------------------------------
Dado un grafo no dirigido que es un arbol T = (V, E), se desea descomponer el
conjunto de vertices V en la menor cantidad posible de caminos simples disjuntos
en vertices, de tal forma que todo vertice de T pertenezca a exactamente uno de
los caminos elegidos. (Notar que un unico vertice aislado cuenta como un camino
valido de longitud 0).

Implementar un algoritmo greedy que reciba el arbol T y devuelva la cantidad
minima de caminos simples disjuntos en vertices necesarios para cubrir todos los
vertices del arbol (y/o los caminos conformados).

Indicar y justificar la complejidad del algoritmo (el analisis debe estar
completo en funcion de V). Justificar por que es un algoritmo Greedy. ¿El
algoritmo da siempre la solucion optima? Si lo hace, justificar; si no, dar un
contraejemplo.

Ejemplo:
- En un arbol estrella con centro C y 4 hojas (H1, H2, H3, H4), el optimo son 3
    caminos: por ejemplo [H1, C, H2], [H3] y [H4].
- En un arbol que es una linea de 5 vertices, el optimo es 1 camino.

"""

"""
planteo:

- arbol T = (V, E)
- descomponer el conjunto de vertices V en la menor cantidad posible de caminos disjuntos
    - en cada camino, no se tienen que repetir vertices.
~ devolver la cantidad minima de caminos simples que terminen cubriendo todos los vertices de T

------

como primer instancia, pensaría en comenzar desde una hoja.
eso me va a a permitir empezar desde un comienzo de camino '0'.
en el primer camino voy a empezar desde una hoja hasta otra hoja.
en los siguientes, voy a empezar desde una hoja hasta chocarme con no poder seguir porque: 
    - o no hay mas vertices adyacentes en el camino para seguir avanzando
    - o los vertices adyacentes para seguir avanzando ya fueron "cubiertos"/visitados
.

"""

def caminos_disjuntos(arbol):
    if not arbol:
        return []

    visitados = set()
    CAMINOS = []

    grados = {}
    for v in arbol:
        grados[v] = len(arbol.adyacentes(v))

    hojas = []
    for v in grados:
        if grados[v] == 1: # es el unico caso que tiene 1 adyacente
            hojas.append(v)
        elif grados[v] == 0:
            CAMINOS.append(v) #son los que estan solos (vertices sin adyacentes) la unica forma de llegar es estar en esos mismo
    while hojas:
        vertice = hojas[0]
        if vertice not in visitados:
            caminardo = []
            caminardo = dfs(arbol, vertice, visitados, caminardo)
            CAMINOS.append(caminardo)
        hojas.remove(vertice)

    return CAMINOS

def dfs(arbol, origen, visitados, camino_actual):
    visitados.add(origen)
    camino_actual.append(origen)
    
    for w in arbol.adyacentes(origen):
        if w not in visitados:
            visitados.add(w)
            dfs(arbol, w, visitados, camino_actual)

    return camino_actual





"""
Justificacion de la Complejidad y Optimalidad

Complejidad temporal:
. recorro v vertices para calcular los grados
. recorro los v vertices para fijarme quienes tienen grado 1 y 0
. recorro las hojas (en el peor de los casos, devuelta V)
. hago un dfs (costo O(V + E))
complejidad temporal total: O(V + E)

Complejidad espacial: O(V)
. CAMINOS en el peor de los casos va a tener V vertices (ej: todos con grados 0)
. grados tambien
. visitados tambien
. DFS no va a romper el call stack



Optimalidad:
El algoritmo *es* optimo porque:
Empezando desde las puntas hacia el centro (el centro, porque se trata de un grafod e forma de arbol) recorro siempre que pueda todos los vertices.
Entonces , por absurdo, si encontraría más caminos de la solucion óptima, eso significa que en algoritmo original elegí recorrer un camino que no terminaba en una hoja'
hoja' = o hoja literal, o llegar a una "pared" donde los siguientes adyacentes ya estaban visitados.

Lo cual eso contradice el algoritmo y la selección de vértices en sí. 


Por lo que el algoritmo Greedy implementado, es óptimo.


¿ Por qué es Greedy ?
Porque en cada estado actual (cada hoja no visitada), elijo el óptimo local (el optimo local va a ser todo el camino hasta chocarme con no poder recorrer más vértices).
La regla Greedy es elegir siempre los caminos que empiezan con desde las hojas del árbol, e ir recorriendo con sus adyacentes (no visitados).
En la sucesión de óptimos locales, se logra el óptimo global, que es encontrar la menor cantidad de caminos disjuntos.

"""

"""
Correccion:

* **Ej 3 (Caminos Disjuntos en Árbol — Óptimo en $O(V)$):**
Peeling bottom-up (o post-order desde una raíz cualquiera). Cada nodo recibe caminos "abiertos" que suben desde sus hijos:
* Si recibe **0 o 1** camino abierto, sigue subiendo ese camino hacia su padre.
* Si recibe **$\ge 2$** caminos abiertos, **une 2 de ellos pasando por él** (cerrando 1 camino completo y desconectándose de su padre) y cierra el resto como caminos terminados.
* *Por qué es óptimo:* Un nodo solo puede participar en 1 camino (usar a lo sumo 2 aristas); unir 2 ramas hijas ahorra 1 camino sin desperdiciar aristas hacia arriba.




"""