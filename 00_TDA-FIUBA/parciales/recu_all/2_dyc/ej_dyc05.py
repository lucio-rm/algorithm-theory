"""
--------------------------------------------------------------------------------
[D&C - EJERCICIO 5] Evolucion en K Pasos de un Sistema Lineal Matricial
--------------------------------------------------------------------------------
Un sistema dinamico de n variables evoluciona en pasos discretos segun la regla:
    v_t = A * v_{t-1} + b

donde A es una matriz cuadrada de n x n, b es un vector columna de tamanio n,
y v_0 es el vector de estado inicial (tambien de tamanio n).

Dada la matriz A, los vectores b y v_0, y un entero positivo k, implementar un
algoritmo de division y conquista que obtenga el vector de estado v_k luego de
aplicar k veces la transformacion, en tiempo O(n^(log_2 7) * log k).

Se puede suponer que ya existen implementadas las siguientes primitivas:
- multiplicar_matrices(X, Y): multiplica dos matrices n x n en O(n^(log_2 7)).
- multiplicar_matriz_vector(X, v): multiplica matriz n x n por vector n en O(n^2).
- sumar_vectores(u, v): suma dos vectores de tamanio n en O(n).

Analizar y justificar detalladamente la complejidad del algoritmo implementado.
Tener mucho cuidado al analizar la complejidad: explicar si es posible aplicar
el Teorema Maestro y, en caso de que no lo sea, justificar por que y deducir la
complejidad resultante.

Ayudas:
- Notar que una transformacion afin f(v) = M * v + c compuesta con otra
  g(v) = M' * v + c' resulta en otra transformacion afin:
      f(g(v)) = (M * M') * v + (M * c' + c).
- Considerar hacer que la funcion recursiva devuelva la tupla (M_k, c_k)
  correspondiente a la k-esima composicion f^k(v) = M_k * v + c_k.

Ejemplo: Con A = [[2, 0], [0, 1]], b = [1, 3], v_0 = [1, 0] y k = 3:
v_1 = [3, 3], v_2 = [7, 6], v_3 = [15, 9]. Resultado: [15, 9].


"""

"""
planteo:


"""