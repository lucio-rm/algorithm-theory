"""
ejercicio 6: Escape del Laberinto (BFS por Niveles)
Un explorador esta atrapado en un laberinto modelado como un grafo no dirigido y no pesado. Los vertices son habitaciones y las aristas son pasillos.
El explorador arranca en la habitacion "INICIO" y debe llegar a la habitacion "FIN". El problema es que algunas habitaciones tienen trampas de fuego. El explorador cuenta con un traje ignifugo que tiene bateria para resistir exactamente 2 trampas de fuego. Si pisa una tercera habitacion con trampa, muere.
Implementar un algoritmo que reciba el grafo, el vertice INICIO, el vertice FIN, y un conjunto (set) con los nombres de las habitaciones que tienen trampas. El algoritmo debe devolver la menor cantidad de pasillos (aristas) que debe transitar para llegar al final sin morir. Si no es posible, devolver -1.
Indicar y justificar la complejidad.
"""

