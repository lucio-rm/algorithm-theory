"""
--------------------------------------------------------------------------------
[D&C - EJERCICIO 1] El Elemento Solitario en un Arreglo Emparejado
--------------------------------------------------------------------------------
Se cuenta con un arreglo ordenado de forma ascendente de n enteros (con n
impar) en el cual todos los elementos aparecen exactamente dos veces (en
posiciones contiguas), a excepcion de un unico elemento que aparece una sola
vez.

Implementar un algoritmo de division y conquista que encuentre y devuelva ese
elemento unico en tiempo O(log n). Justificar adecuadamente la complejidad del
algoritmo utilizando el Teorema Maestro.

Ejemplos:
- [1, 1, 2, 3, 3, 4, 4, 8, 8] -> 2
- [3, 3, 7, 7, 10, 11, 11]    -> 10
- [5]                         -> 5


"""

"""
planteo:

logn -> eso significa que de todo el espacio de subproblemas que voy a tener, tnego que descartar la mitad por cada llamado recursivo.

me tengo que dar cuenta, estando en el medio del arreglo, si puedo descartar la mitad izquierda o la mitad derecha.
e.g: - [3, 3, 7, 7, 10, 11, 11] 
mitad = len(arr) // 2 = 3
arr[mitad] = 7

caso ideal (significa que todo el arreglo hasta el indice i, esta todo ok):
    si i es impar:
        - que mi izquierdo arr[i-1] sea igual a arr[i]
        - que mi derecho arr[i+1] sea distinto a arr[i]
    si i es par:
        - que mi izq arr[i-1] sea distinto a arr[i]
        - que mi der arr[i+1] sea igual a arr[i]
si no se cumple ninguna de esas condiciones, significa que el elemento a buscar está del lado izquierdo.
si se cumple todo, es que el elemento a buscar esta del lado derecho.

el caso base es cuando queda 1 solo elemento. cuando quede un solo elemento, significa que ese es el que buscamos.
"""


def elemento_solitario(arreglo):
    if not arreglo:
        return 0
    n = len(arreglo)
    if n == 1:
        return arreglo[n]

    return solitario_dyc(arreglo, 0, n)


def solitario_dyc(arr, ini, fin):
    if ini >= fin:
        # significa que me queda un solo elemento, y es el que está solitario
        return arr[ini]

    medio = (ini + fin) // 2

    condicion = True

    if medio % 2 == 0:
        # es par
        if medio > 0 and arr[medio-1] != arr[medio]:
            condicion = False
        elif medio < len(arr) and arr[medio+1] == arr[medio]:
            condicion = False
    else:
        # es impar
        if medio > 0 and arr[medio-1] == arr[medio]:
            condicion = False
        elif medio < len(arr) and arr[medio+1] != arr[medio]:
            condicion = False

    # si pasó todas las condiciones, condicion sigue siendo true ---> todo el lado izquierdo del arrelgo desde 0 hasta medio, cumple con las propiedades de cada par.
    # entonces, el elemento a buscar esta del lado derecho. como sé eso, puedo descartar todo el lado izquierdo.
    # en caso contrario, descarto el lado derecho y busco a la izquierda
    
    if condicion:
        return solitario_dyc(arr, medio+1, fin)
    else:
        return solitario_dyc(arr, ini, medio-1)


"""
Justificacion de la complejidad:

complejidad espacial: O(1). siempre accedo al arreglo mediante índices, y hago comparaciones constantes.

complejidad temporal:
Al ser un ejercicio de Division y Conquista, que realiza un comportamiento recursivo, me permite utilizar el Teorema Maestro.
La ecuacion de recurrencia del algoritmo es: T(n) = T(n/2) + O(1).
Por cada llamado recursivo, descarta la mitad del arbol de subproblemas posible. Y realiza operaciones constantes.


El Teorema Mestro me otorga la ecuacion de recurrencia: (siendo n la cantidad de elementos en el arreglo)
T(n) = A.T(n/B) + f(n)
siendo:
A: la cantidad de llamados recursivos. Por cada llamado, se realiza 1 solo llamado recursivo (si cumplió o no la condicion). A = 1.
B: en cuánto se divide el problema. En cada llamado recursivo, el problema se parte en 2 (lado izquierdo y derecho), y se elige uno de esos. B = 2
f(n): el costo de dividir y juntar.

        . O(n^(C)), C < log_{B}(A) --------------------------------------> T(n) = θ(n^(log_{B}(A)))
f(n) =  . θ(n^(C).log^(k)(n)), C = log_{B}(A) ---------------------------> T(n) = θ(n^(C).log^(k+1)(n))
        . Ω(n^(C)), C > log_{B}(A), A.f(n/B) ≤ k.f(n)(k < 1, n grande) --> T(n) = θ(f(n))
.
siendo: 
.C: el costo de todo lo que no es recursivo. como todo tiene un costo constante, C = 0.
.k: constante. k = 0.
. log_{B}(A) = log_{2}(1) = 0.

y log_{B}(A) = C, 0 = 0, estamos en el 2do caso. lo cual queda como:

T(n) = θ(n^0 . log^(0+1) (n)) => complejidad temporal final: θ(log(n))

"""


"""
Corrección:


* **Ej 1 (Elemento Solitario):** Tenés 3 bugs rápidos de evitar: `arreglo[n]` en el caso base (es `arreglo[0]`), llamada inicial con `n` en vez de `n - 1`, y los `if` de `condicion` invertidos (si `medio` es par y `arr[medio] == arr[medio+1]`, todo a la izquierda está emparejado $\implies$ vas a la **derecha** `medio + 2`; si no, el solitario es `medio` o está a la izquierda $\implies$ buscás en `[ini, medio]`, sin descartar `medio`!). Además, **la complejidad espacial es $O(\log n)$ por el call stack**, no $O(1)$, y acordate de escribir la ecuación de recurrencia **antes** del código.


"""