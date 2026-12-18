"""
--------------------------------------------------------------------------------
[EJERCICIO 6] Corte Maximo Ponderado (Max-Cut)
--------------------------------------------------------------------------------
El problema de Max-Cut (NP-Completo) se define de la siguiente manera: dado un
grafo no dirigido G = (V, E) donde cada arista e = (u, v) tiene un peso positivo
w(e), se desea particionar el conjunto de vertices V en dos subconjuntos
disjuntos A y B (con A U B = V) de forma de maximizar la suma de los pesos de
las aristas que "cruzan" el corte (es decir, aquellas aristas que tienen un
extremo en A y el otro extremo en B).

Implementar un modelo de programacion lineal que resuelva Max-Cut. Indicar la
cantidad de inecuaciones definidas en el modelo en funcion de |V| y |E|.

Ejemplo: Si G es un triangulo con vertices {1, 2, 3} y todas las aristas de
peso 10, al elegir A = {1} y B = {2, 3} cruzan el corte las aristas (1,2) y
(1,3), logrando el optimo de peso 20.

"""
"""
planteo:


1. Datos y Constantes

- grafo G = (V, E)
    - cada arista e = (u, v) tiene un peso positivo w(e)


2. Variables

- g_v: variable continua. "ganancia que aporta v por sus aristas que cruzan". v ∈ V.
- X_v: variable binaria entera ∈ {1, 0} . v ∈ V
Tiene valor 1 si el vertice pertenece al conjunto A. 0 en caso contrario (y pertenece al conjunto B).
- M: Constante de valor = ∑ w(e)
                         e∈E


3. Funcion Objetivo

max (∑ g_v).1/2 (el 1medio porque es un grafo no dirigido)
   v∈V



4. Restricciones

. si v pertenece a A, gana la suma de pesos de sus vecinos que están en B. si X_v = 1, el primer techo vale exactamente lo que gana v. pero si X_v = 0, es eprimer techo tiene que desactivarse para no influir en el segundo techo
∀v∈V,   ∑ w(v, u).(1-x_u) + M.(1-X_v) ≥ g_v
       u∈ady(v)

∀v∈V,   ∑ w(v, u).(x_u) + M.(X_v) ≥ g_v
       u∈ady(v)


total de inecuaciones: 2|V|
"""
