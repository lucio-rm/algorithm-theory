package final_060726

/*

Para implementar un TDA Cola de prioridad, nos proponen la siguiente solución: usar un arreglo desordenado (arr) para insertar los datos, y una variable (maximo) para poder obtener el máximo en O(1).
Se mantiene actualizada la variable maximo cada vez que se encola o desencola.
¿Es una buena solucion en el caso general? Justificar (recomendación: comparar contra la implementación de colas de prioridad vista en clase).

*/
/*
Planteo:
El enunciado te dice: en vez de usar el Heap que vimos en clase (que usa Upheap y Downheap), usemos un simple arreglo desordenado. Cuando Encolo, lo mando al final del arreglo en O(1) y actualizo mi variable 'maximo' comparandolo con el nuevo (tambien en O(1)).
¿Es buena idea?

Lo que tenes que pensar es: ¿Que pasa cuando DESENCOLO?
Para desencolar, tengo que sacar el que esta en la variable 'maximo'. Cuesta O(1) sacarlo. PERO... ahora necesito encontrar el NUEVO maximo para actualizar mi variable.
Como el arreglo esta totalmente desordenado, la unica forma de encontrar el nuevo maximo es recorrer TODOS los elementos que me quedaron en el arreglo. Eso cuesta O(N).

En el Heap original de la cursada:
Encolar cuesta O(log N).
Desencolar cuesta O(log N).

En esta solucion falopa que te proponen:
Encolar cuesta O(1).
Desencolar cuesta O(N).

Si usas esta cola de prioridad para, por ejemplo, hacer un HeapSort o vaciarla completa (N desencolados), te va a costar O(N * N) = O(N^2). En cambio con el Heap normal cuesta O(N log N).
Por lo tanto, NO es una buena solucion para el caso general.
*/
