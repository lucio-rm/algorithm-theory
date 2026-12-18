package u6

import "tdas/cola_prioridad"

/*

pag 30 - 6.12: -
(***) Implementar un algoritmo que reciba un arreglo de n números, y un número k, y devuelva los k números dentro del arreglo cuya suma sería la máxima (entre todos los posibles subconjuntos de k elementos de dicho arreglo). La solución debe ser mejor que O(n log n) si k<<n. Indicar y justificar la complejidad de la función implementada.

*/

/*
Yo sé que a ese arreglo lo paso a un MAX-Heap, voy a tener al maximo en la primer posicion.
a eso, tengo en cuenta que la suma máxima va a ser entre el primero yu los dos hijos, o entre los k hijos que me pida, siempre busco y voy sumando al MAYOR (osea si es arbol izquierdista, va a ser el hijo izquierdo mayor al hijo de derecho).
si k = 1, devuelvo el primero. si k = 2, el priemro + hijo_izquierdo, k = 3, perimero + h_i + h_d
si k = 4, raiz + h_i + h_d + h_i (pos[3] del arreglo).

heapify cuesta O(n). Desencolar para ir sumando cuesta O(logn). voy a desencolar k veces, pero como k < n, no me va a quedar O(knlogn) va a ser O(nlogn).

corregime si estoy equivocado.
*/

func kSuma(arr []int, k int) []int {
	cmpMax := func(a, b int) int {
		return a - b
	}
	heap := cola_prioridad.CrearHeapArr(arr, cmpMax)

	subconjunto := make([]int, k)
	for i := 0; i < k; i++ {
		subconjunto[i] = heap.Desencolar()
	}

	return subconjunto

}

/*

Crear el Heap (Heapify): La función CrearHeapArr cuesta exactamente O(n).

Desencolar k veces: Cada Desencolar en un heap de n elementos cuesta O(log n). Como lo metiste en un for que da k vueltas, esa parte del código cuesta O(k log n).

Para sacar la complejidad total, simplemente sumamos las dos etapas:
	Total = O(n + k log n)¿Por qué esto responde a la trampa del enunciado que dice "mejor que O(n log n) si k << n"?
	Si k es un número minúsculo comparado con n (ejemplo: tenés un millón de números y solo querés los 3 más grandes), el término k log n se vuelve tan chiquito que desaparece, y tu algoritmo termina comportándose casi como si fuera lineal O(n). ¡Por eso tu solución es óptima!


*/
