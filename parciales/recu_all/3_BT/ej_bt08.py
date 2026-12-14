"""

--------------------------------------------------------------------------------
[BT - EJERCICIO 8] Edge Bipartization Minimo
--------------------------------------------------------------------------------
Dado un grafo no dirigido G = (V, E), el problema de Edge Bipartization en su
version de optimizacion consiste en encontrar la menor cantidad posible de
aristas a eliminar del grafo de tal manera que el grafo resultante sea
bipartito.

Implementar un algoritmo por backtracking que devuelva la cantidad minima de
aristas a eliminar y cuales son dichas aristas. Pueden asumir implementada una
funcion es_bipartito(grafo) que devuelve True si el grafo es bipartito y False
en caso contrario (o bien implementarla aparte con BFS).

Ejemplo: En un triangulo (A-B, B-C, A-C) basta eliminar 1 arista cualquiera.
En un grafo completo K4 (4 vertices todos conectados entre si), la solucion
optima elimina 2 aristas (por ejemplo, (A,B) y (C,D), dejando un ciclo de 4).

"""

"""
planteo:


"""