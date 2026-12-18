"""

--------------------------------------------------------------------------------
[D&C - EJERCICIO 3] Busqueda en Matriz Ordenada por Filas y Columnas
--------------------------------------------------------------------------------
Sea M una matriz cuadrada de tamanio n x n (por simplicidad, se puede asumir que
n es potencia de 2, o bien manejar cualquier n >= 1) en la cual todos los
elementos son distintos y se cumple que:
- Cada fila esta ordenada de forma estrictamente creciente de izquierda a derecha.
- Cada columna esta ordenada de forma estrictamente creciente de arriba hacia abajo.

Dado un valor objetivo x, implementar un algoritmo de division y conquista que
determine si x se encuentra en la matriz M con una complejidad estrictamente
mejor que O(n^2) (en particular, se busca lograr O(n^(log_2 3))).

IMPORTANTE: Se esta evaluando especificamente Division y Conquista; no resolver
mediante recorridos iterativos desde una esquina. Indicar la ecuacion de
recurrencia y justificar adecuadamente la complejidad usando el Teorema Maestro.

Pista: Al comparar x con el elemento central de la submatriz actual, pensar cual
de los cuatro cuadrantes puede descartarse con total certeza.

"""

"""
planteo:

- matriz nxn
    . n potencia de 2
    . todos los elem distintos
    se cumple que:
        - Cada fila esta ordenada de forma estrictamente creciente de izquierda a derecha.
        - Cada columna esta ordenada de forma estrictamente creciente de arriba hacia abajo.
.
- valor objetivo x

-------------

complejidad a buscar: O(n^(log_2 3))
eso es:
o uso el karatsuba offman

o tengo que hacer 2 llamados rescursivos y partir el problema en 3.

"""

"""
Corrección:

* **Ej 3 (Matriz ordenada):** Ojo con el Teorema Maestro: $O(n^{\log_2 3})$ significa **3 llamados recursivos** ($A=3$) de tamaño **$n/2$** ($B=2$), no al revés. Comparás `x` con el centro y descartás 1 de los 4 cuadrantes (el inferior-derecho si `x < centro`, o el superior-izquierdo si `x > centro`).
"""