"""
--------------------------------------------------------------------------------
[GREEDY T2 - EJERCICIO 8] Fusion de Archivos de Logs en el Servidor
--------------------------------------------------------------------------------
Un sistema de monitoreo genero n archivos de logs independientes, cuyos tamanios
en MB vienen dados en una lista T = [t_1, t_2, ..., t_n]. Se necesita fusionar
todos los archivos en un unico archivo consolidado.

La herramienta de fusion solo puede combinar dos archivos por vez: fusionar un
archivo de tamanio X con uno de tamanio Y genera un nuevo archivo de tamanio
X + Y, y el proceso demora exactamente X + Y segundos. Este nuevo archivo
vuelve a quedar disponible para futuras fusiones.

Implementar un algoritmo greedy que determine el orden de fusiones para
consolidar los n archivos en el menor tiempo total acumulado posible.

Este problema puede resolverse de forma optima, y se espera que asi se resuelva.
Indicar y justificar la complejidad del algoritmo. Justificar por que es un
algoritmo Greedy (prestar atencion a si el estado de los elementos cambia en
cada iteracion). Justificar que la solucion es siempre optima.

Ejemplo: Para T = [4, 3, 2, 6]:
- Fusionar 2 y 3 (costo 5) -> quedan [4, 5, 6].
- Fusionar 4 y 5 (costo 9) -> quedan [9, 6].
- Fusionar 9 y 6 (costo 15) -> queda [15].
Costo total minimo: 5 + 9 + 15 = 29.

"""

"""
planteo:

- n archivos
    . cada archivo:
        . con tamaño en MB, vienen en una lista T = [t_1, ..., t_n]
~ hay que fusionar todos los archivos en un unico archivo consolidado
    . solo se puede fusionar 2 archivos a la vez:
        . fusionar un archivo X con uno de tamaño Y genera un archivo de tamaño X+Y, y el proceso tarda X+Y segundos
        . el archivo fusionado vuelve a quedar disponible para futuras fusiones.
~ implementar algo. greedy que determine el orden de fusiones para consolidar los n archivos en el menor tiempo total acumulado posible.

---------------


Y este es maso menos igual que el hoofman

. creo un heap y encolo a todos. dandole prioridad a los que pesen menos.
entonces cada vez que desencole 2, los voy a fusionar. como sé que son los menores, no pierdo nada.
asi con cada uno hasta que me quede solo uno.
"""

def fusion(archivos):
    if not archivos:
        return 0
    elif len(archivos) == 1:
        return archivos[0]

    heap = [archivos] # creo un heap con el array (O(n)) dandole prioridad a los uqe menos tamaño tienen

    while len(heap) > 1: # si tiene 1, sale del bucle.
        tam1, tam2 = heap.pop(), heap.pop() # desencolo 2 veces (O(2logn))
        nuevo = tam1 + tam2
        heap.append(nuevo)

    return heap.pop() # devuelvo el último que me quedó.



"""
Justificacion de la Complejidad y la Optimalidad:

Complejidad temporal:
. crearHeapArr -> O(n) , siendo n la cantidad de archivos
. voy a terminar desencolando n archivos, porque por cada 2 que desencolo, encolo 1. Desencolar n archivos mínimos -> O(n.3logn) (# desencolar y encolar cuesta O(logn))
Complejidad final: O(n) + O(n.logn) = O(n.logn)

Complejidad espacial: O(n)
a lo sumo, el heap va a tener n elementos.



Optimalidad:
Por método Absurdo,
Si existiera una solución S* óptima mejor a la solución S que me otorga el algoritmo, donde S* obtuvo un tamaño menor a S, eso significa que entre 2 archivos fusioné en algun momento 2 archivos que uno de los dos (o los dos) no eran los mínimos, y perdí tamaño con respecto a ese orden.
Eso es absurdo, porque al desencolar constantemente de un heap donde la prioridad la tienen los que son de menor tamaño, por cada 2 archivos que estoy desencolando siempre van a ser los menores entre todos.


¿ Por qué es Greedy ?
Porque en el estado actual (con los dos menores archivos), busco mi óptimo local aplicando mi Regla Greedy: Por cada 2 archivos que desencolo del heap, avariciosamente los fusiono sin importar los que siguen , y lo encolo al heap el archivo fusionado. En la sucesión de óptimos locales, se logra el óptimo global (que es, indeed, llegar a un archivo único que es un conjunto de la fusión de todos los anteriores).

"""


"""
CORRECCIONES:
Solo acordate de usar heapq (heapify, heappop, heappush) y acumular costo_total += nuevo en vez de devolver heap.pop(). 
Y en la justificación de "por qué es Greedy", agregá explícitamente que el estado cambia en cada paso (al aparecer un archivo nuevo de tamaño $X+Y$), por lo que no alcanza con ordenar al principio y se usa un Min-Heap para elegir siempre los dos menores del estado actual.   

"""