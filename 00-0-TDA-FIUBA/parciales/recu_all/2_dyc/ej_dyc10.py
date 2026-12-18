"""
---------------------------------------------------------------------------
[D&C T2 - EJERCICIO 10] Caminos de Longitud a lo Sumo K en un Grafo
--------------------------------------------------------------------------------
Tenemos un grafo dirigido representado por su matriz de adyacencia A de tamanio
n x n (con unos y ceros). Dado un entero positivo k, queremos calcular la matriz
S_k = A + A^2 + A^3 + ... + A^k, cuya posicion S_k[i][j] indica la cantidad
total de caminos de longitud entre 1 y k (inclusive) que existen entre los
vertices i y j.

Sabemos que, tomando m = piso(k / 2):
- Si k es par:   S_k = S_m + A^m * S_m   (es decir, (I + A^m) * S_m)
- Si k es impar: S_k = S_{k-1} + A^k     (o usando S_m y A^m)

Implementar un algoritmo de division y conquista que, dada la matriz A y el
valor k, devuelva la matriz S_k. Pueden asumir implementadas:
- multiplicar_matrices(X, Y) en tiempo O(n^(log_2 7)).
- sumar_matrices(X, Y) en tiempo O(n^2).

Recomendamos que la funcion recursiva devuelva tanto S_k como A^k.

Analizar y justificar detalladamente la complejidad del algoritmo implementado
en funcion de n y k. Explicar claramente si es posible aplicar el Teorema
Maestro y, en caso de que no sea directamente aplicable, justificar por que y
deducir la complejidad resultante.
================================================================================

"""

"""
planteo:


"""