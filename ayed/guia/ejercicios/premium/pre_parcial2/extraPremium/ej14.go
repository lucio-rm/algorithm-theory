package extraPremium

/*
ejercicio 14: TDA Mediana Dinamica
Queremos diseñar un TDA FlujoMediana que reciba numeros uno por uno y nos permita consultar la mediana actual en cualquier momento.
Se requiere que la operacion Insertar(num int) sea O(log N) y la operacion ObtenerMediana() float64 sea O(1).
Explicar detalladamente:
1) Que estructuras (Heaps) utilizarias en los atributos de tu TDA y como estarian configurados.
2) Como seria la logica paso a paso de la funcion Insertar para mantener las complejidades solicitadas.
(Solo explicar la logica y estructuras, no hace falta el codigo exacto).
*/
/*
planteo:
"Mediana" significa: si ordenas todos los numeros que tenes, el que queda justo en el medio. (Si hay cantidad par, el promedio de los dos del medio, o cualquiera de los dos, depende la definicion. Aca asumimos que nos quedamos con uno solo o promediamos).
Si cada vez que inserto, ordeno el arreglo para buscar el del medio, me cuesta O(N log N). No sirve.

EL TRUCO (Muy de final/recuperatorio dificil):
Usar DOS HEAPS simultaneamente.
- Un Heap de MAXIMOS para la mitad "menor" o "izquierda" de los numeros.
- Un Heap de MINIMOS para la mitad "mayor" o "derecha" de los numeros.

Imaginemos que insertamos 1, 2, 3, 4, 5.
El HeapMax (izquierdo) guarda: 1, 2, 3 (la raiz es 3).
El HeapMin (derecho) guarda: 4, 5 (la raiz es 4).
¡La mediana siempre esta en las raices de los heaps! En O(1) la ves.


// NO HACE FALTA CODIGO, EL ENUNCIADO PIDE EXPLICAR LOGICA Y ESTRUCTURAS.


RESOLUCION TEORICA:

1) Estructuras a utilizar:
El TDA FlujoMediana tendra dos atributos principales:
- "mitadMenores": un Heap de MAXIMOS. Almacenara la mitad de los numeros mas chicos que fueron ingresados. Su raiz sera el numero mas grande de esta mitad.
- "mitadMayores": un Heap de MINIMOS. Almacenara la mitad de los numeros mas grandes que fueron ingresados. Su raiz sera el numero mas chico de esta mitad.

2) Logica de Insertar(num) en O(log N):
Paso A: ¿Donde va el numero?
Miramos la raiz de 'mitadMenores' (Heap de Maximos). Si el 'num' a insertar es menor o igual a esa raiz, lo encolamos en 'mitadMenores'. Si es mayor, lo encolamos en 'mitadMayores'.
(Esta insercion cuesta O(log N)).

Paso B: Balanceo.
Despues de insertar, puede que un heap tenga muchos mas elementos que el otro. La regla de oro es que la diferencia de tamaño entre ambos Heaps NO PUEDE SER MAYOR A 1.
Si 'mitadMenores' tiene 2 elementos mas que 'mitadMayores', desencolamos la raiz de 'mitadMenores' y la encolamos en 'mitadMayores' (o viceversa).
(Este rebalanceo son desencolados/encolados, cuesta O(log N)).

3) Logica de ObtenerMediana() en O(1):
Gracias al balanceo estricto del Paso B, sabemos que:
- Si ambos Heaps tienen el mismo tamaño, la mediana es el promedio de las dos raices (o simplemente devolvemos la raiz de mitadMenores si la consigna pide enteros truncados).
- Si un Heap tiene tamaño impar (es decir, uno tiene 1 elemento mas que el otro), la mediana es simplemente la raiz del Heap que tenga mas elementos.
Como ver la raiz de un Heap (VerMax o VerMin) es O(1), la operacion completa de ObtenerMediana es O(1).



*/
