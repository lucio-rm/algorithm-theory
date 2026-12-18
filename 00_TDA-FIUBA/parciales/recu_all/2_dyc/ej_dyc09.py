"""
--------------------------------------------------------------------------------
[D&C T2 - EJERCICIO 9] Minimo Local en un Arreglo Desordenado
--------------------------------------------------------------------------------
Dado un arreglo A de n enteros distintos (NO necesariamente ordenado), decimos
que una posicion i es un "minimo local" si su valor es estrictamente menor que
el de sus vecinos inmediatos (A[i] < A[i-1] y A[i] < A[i+1]; en los extremos
i = 0 e i = n-1 solo se compara con el unico vecino existente).

Implementar un algoritmo de division y conquista que encuentre y devuelva el
indice de algun minimo local del arreglo en tiempo O(log n). Justificar por que
el algoritmo siempre encuentra uno y justificar su complejidad mediante el
Teorema Maestro.

Ejemplos:
- [9, 6, 3, 14, 5, 7, 4] -> 2 (valor 3) o 4 (valor 5) o 6 (valor 4)
- [1, 2, 3, 4]           -> 0


"""

"""
planteo:


"""