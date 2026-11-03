package literalmenteP1R1

/*

Hacer el seguimiento de counting sort para ordenar por año los siguientes sucesos del siglo XX. ¿Cuál es la complejidad del algoritmo? ¿Qué sucede con el orden de los elementos de un mismo año, respecto al orden inicial, luego de finalizado el algoritmo?
Justificar brevemente.
1955 - Pacto de Varsovia			|  1961 - Yuri Gagarin viaja al espacio
1956 - Fundación de Flat Earth Soc. |  1958 - Creación de la NASA
1955 - Bombardeo a Plaza de Mayo	|  1961 - Construcción del Muro de Berlín
1953 - Revolución Cubana			|  1950 - Guerra de Corea
1952 - Coronación de Elizabeth II	|  1955 - Creación Vacuna Poliomielítis

*/

/*
===============================================================================
               SEGUIMIENTO PASO A PASO - COUNTING SORT
===============================================================================

LISTA INICIAL DESORDENADA:
1. 1955 - Pacto de Varsovia
2. 1956 - Fundación de Flat Earth Soc.
3. 1955 - Bombardeo a Plaza de Mayo
4. 1953 - Revolución Cubana
5. 1952 - Coronación de Elizabeth II
6. 1961 - Yuri Gagarin viaja al espacio
7. 1958 - Creación de la NASA
8. 1961 - Construcción del Muro de Berlín
9. 1950 - Guerra de Corea
10. 1955 - Creación Vacuna Poliomielítis

-------------------------------------------------------------------------------
PASO 1: Determinar el Rango y Contar Frecuencias (El Censo)
-------------------------------------------------------------------------------
- Año Mínimo: 1950  |  Año Máximo: 1961
- Tamaño del rango (K) = 1961 - 1950 + 1 = 12 casilleros.
- Creamos un arreglo de frecuencias de tamaño 12 (Índices del 0 al 11).
- Recorremos la lista contando las apariciones aplicando el desfasaje (Año - 1950):

  * Índice 0  (Año 1950): 1  (Guerra de Corea)
  * Índice 1  (Año 1951): 0
  * Índice 2  (Año 1952): 1  (Coronación de Elizabeth II)
  * Índice 3  (Año 1953): 1  (Revolución Cubana)
  * Índice 4  (Año 1954): 0
  * Índice 5  (Año 1955): 3  (Pacto de Varsovia, Bombardeo, Vacuna Polio)
  * Índice 6  (Año 1956): 1  (Fundación Flat Earth)
  * Índice 7  (Año 1957): 0
  * Índice 8  (Año 1958): 1  (Creación de la NASA)
  * Índice 9  (Año 1959): 0
  * Índice 10 (Año 1960): 0
  * Índice 11 (Año 1961): 2  (Yuri Gagarin, Muro de Berlín)

Arreglo Frecuencias = [1, 0, 1, 1, 0, 3, 1, 0, 1, 0, 0, 2]

-------------------------------------------------------------------------------
PASO 2: Calcular las Sumas Acumuladas (El Mapa de Asientos)
-------------------------------------------------------------------------------
Fórmula: Sumas[i] = Sumas[i-1] + Frecuencias[i-1], arrancando con Sumas[0] = 0.
Nos dice en qué posición del arreglo final se sentará el primer elemento de cada año:

- Sumas[0]  (Año 1950) = 0
- Sumas[1]  (Año 1951) = 0 + 1 = 1
- Sumas[2]  (Año 1952) = 1 + 0 = 1
- Sumas[3]  (Año 1953) = 1 + 1 = 2
- Sumas[4]  (Año 1954) = 2 + 1 = 3
- Sumas[5]  (Año 1955) = 3 + 0 = 3
- Sumas[6]  (Año 1956) = 3 + 3 = 6
- Sumas[7]  (Año 1957) = 6 + 1 = 7
- Sumas[8]  (Año 1958) = 7 + 0 = 7
- Sumas[9]  (Año 1959) = 7 + 1 = 8
- Sumas[10] (Año 1960) = 8 + 0 = 8
- Sumas[11] (Año 1961) = 8 + 0 = 8

Arreglo Sumas = [0, 1, 1, 2, 3, 3, 6, 7, 7, 8, 8, 8]

-------------------------------------------------------------------------------
PASO 3: Ubicación Final de los Elementos (De izquierda a derecha)
-------------------------------------------------------------------------------
Recorremos la lista original y los ubicamos usando el mapa de 'Sumas', haciendo '++' para el siguiente:

1. "1955 - Pacto de Varsovia"          -> Sumas[1955]=3. Va al Índice 3. Sumas[1955] pasa a 4.
2. "1956 - Fundación Flat Earth"       -> Sumas[1956]=6. Va al Índice 6. Sumas[1956] pasa a 7.
3. "1955 - Bombardeo a Plaza de Mayo"  -> Sumas[1955]=4. Va al Índice 4. Sumas[1955] pasa a 5.
4. "1953 - Revolución Cubana"          -> Sumas[1953]=2. Va al Índice 2. Sumas[1953] pasa a 3.
5. "1952 - Coronación de Elizabeth II" -> Sumas[1952]=1. Va al Índice 1. Sumas[1952] pasa a 2.
6. "1961 - Yuri Gagarin"               -> Sumas[1961]=8. Va al Índice 8. Sumas[1961] pasa a 9.
7. "1958 - Creación de la NASA"        -> Sumas[1958]=7. Va al Índice 7. Sumas[1958] pasa a 8.
8. "1961 - Construcción Muro Berlín"   -> Sumas[1961]=9. Va al Índice 9. Sumas[1961] pasa a 10.
9. "1950 - Guerra de Corea"            -> Sumas[1950]=0. Va al Índice 0. Sumas[1950] pasa a 1.
10."1955 - Creación Vacuna Polio"      -> Sumas[1955]=5. Va al Índice 5. Sumas[1955] pasa a 6.

-------------------------------------------------------------------------------
ARREGLO DE SALIDA FINAL ORDENADO:
-------------------------------------------------------------------------------
- Índice 0: 1950 - Guerra de Corea
- Índice 1: 1952 - Coronación de Elizabeth II
- Índice 2: 1953 - Revolución Cubana
- Índice 3: 1955 - Pacto de Varsovia
- Índice 4: 1955 - Bombardeo a Plaza de Mayo
- Índice 5: 1955 - Creación Vacuna Poliomielítis
- Índice 6: 1956 - Fundación de Flat Earth Soc.
- Índice 7: 1958 - Creación de la NASA
- Índice 8: 1961 - Yuri Gagarin viaja al espacio
- Índice 9: 1961 - Construcción del Muro de Berlín

-------------------------------------------------------------------------------
RESPUESTAS TEÓRICAS PREGUNTADAS:
-------------------------------------------------------------------------------
1. ¿Cuál es la complejidad del algoritmo?
   La complejidad es O(N + K), donde N es la cantidad de elementos (10 sucesos)
   y K es el rango total de años posibles (12 casilleros). Como el rango K es un
   valor numérico muy pequeño, fijo y acotado, se comporta como una constante y
   asintóticamente el orden total se define como lineal: O(N).

2. ¿Qué sucede con el orden de los elementos de un mismo año?
   El orden relativo original se mantiene exactamente igual (por ejemplo, el
   Pacto de Varsovia venía antes que el Bombardeo a Plaza de Mayo, y en el resultado
   final se respetó esa misma prioridad). Esto ocurre porque Counting Sort es un
   ALGORITMO DE ORDENAMIENTO ESTABLE. La estabilidad se logra gracias al incremento
   secuencial (Sumas[anio]++) que empuja los asientos hacia la derecha a medida
   que aparecen elementos repetidos en el recorrido.
*/
