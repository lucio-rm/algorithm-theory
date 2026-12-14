"""
--------------------------------------------------------------------------------
[BT - EJERCICIO 9] Coloreo de Boquita (Optimizacion)
--------------------------------------------------------------------------------
Dado un grafo no dirigido G = (V, E) donde cada vertice v tiene un peso
positivo w(v), se desea pintar cada vertice con uno de 4 colores: Azul,
Amarillo, Rojo o Blanco, de forma que ningun par de vertices adyacentes
comparta color.

Pintar un vertice de Azul o Amarillo tiene penalidad 0; pintarlo de Rojo o
Blanco suma una penalidad igual a w(v). Implementar un algoritmo por
backtracking que obtenga un 4-coloreo valido que minimice la suma total de
penalidades (o devuelva None si el grafo no es 4-coloreable).

Ejemplo: En un triangulo (A-B-C) con pesos A: 10, B: 5, C: 2, el optimo pinta
A de Azul (0), B de Amarillo (0) y C de Rojo (2), logrando penalidad minima 2.

"""

"""
planteo:


"""