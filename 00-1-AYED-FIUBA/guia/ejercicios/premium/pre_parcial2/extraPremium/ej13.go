package extraPremium

/*
ejercicio 13: Map sobre Heap (En O(N))
Implementar una primitiva para el TDA Heap llamada Map(f func(T) T). Esta primitiva debe aplicar la funcion f a cada uno de los elementos del Heap, mutando su valor.
Restriccion estricta: Luego de aplicar los cambios, la estructura debe seguir siendo un Heap valido. La complejidad final de la primitiva debe ser O(N).
Justificar como se logra el orden O(N) sin incurrir en O(N log N).
*/

/*
planteo:
Tu pensamiento ("no se me ocurre forma de mantener la propiedad del heap en O(n)") es super normal. La realidad es que NO SE PUEDE mantener la propiedad de a un elemento a la vez sin irte a O(N log N).
La TRAMPA de este ejercicio (y de cualquier filtro o modificacion interna de Heap que pida O(N)) es que NO tenes que preocuparte por mantener la propiedad MIENTRAS haces los cambios.
Rompe todo con confianza. Cambia todos los valores del arreglo usando un For comun y silvestre O(N).
Y una vez que terminaste de arruinar el Heap y el arreglo es un desastre, lo RECONSTRUIS DE GOLPE llamando a la funcion mágica: Heapify (que casualmente es O(N)).
*/
type heap[T any] struct {
	datos    []T
	cantidad int
	cmp      func(T, T) int
}

func (h *heap[T]) Map(f func(T) T) {
	// 1. Recorremos TODO el arreglo interno a lo bruto, rompiendo la propiedad
	for i := 0; i < h.cantidad; i++ {
		h.datos[i] = f(h.datos[i])
	}

	// 2. Ahora tenemos un arreglo con datos validos pero desordenado (no es Heap).
	// Aplicamos el algoritmo de Heapify In-Place (Downheaps desde la mitad hacia atras).
	// Esto lo reordena en O(N).
	heapify(h.datos, h.cmp)

	/*
		el pj hizo esto:
		ultimoPadre := (h.cantidad / 2) - 1

	    for i := ultimoPadre; i >= 0; i-- {
	        downheap(h.datos, h.cantidad, i, h.cmp)
	    }
	*/
}

/*
Complejidad:
Temporal: O(N).
Explicacion:
1. Iteramos el arreglo de tamaño N una sola vez, aplicando la funcion f a cada elemento. Suponiendo que f es O(1), este for cuesta O(N).
2. Luego de modificar los datos, el arreglo pierde la propiedad de Heap. Para restaurarla, aplicamos el algoritmo clásico de Heapify, realizando llamadas a downheap desde el último nodo no-hoja hasta la raíz. Por demostración matemática vista en clase, el proceso de Heapify tiene una complejidad temporal estricta de O(N).
Sumando ambas partes: O(N) + O(N) = O(N).
Espacial: O(1) ya que modificamos in-place y no creamos arreglos auxiliares.
*/
