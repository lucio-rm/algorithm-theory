package u6

/*
pag 30 - 6.9: -
(***) Para implementar un TDA Cola de prioridad, nos proponen la siguiente solución: usar un arreglo desordenado para insertar los datos, y una variable para obtener el máximo en O(1). ¿Es una buena solución?

*/
/*

No, no es una buena solución para el caso general. Si bien las operaciones de Encolar y VerMax se vuelven O(1), la operación de Desencolar se degrada a O(N) porque, al extraer el máximo, es obligatorio iterar todo el arreglo desordenado para encontrar al nuevo elemento máximo y actualizar la variable. En una Cola de Prioridad estándar implementada con un Heap, tanto encolar como desencolar cuestan O(log n), lo cual es asintóticamente mucho más eficiente para un uso equilibrado del TDA.



*/
