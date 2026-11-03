package final_060726

/*

¿Puede aplicarse counting sort a un arreglo de 'floats' cuyos valores se encuentran entre 0 y 1?
En caso de poderse, explicar detalladamente cómo lo harías. En caso de no poderse, explicar detalladamente por qué y mencionar un algoritmo que resuelva el problema, en una complejidad semejante al de counting sort. ¿Necesitarias mas informacion para aplicar dicho algoritmo, o con saber que el rango es de 0 a 1 es suficiente?

*/
/*
Planteo y Respuesta:
No, NO se puede aplicar Counting Sort directamente a un arreglo de 'floats'.

Justificacion:
El algoritmo Counting Sort es un algoritmo de ordenamiento no comparativo que funciona creando un arreglo auxiliar de "frecuencias" (o cubetas/buckets). Para que esto funcione, el algoritmo utiliza el valor mismo de los elementos como ÍNDICE de este arreglo auxiliar (por ejemplo, si leo el numero 4, incremento la posicion 4 del arreglo de frecuencias: frecuencias[4]++).
Los valores 'float' (numeros de punto flotante) tienen infinitas variaciones decimales continuas y no son valores discretos enumerables. Un arreglo en memoria no puede tener indices fraccionarios (no existe la posicion 0.15 o 0.99 en un arreglo). Por lo tanto, no es posible mapear directamente los floats a indices de un Counting Sort.

Algoritmo alternativo:
El problema se puede resolver utilizando Bucket Sort (Ordenamiento por Baldes), que tiene una complejidad asintotica teorica semejante.

Para que Bucket Sort sea eficiente y garantice una complejidad lineal O(n), es ESTRICTAMENTE NECESARIO contar con informacion adicional: se necesita saber que los valores flotantes siguen una distribucion UNIFORME a lo largo del rango [0, 1].

¿Como funciona detalladamente (con la informacion extra)?
1. Sabiendo que los N floats estan distribuidos uniformemente, creamos un arreglo auxiliar de N "baldes" (listas vacias).
2. Recorremos el arreglo original. Para calcular a que balde debe ir cada float 'x', multiplicamos el float por la cantidad total de baldes y tomamos su parte entera: indice_balde = int(x * N).
3. Insertamos el float 'x' en la lista correspondiente a ese indice de balde.
4. Una vez distribuidos todos los elementos, ordenamos individualmente el contenido de cada balde utilizando un algoritmo sencillo y estable, típicamente Insertion Sort.
5. Finalmente, recorremos todos los baldes en orden secuencial (del 0 al N-1), concatenando los elementos de las listas de nuevo en el arreglo original.

Complejidad:
Como los datos se asumen uniformemente distribuidos, cada balde recibira en promedio O(1) elementos. Ordenar listas de O(1) con Insertion Sort cuesta O(1). Por lo tanto, distribuir y luego recolectar los datos tomara un tiempo total lineal de O(N).
Si no conocieramos la distribucion (o no fuera uniforme), todos los floats podrian caer en el mismo balde, llevando el tiempo de ordenamiento de ese balde con Insertion Sort a un escenario catastrofico de O(N^2).
*/
