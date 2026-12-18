"""


--------------------------------------------------------------------------------
[D&C - EJERCICIO 4] Inversiones Significativas
--------------------------------------------------------------------------------
Dado un arreglo A de n numeros enteros (pueden ser positivos, negativos o cero)
y una constante real c > 1 (por ejemplo, c = 2), definimos que un par de indices
(i, j) forma una "inversion significativa" si se cumple que:
    i < j   y   A[i] > c * A[j]

Implementar un algoritmo de division y conquista que reciba el arreglo A y la
constante c, y devuelva la cantidad total de inversiones significativas presentes
en el arreglo en tiempo O(n log n).

Justificar adecuadamente la complejidad del algoritmo utilizando el Teorema
Maestro.

Ejemplo: Para A = [5, 2, 6, 1, 2] y c = 2, las inversiones significativas son:
(0, 1) pues 5 > 4; (0, 3) pues 5 > 2; (0, 4) pues 5 > 4; (2, 3) pues 6 > 2;
(2, 4) pues 6 > 4. Resultado: 5.


"""

"""
planteo:


"""