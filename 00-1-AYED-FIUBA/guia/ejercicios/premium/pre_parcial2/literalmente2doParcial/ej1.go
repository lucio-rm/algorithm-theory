package literalmente2doParcial

/*

Enunciado ej.1:
Implementar en Go una primitiva para el árbol binario (AB) como el definido al dorso de este examen, que reciba una función de comparación y determine si el mismo cumple con la propiedad de Heap de máximos para dicha función de comparación.

Indicar y justificar la complejidad de la primitiva implementada.

*/

type ab[T any] struct {
	izquierda *ab[T]
	derecha   *ab[T]
	dato      T
}

// EsHeapMaximo determina si el árbol actual cumple la propiedad de Heap de máximos.
func (arbol *ab[T]) EsHeapMaximo(cmp func(T, T) int) bool {
	// Caso base 1: Un árbol vacío (nil) cumple la propiedad por definición
	if arbol == nil {
		return true
	}

	// 1. CHEQUEO DEL HIJO IZQUIERDO
	if arbol.izquierda != nil {
		// cmp(A, B) > 0 significa que A es mayor que B.
		// Si el dato del hijo izquierdo es STRICTAMENTE MAYOR que el del padre, rompe el Heap.
		if cmp(arbol.izquierda.dato, arbol.dato) > 0 {
			return false
		}
	}

	// 2. CHEQUEO DEL HIJO DERECHO
	if arbol.derecha != nil {
		// Si el dato del hijo derecho es STRICTAMENTE MAYOR que el del padre, rompe el Heap.
		if cmp(arbol.derecha.dato, arbol.dato) > 0 {
			return false
		}
	}

	// 3. RECURSIÓN DIRECTA SOBRE LOS SUBÁRBOLES
	// Invocamos el método directamente sobre los punteros de los hijos.
	// Al evaluar 'arbol.izquierda.EsHeapMaximo(cmp)', la lógica vuelve a arrancar tratándolo como raíz.
	return arbol.izquierda.EsHeapMaximo(cmp) && arbol.derecha.EsHeapMaximo(cmp)
}

/*

Justificación de la Complejidad Temporal

Definimos (N) como la cantidad total de nodos presentes en el árbol binario.

Caso Promedio y Peor Caso: ({O(N)}) (Lineal)
Dado que un árbol binario genérico no posee ninguna propiedad de ordenamiento izquierda/derecha (como sí la tiene un ABB), es matemáticamente imposible determinar si cumple la propiedad de Heap sin inspeccionar absolutamente todos los nodos.
El algoritmo visita cada nodo una única vez. En cada visita, realiza únicamente operaciones de tiempo constante (O(1)): validaciones de punteros nil y ejecuciones de la función cmp. Al multiplicar un costo (O(1)) por los (N) nodos, la complejidad total es lineal.

Mejor Caso: ({O(1)}) (Constante)
Ocurre cuando la raíz principal o uno de sus hijos directos viola la propiedad de Heap de máximos. El algoritmo ejecuta las primeras comparaciones locales, retorna false de inmediato e interrumpe cualquier recorrido recursivo en tiempo constante.


*/
