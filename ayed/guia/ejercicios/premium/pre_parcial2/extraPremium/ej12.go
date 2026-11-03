package extraPremium

/*
ejercicio 12: Seguimiento de Heapsort
Dado el siguiente arreglo inicial desordenado: [15, 3, 8, 20, 5, 12]
a) Mostrar el estado del arreglo paso a paso luego de aplicar Heapify (de Maximos) para darle forma de Heap. (Mostrar con claridad los Downheaps realizados).
b) Una vez armado el Heap, mostrar el estado del arreglo interno luego de ejecutar exactamente los 3 primeros pasos (3 primeras extracciones/swaps) del algoritmo Heapsort.
*/
/*
arr = [15, 3, 8, 20, 5, 12]
represento modo arbol:
          15(0)
        /      \
      3(1)     8(2)
     /   \    /
   20(3) 5(4) 12(5)

1ero hago heapify.
identifico el ultimo padre (ult. nodo no hoja): (len(arr) / 2) - 1  ---> (6 / 2) - 1 = 3 - 1 = 2.

- evaluo el nodo indice 2 (valor 8). su unico hijo es 12.
	como 12 > 8, intercambian. como 8 no tiene mas hijos, termina el downheap
	// estoy haciendo un heapify de maximos.
	arrActual = [15, 3, 12, 20, 5, 8]

- evaluo el nodo indice 1 (valor 3). sus hijos son 20(3) y 5(indice 4)
	su hijo mayor es 20. como 20 > 3, intercambian. como 3 no tiene mas hijos, termina el downheap
	arrActual = [15, 20, 12, 3, 5, 8]

- evaluo el nodo indice 0 (valor 15). sus hijos son 20(1) y 12(2)
	su hijo mayor es 20. como 20 > 15, intercambian. como 15 es mayor igual a sus dos hijos (3 y 5) termina el downheap.
	arrActual = [20, 15, 12, 3, 5, 8]

ÁRBOL FINAL (HEAP DE MÁXIMOS ESTABLECIDO):
          20
        /    \
       15    12
      / \    /
     3   5  8

Arr = [20, 15, 12, 3, 5, 8]  // heap de maximos

Para el Heapsort, una vez hecho el heapify, ahora queda:
1- intercambio el primero arr[0] por el ultimo arr[len(arr)-1]
	&& aplico downheap

2- aplico el paso 1, ignorando el ultimo (el nuevo ultimo va a ser arr[len(arr)-2])

-
          20
        /    \
       15    12
      / \    /
     3   5  8

Arr = [20, 15, 12, 3, 5, 8]

aplico 1.
	arr = [8, 15, 12, 3, 5 | 20] // 20 queda afuera de la "logica" pero sigue estando en el arreglo, solo que en los pasos que sigue no vamos a contarlo.
      8
    /  \
   15  12
  / \
 3   5

aplico 2. downheap(8)

entre sus dos hijos, su mayor es 15. 8 < 15. intercambio.
sigue 8 teniendo hijos, entre sus dos hijos (3 y 5) 5 es el mayor. pero como 8 > 5. termina downheap. no intercambio.

	arr = [15, 8, 12, 3, 5]
     15
    /  \
   8   12
  / \
 3   5





aplico 1.
	arr = [5, 8, 12, 3 | 15]
     5
    /  \
   8   12
  /
 3

aplico 2. downheap(5).
	entre sus dos hijos, el mayor es 12. 5 < 12. intercambian. como 5 no tiene mas hijos, termina el downheap.
	arr = [12, 8, 5, 3]

     12
    /  \
   8   5
  /
 3


aplico 1.
	arr [3, 8, 5 | 12 ]
     3
    / \
   8  5


aplico 2. donwheap(3)
	entre sus dos hijos, el 8 es mayor. como 3 < 8, intercambian. como 3 no tiene mas hijos, termina el downheap.
	arr = [8, 3, 5]
     8
    / \
   3  5

aplico 1.
	arr = [5, 3 | 8]
     5
    /
   3

aplico 2. downheap(5). como 5 es mayor a su unico hijo (3) . termina el downheap.
	arr = [5, 3]

aplico 1.
	arr = [3 | 5]
	3

aplico 2. downheap(3). como no tiene mas hijos, termina el downheap.


termina el Heapsort.


arregloFinalOrdenado = [3, 5, 8, 12, 15, 20]

Complejidad (Respuesta a tu pregunta del final):
El Heapsort tiene dos fases:
1. Heapify: Cuesta O(N) matematicamente demostrado (porque la mayoria de los nodos estan en la base del arbol y no hacen casi downheaps).
2. Extracciones: Haces N veces un Swap (O(1)) y un Downheap (O(log N)). Por lo tanto, la fase dos cuesta O(N * log N).
Complejidad Total: O(N) + O(N log N) = O(N log N). In-place (O(1) extra espacial). ¡Esta chequeadisimo!


*/
