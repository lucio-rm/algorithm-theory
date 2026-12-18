package heap

/*
Enunciado:

Implementar la primitiva Filter(f func(T) bool) para el Heap de Mínimos. Esta primitiva debe modificar internamente el heap de forma tal que solo se queden los elementos para los cuales la función f devuelve true.

Importante: La primitiva debe ejecutarse en tiempo O(n) siendo n la cantidad de elementos iniciales, y el Heap resultante debe cumplir con la propiedad de Heap para poder seguir operando.
La estructura que tenés disponible:

	type heap[T any] struct {
	    datos    []T
	    cantidad int
	    cmp      func(T, T) int
	}

// Tenés a disposición las funciones privadas (ya hechas):
// func (h *heap[T]) downheap(pos int)
// func (h *heap[T]) upheap(pos int)
*/
/*
Planteo:
Tu idea de hacer downheap desde cantidad/2 - 1 hasta 0 está PERFECTA. Ese es el algoritmo mágico de "Heapify" para armar un heap en O(N).

¿Cuál es el problema de tu código? Que estás haciendo un make([]T, cantidad) y usando arreglos auxiliares. Si tenés acceso a la estructura interna (heap.datos), lo mejor y más eficiente es compactar el arreglo in-place (sobre sí mismo) usando dos índices. Un índice recorre todo, y otro índice anota dónde se guardan los válidos. Así pasas de ocupar O(N) de memoria extra a O(1).

*/
type heap[T any] struct {
	datos    []T
	cantidad int
	cmp      func(T, T) int
}

func (h *heap[T]) Filter(f func(T) bool) {
	// Compactamos los elementos in-place (sobre el mismo arreglo)
	j := 0 // índice para guardar los elementos que devuelven true
	for i := 0; i < h.cantidad; i++ {
		if f(h.datos[i]) {
			h.datos[j] = h.datos[i]
			j++
		}
	}

	h.cantidad = j // Actualizamos la cantidad real de elementos

	// Heapify: Aplicamos downheap de abajo hacia arriba en O(N)
	for i := (h.cantidad / 2) - 1; i >= 0; i-- {
		h.downheap(i)
	}
}

/*
Complejidad: O(n)Temporal: O(n). Recorremos los n elementos del arreglo una vez para filtrarlos (O(n)). Luego, el algoritmo de "Heapify" (aplicar downheap desde la mitad hasta 0) está demostrado matemáticamente que cuesta O(n). Total = O(2n) = O(n).Espacial: O(1). No creamos ningún arreglo nuevo, reutilizamos el mismo.
*/
