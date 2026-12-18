package tallerPreP

/*
Ejercicio 5: Heap.Patova(...)

Implementar una primitiva Filter(f func(T) bool) para el Heap, que deje al heap únicamente con los elementos para los que la función devuelva true.

La primitiva debe funcionar en O(n), siendo n la cantidad de elementos inicialmente en el heap.


Por supuesto, luego de aplicar la operación, el heap debe quedar en un estado válido para poder seguir operando. Justificar la complejidad de la primitiva implementada.

*/

type heap[T any] struct {
	datos    []T
	cantidad int
	cmp      func(T, T) int
}

// func. aux
func upheap[T any](arreglo []T, pos int, cmp func(T, T) int) {
	if pos == 0 {
		return
	}

	padre := (pos - 1) / 2
	if cmp(arreglo[pos], arreglo[padre]) > 0 {
		// si da mayor a 0, el hijo es mayor que el padre.

		arreglo[pos], arreglo[padre] = arreglo[padre], arreglo[pos]
		//swap, elem. en la pos padre, volvemos a llamar ahsta que llegue a la raiz
		upheap(arreglo, padre, cmp)
	}
}

func downheap[T any](arreglo []T, cant int, pos int, cmp func(T, T) int) {
	padre := pos
	hijoIzq := 2*padre + 1
	hijoDer := 2*padre + 2

	max := padre

	if hijoIzq < cant && cmp(arreglo[hijoIzq], arreglo[max]) > 0 {
		//nos fijamos si el h_izq existe y si su valor es mayor que el de "max" (que seria por ahora el padre), actualizamos max
		max = hijoIzq
	}

	if hijoDer < cant && cmp(arreglo[hijoDer], arreglo[max]) > 0 {
		max = hijoDer
	}

	if max != padre {
		// si el padre cambio, la regla del heap (en maximo) esta rota
		arreglo[padre], arreglo[max] = arreglo[max], arreglo[padre]

		downheap(arreglo, cant, max, cmp)
	}

}

func heapify[T any](arreglo []T, cmp func(T, T) int) {
	cant := len(arreglo)
	for i := cant/2 - 1; i >= 0; i-- {
		downheap(arreglo, cant, i, cmp)
	}
}

func (heap *heap[T]) Filter(f func(T) bool) {
	if heap.cantidad == 0 {
		return
	}

	// 1. Filtrado Lineal O(n) usando dos punteros (Lectura / Escritura)
	posEscritura := 0
	for i := 0; i < heap.cantidad; i++ {
		if f(heap.datos[i]) {
			heap.datos[posEscritura] = heap.datos[i]
			posEscritura++
		}
	}

	// 2. Actualizamos la cantidad de la primitiva
	heap.cantidad = posEscritura

	// 3. Volvemos a empaquetar el Heap en O(n) usando la porción válida y SU función cmp
	heapify(heap.datos[:heap.cantidad], heap.cmp)
}

/*
complejidad:

nuestro peor caso es que todos los elementos del heap me den false, por lo tanto "swapeo" 'n' veces (siendo n la cantidad de elementos del heap).

seguimiento:

arr := [10, 2, 5, 9, 33, 12, 8]
h.cant = 7
func (a) bool {
	a % 2 == 0
}

	if heap.cantidad == 0 {
		return
	}
	if !(f(heap.datos[*indice])) {
		heap.datos[*indice], heap.datos[heap.cantidad-1] = heap.datos[heap.cantidad-1], heap.datos[*indice]
		heap.cantidad--

	} else {
		*indice++
	}


arr := [10, 2, 5, 9, 33, 12, 8]
for :
indice = 0
h[0] = 10, true
indice++
, i = 1
h[1] = 2
i++
h[2] = 5, false
h[2], h[6] = h[6], h[2]
 5 -> 8, 8 -> 5
h.cant--, = 6

arr := [10, 2, 8, 9, 33, 12]
h[2] = 8, true
i++
h[3] = 9, false
h[3], h[5] = h[5], h[3]
 9 -> 12, 12-> 9


arr := [10, 2, 5, 12, 33]
h[3] = 12, true
i++
h[]
*/
