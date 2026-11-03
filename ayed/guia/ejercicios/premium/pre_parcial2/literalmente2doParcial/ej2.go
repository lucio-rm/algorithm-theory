package literalmente2doParcial

/*

Enunciado ej2:
Realizar el seguimiento de realizar las siguiente operaciones para un Heap de Máximos.
a. Crear el Heap con los elementos del arreglo [7, 8, 2, 4, 10, 5, 7, 3, 5]

b. Sobre el heap luego del punto (a), realizar: Encolar 6, Desencolar, Encolar 9, Encolar 1, Encolar 6, Desencolar, Desencolar.

*/
/*
===============================================================================
               SEGUIMIENTO PASO A PASO - HEAP DE MÁXIMOS
===============================================================================

-------------------------------------------------------------------------------
PUNTO A: Crear el Heap (Heapify) con el arreglo [7, 8, 2, 4, 10, 5, 7, 3, 5]
-------------------------------------------------------------------------------
Representación inicial del arreglo como árbol (Índices de 0 a 8):
          7(0)
        /      \
      8(1)     2(2)
     /   \    /    \
   4(3) 10(4) 5(5)  7(6)
  /   \
 3(7)  5(8)

El algoritmo de Heapify empieza desde el último nodo padre, que es el índice 3: (len(arr)/2 - 1) -> (9/2 - 1) = 3.
Evaluamos desde el índice 3 hacia abajo (3, 2, 1, 0) aplicando Down-Heap:

1. Evaluar nodo índice 3 (Valor 4). Sus hijos son 3(7) y 5(8).
   El hijo mayor es 5. Como 5 > 4, intercambian.
   Arreglo parcial: [7, 8, 2, 5, 10, 5, 7, 3, 4]

2. Evaluar nodo índice 2 (Valor 2). Sus hijos son 5(5) y 7(6).
   El hijo mayor es 7. Como 7 > 2, intercambian.
   Arreglo parcial: [7, 8, 7, 5, 10, 5, 2, 3, 4]

3. Evaluar nodo índice 1 (Valor 8). Sus hijos son 5(3) y 10(4).
   El hijo mayor es 10. Como 10 > 8, intercambian.
   Arreglo parcial: [7, 10, 7, 5, 8, 5, 2, 3, 4]
   (Al bajar el 8 al índice 4, este no tiene hijos, termina el Down-Heap).

4. Evaluar nodo raíz índice 0 (Valor 7). Sus hijos son 10(1) y 7(2).
   El hijo mayor es 10. Como 10 > 7, intercambian.
   Arreglo parcial: [10, 7, 7, 5, 8, 5, 2, 3, 4]
   Ahora el 7 bajó al índice 1. Sus nuevos hijos son 5(3) y 8(4).
   El hijo mayor es 8. Como 8 > 7, intercambian nuevamente.
   Arreglo parcial final de Heapify: [10, 8, 7, 5, 7, 5, 2, 3, 4]

ÁRBOL FINAL PUNTO A (HEAP DE MÁXIMOS ESTABLECIDO):
          10
        /    \
       8      7
      / \    / \
     5   7  5   2
    / \
   3   4

-------------------------------------------------------------------------------
PUNTO B: Operaciones secuenciales sobre el Heap obtenido en (a)
-------------------------------------------------------------------------------
Estado inicial: [10, 8, 7, 5, 7, 5, 2, 3, 4]

1. Encolar 6:
   - Se agrega al final: [10, 8, 7, 5, 7, 5, 2, 3, 4, 6]
   - Up-Heap del 6 (índice 9). Su padre es 7 (índice 4). Como 6 no es mayor que 7, se queda quieto.
   - Estado: [10, 8, 7, 5, 7, 5, 2, 3, 4, 6]

2. Desencolar (Se va el máximo: 10):
   - Intercambio raíz con el último elemento (6): [6, 8, 7, 5, 7, 5, 2, 3, 4]
   - Down-Heap del 6 en la raíz. Sus hijos son 8 y 7. El mayor es 8. Intercambian.
     Arreglo: [8, 6, 7, 5, 7, 5, 2, 3, 4]
   - El 6 ahora está en índice 1. Sus hijos son 5(3) y 7(4). El mayor es 7. Intercambian.
     Arreglo: [8, 7, 7, 5, 6, 5, 2, 3, 4]
   - El 6 está en índice 4. Su hijo es 6(9) pero ya fue eliminado, no tiene hijos en el rango actual. Fin.
   - Estado: [8, 7, 7, 5, 6, 5, 2, 3, 4]

3. Encolar 9:
   - Se agrega al final: [8, 7, 7, 5, 6, 5, 2, 3, 4, 9]
   - Up-Heap del 9 (índice 9). Su padre es 6 (índice 4). Como 9 > 6, intercambian: [8, 7, 7, 5, 9, 5, 2, 3, 4, 6]
   - El 9 está en índice 4. Su padre es 7 (índice 1). Como 9 > 7, intercambian: [8, 9, 7, 5, 7, 5, 2, 3, 4, 6]
   - El 9 está en índice 1. Su padre es 8 (índice 0). Como 9 > 8, intercambian: [9, 8, 7, 5, 7, 5, 2, 3, 4, 6]
   - Estado: [9, 8, 7, 5, 7, 5, 2, 3, 4, 6]

4. Encolar 1:
   - Se agrega al final: [9, 8, 7, 5, 7, 5, 2, 3, 4, 6, 1]
   - Up-Heap del 1 (índice 10). Su padre es 5 (índice 5). Como 1 no es mayor que 5, no se mueve.
   - Estado: [9, 8, 7, 5, 7, 5, 2, 3, 4, 6, 1]

5. Encolar 6:
   - Se agrega al final: [9, 8, 7, 5, 7, 5, 2, 3, 4, 6, 1, 6]
   - Up-Heap del 6 (índice 11). Su padre es 5 (índice 5). Como 6 > 5, intercambian: [9, 8, 7, 5, 7, 6, 2, 3, 4, 6, 1, 5]
   - El 6 está en índice 5. Su padre es 7 (índice 2). Como 6 no es mayor que 7, se frena.
   - Estado: [9, 8, 7, 5, 7, 6, 2, 3, 4, 6, 1, 5]

6. Desencolar (Se va el máximo: 9):
   - Intercambio raíz con el último (5): [5, 8, 7, 5, 7, 6, 2, 3, 4, 6, 1]
   - Down-Heap del 5 en la raíz. Hijos 8(1) y 7(2). Mayor es 8. Intercambian: [8, 5, 7, 5, 7, 6, 2, 3, 4, 6, 1]
   - El 5 está en índice 1. Hijos 5(3) y 7(4). Mayor es 7. Intercambian: [8, 7, 7, 5, 5, 6, 2, 3, 4, 6, 1]
   - El 5 está en índice 4. Hijos 6(9) y 1(10). Mayor es 6. Intercambian: [8, 7, 7, 5, 6, 6, 2, 3, 4, 5, 1]
   - El 5 está en índice 9, no tiene hijos activos. Fin.
   - Estado: [8, 7, 7, 5, 6, 6, 2, 3, 4, 5, 1]

7. Desencolar (Se va el máximo: 8):
   - Intercambio raíz con el último (1): [1, 7, 7, 5, 6, 6, 2, 3, 4, 5]
   - Down-Heap del 1 en la raíz. Hijos 7(1) y 7(2). Como empatan, se puede elegir cualquiera. Elegimos la rama izquierda (1). Intercambian: [7, 1, 7, 5, 6, 6, 2, 3, 4, 5]
   - El 1 está en índice 1. Hijos 5(3) y 6(4). Mayor es 6. Intercambian: [7, 6, 7, 5, 1, 6, 2, 3, 4, 5]
   - El 1 está en índice 4. Hijos 5(9) y el otro fuera de rango. Mayor es 5. Intercambian: [7, 6, 7, 5, 5, 6, 2, 3, 4, 1]
   - El 1 llegó al índice 9, no tiene hijos. Fin.
   - Estado final: [7, 6, 7, 5, 5, 6, 2, 3, 4, 1]

===============================================================================
                         JUSTIFICACIÓN DE LA COMPLEJIDAD
===============================================================================
- COMPLEJIDAD TEMPORAL DEL HEAPIFY (Punto a): Es O(N) (Lineal), siendo N la cantidad
  de elementos del arreglo. Aunque un Down-Heap individual cuesta O(log N), la suma
  matemática de las alturas de los subárboles demuestra que la gran mayoría de los
  nodos se encuentran en la base (donde casi no bajan niveles) y solo unos pocos están
  en la cima, haciendo que el costo total amortizado sea lineal.
- COMPLEJIDAD TEMPORAL DE ENCOLAR / DESENCOLAR (Punto b): Cada operación de encolar
  o desencolar cuesta O(log N) en el peor caso. Esto se debe a que un elemento puede
  viajar como máximo a lo largo de toda la altura del árbol binario, la cual está
  estrictamente acotada por log_2(N) al ser el Heap un árbol siempre completo.
*/
