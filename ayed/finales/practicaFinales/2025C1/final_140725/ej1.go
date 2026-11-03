package final140725

/*
Enunciado ejercicio 1:

Implementar la *primitiva* Invertir() para el Heap, que invierta su forma de comparar los elementos (es decir, si era de máximos, ahora sea de mínimos), sin modificar las funciones y primitivas previamente implementadas (simplemente contener todo el cambio dentro de la primitiva).
Indicar y justificar la complejidad del algoritmo.
Indicar qué consecuencias podría tener esta forma de implementación si se invoca a la primitiva Invertir una cantidad 'k' de veces, y cómo podría resolverse si se permitiera modificar otras funciones y/o primitivas (y/o la estructura del heap en sí).


*/
/*
PLANTEO:
Para invertir el comportamiento (de máximos a mínimos) sin tocar la estructura interna, debemos envolver la función `cmp` original. Si antes `cmp(a, b)` nos ordenaba de mayor a menor, ahora devolvemos `cmp(b, a)` (es lo mismo que `cmp(a, b) * -1`).
Luego de reemplazar la función, llamamos al algoritmo `heapify` (el cual aplica `downheap` desde la mitad del arreglo hasta el inicio) para arreglar el árbol en O(N).
*/
type heap[T any] struct {
	datos    []T
	cantidad int
	cmp      func(T, T) int
}

func (h *heap[T]) Invertir() {
	cmpVieja := h.cmp

	// Invertimos la lógica matemática
	h.cmp = func(a, b T) int {
		return cmpVieja(b, a)
	}

	// Aplicamos Heapify de manual
	for i := (h.cantidad / 2) - 1; i >= 0; i-- {
		h.downheap(i)
	}
}

/*
COMPLEJIDAD Y PREGUNTAS TEÓRICAS:
- Complejidad Temporal: O(N) siendo N la cantidad de elementos. Reasignar la función es O(1), y el ciclo for que aplica `downheap` sobre la primera mitad es matemáticamente el algoritmo `heapify`, cuya sumatoria de costos converge a O(N).
- Consecuencias de invocar K veces: Si se invoca K veces, el costo será O(K * N). Si K es muy grande, deteriora la performance asintótica innecesariamente.
- ¿Cómo se soluciona modificando la estructura? Se puede agregar un campo booleano `invertido bool` al struct `heap`. La función Invertir() simplemente haría `h.invertido = !h.invertido` en O(1). Luego, modificaríamos `downheap` y `upheap` para que, antes de comparar, verifiquen si `invertido` es true, multiplicando el resultado de `h.cmp` por -1.
*/
