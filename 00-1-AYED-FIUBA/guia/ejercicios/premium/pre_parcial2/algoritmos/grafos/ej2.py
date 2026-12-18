"""
ejercicio 2:
Dado el siguiente grafo dirigido G, representado por sus listas de adyacencias:
A: [B]
B: [C, D]
C: [A, F]
D: [E]
E: [F]
F: [D]

Realizar el seguimiento paso a paso del Algoritmo de Tarjan para hallar las Componentes Fuertemente Conexas (CFC), comenzando el recorrido desde el vértice A.
Debe mostrarse explícitamente y en cada paso de la recursión cómo evolucionan las estructuras auxiliares (orden, mb/low-link, pila, visitados) y en qué momento exacto se extrae y conforma cada CFC.

"""