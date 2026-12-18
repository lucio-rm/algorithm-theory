"""
ejercicio 9: El Bucle Temporal (Bellman-Ford)
Un viajero del tiempo tiene un mapa del multiverso modelado como un grafo dirigido y pesado. Los vertices son lineas temporales y las aristas son portales. El peso de la arista es la cantidad de años que avanzas (pesos positivos) o retrocedes (pesos negativos) al cruzar el portal.
El viajero quiere saber si existe algun camino cerrado (un ciclo) que le permita viajar al pasado indefinidamente (es decir, que la suma neta de años en ese ciclo sea negativa).
Sabiendo que el grafo puede no ser fuertemente conexo (puede haber partes inalcanzables desde otras), implementar un algoritmo que devuelva True si existe al menos un bucle de este tipo en todo el mapa, o False en caso contrario.
Indicar y justificar la complejidad temporal.
"""

