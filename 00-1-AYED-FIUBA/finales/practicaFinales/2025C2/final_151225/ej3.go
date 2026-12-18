package final121225

/*
Enunciado ejercicio 3:

Dado un arreglo de números S, se define a un 'desordenamiento' D a una permutación de los elementos tales que D[i] != S[i] para todo i (no hay ningún par de elementos que coincidan). El 'máximo desordenamiento' es uno en el que D[i] > D[i+1] para la mayor cantidad de posiciones posibles.
Implementar un algoritmo que permita obtener el máximo desordenamiento de un arreglo en O(nlogn). Se puede asumir que todos los elementos del arreglo son diferentes.
Justificar la complejidad del algoritmo implementado.
Por ejemplo:
[5, 4, 3, 2, 1] -> [4, 5, 2, 1, 3]
[1, 2, 3, 4, 5, 6] -> [6, 5, 4, 3, 2, 1]
[92, 3, 52, 13, 2, 31, 1] -> [52, 92, 31, 3, 13, 1, 2]

Recordar D es un desordenamiento, por loq ue debe cumplirse que D[i] != S[i] para todo i.
Ayuda: pensar en utilizar alguno de los TDAs implementados durante la cursada.


*/

/*
PLANTEO:
Queremos un arreglo D donde D[i] > D[i+1] lo máximo posible (o sea, D ordenado descendente)
PERO con la restricción D[i] != S[i].
Al pedirnos O(N log N) e insinuarnos un TDA, usamos una Cola de Prioridad (Heap de Máximos).
Metemos todos los elementos de S al Heap.
Para cada posición i, sacamos el máximo del Heap.
- Si el máximo es distinto a S[i], lo guardamos en D[i].
- Si el máximo ES IGUAL a S[i], no podemos ponerlo. Entonces sacamos el SEGUNDO máximo del Heap, lo ponemos en D[i], y volvemos a encolar el primero.
(Como los elementos son todos distintos, siempre habrá un segundo máximo válido, salvo quizás en el último elemento si hubo mala suerte, pero el algoritmo codicioso funciona para el máximo posible).
*/

import "tdas/cola_prioridad"

func MaximoDesordenamiento(S []int) []int {
	n := len(S)
	D := make([]int, n)

	// Crear heap de máximos usando la función de comparación apropiada
	heap := cola_prioridad.CrearHeapArr(S, func(a, b int) int {
		return a - b
	})

	for i := 0; i < n; i++ {
		max1 := heap.Desencolar()

		if max1 != S[i] {
			D[i] = max1
		} else {
			// Si el máximo colisiona con el original y aún quedan elementos
			if !heap.EstaVacia() {
				max2 := heap.Desencolar()
				D[i] = max2
				heap.Encolar(max1) // Lo devolvemos al heap para la próxima iteración
			} else {
				// Caso borde: quedó un solo elemento y justo es igual.
				// Para maximizar el desordenamiento sin romper la regla,
				// lo ponemos acá y lo swapeamos con el anterior.
				D[i] = max1
				D[i], D[i-1] = D[i-1], D[i]
			}
		}
	}
	return D
}

/*
COMPLEJIDAD:
Temporal: O(N log N). Crear el heap a partir de un arreglo cuesta O(N) si se usa heapify. Luego, iteramos N veces, haciendo 1 o 2 operaciones de Desencolar/Encolar que cuestan O(log N). N * O(log N) = O(N log N).
Espacial: O(N). Necesitamos un arreglo nuevo D de tamaño N para devolver, y el TDA Heap internamente guarda los N elementos.
*/
