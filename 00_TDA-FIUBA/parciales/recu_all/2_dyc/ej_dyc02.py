"""

--------------------------------------------------------------------------------
[D&C - EJERCICIO 2] El K-esimo Menor Elemento de Dos Arreglos Ordenados
--------------------------------------------------------------------------------
Se tienen dos arreglos A y B, ambos ordenados de manera ascendente y sin
elementos repetidos entre si, de tamanios n y m respectivamente. Ademas se
recibe un entero k tal que 1 <= k <= n + m.

Implementar un algoritmo de division y conquista que devuelva el k-esimo menor
elemento de la union de ambos arreglos en tiempo O(log k) (no se permite
combinar ambos arreglos en uno nuevo ni recorrerlos linealmente).

Analizar y justificar detalladamente la complejidad del algoritmo implementado,
prestando especial atencion a cual es la variable que gobierna la ecuacion de
recurrencia.

Ejemplos:
- A = [2, 3, 6, 7, 9], B = [1, 4, 8, 10], k = 5 -> 6
- A = [10, 20, 30],    B = [1, 2, 3, 4],  k = 3 -> 3



"""

"""
planteo:

dos arreglos ordenados de manera ascendente y sin elementos repetidos
A-> n elementos
B-> m elementos

- k: entero / 1 <= k <= n+m

-------------

lo que tengo pensado es:

logk siempre es descartar la mitad de subproblemas. 
pero es en base k, entonces?


lo que tengo pensado es:

voy al medio: 
c = n+m
mid = (c) // 2

si desde mid-iniA + mid-iniB no hay elementos suficientes para el indice i, tengo que descartar el lado derecho.

"""


def k_elemento(A, B, k):
    if not A and not B: 
        return 0

    m = len(B)
    n = len(A)
    return dyc_k_elem(A, B, k, 0, n, 0, m)


def dyc_k_elem(A, B, k, iniA, finA, iniB, finB):
    if iniA >= finA and finB >= iniB:
        return A[iniA] if iniA==finA else B[iniB] # SIEMPRE QUE QUEDE UN ELEMENTO

    medio = (((iniA + finA) // 2)+((iniB + finB) // 2)) // 2

    elemA = finA - medio if medio < finA else 0
    elemB = finB - medio if medio < finB else 0

    if elemA + elemB < k:
        # descarto lado izquierdo
        return dyc_k_elem(A, B, k, medio+1, finA, medio+1, finB)
    else:
        # descarto lado derecho
        return dyc_k_elem(A, B, k, iniA, medio-1, iniB, medio-1)


"""
Justificacion de la complejidad:
# alta paja.
complejidad espacial: O(1)



"""


"""
Correccion:

* **Ej 2 (K-ésimo de dos arreglos):** No podés promediar los índices de `A` y `B` sin comparar sus valores. Comparás `A[iniA + k//2 - 1]` vs `B[iniB + k//2 - 1]`: el menor de los dos descarta su bloque de `k//2` elementos y recursás con `k - descartados` ($T(k) = T(k/2) + O(1) \implies O(\log k)$).

"""