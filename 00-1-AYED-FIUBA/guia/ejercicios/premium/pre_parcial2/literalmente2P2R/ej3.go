package literalmente2p2r

/*
ejercicio 3:
Nuestra plataforma de canciones sigue creciendo. Para incrementar la variedad de canciones disponibles, nos contactamos con k grupos para incorporar un conjunto de canciones de cada grupo. La iniciativa fue exitosa, cada grupo nos brindo acceso a n canciones, en forma de un arreglo ordenado pro año de publicación.
Implementar una función que reciba los 'k' arreglos ordenados de n canciones, y devuelva un solo arreglo de longitud k*n con todas las canciones ordenadas por ese mismo criterio. Podés ver el struct cancion al final.
Indicar y justificar la complejidad de la función implementada.

	type cancion struct {
		titulo String
		artista String
		año int
		duracion int
	}
*/
type cancion struct {
	titulo   string
	artista  string
	año      int
	duracion int
}

/*
===============================================================================
                       JUSTIFICACIÓN DE LA COMPLEJIDAD TEMPORAL
===============================================================================
Definimos K como la cantidad de grupos (canales) y N como la cantidad de canciones
por grupo (largo de cada arreglo individual). El total de elementos es M = K * N.

1. Inicialización del Heap: Se inserta 1 elemento por cada uno de los K canales.
   Hacer K operaciones de 'heap.Push' en un heap que crece hasta tamaño K toma
   un tiempo de O(K * log K) (o incluso O(K) si se usara heapify directo).
2. Procesamiento Principal: El bucle extrae un elemento del heap y mete otro. Esto
   se repite exactamente por cada una de las M canciones totales (K * N).
   Cada extracción ('Pop') e inserción ('Push') en un heap cuyo tamaño máximo está
   estrictamente acotado por K toma tiempo logarítmico O(log K).
   El costo de esta etapa es O(K * N * log K).

Suma Total de la Complejidad Temporal:
T(K, N) = O(K * log K) + O(K * N * log K) -> Dominando términos principales:

👉 O(K * N * log K)

Esta complejidad es sumamente eficiente y óptima. Al explotar la precondición de
que cada canal ya venía ordenado individualmente, el Heap actúa como un embudo
de tamaño fijo K, logrando vencer la barrera tradicional de ordenamiento completo
que hubiese demorado O(K * N * log(K * N)).
*/
