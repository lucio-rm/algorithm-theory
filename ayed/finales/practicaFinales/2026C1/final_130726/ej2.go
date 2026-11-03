package final_130726

/*
Enunciado ejercicio 2:

Implementar una primitiva para el árbol binario que determine si el mismo cumple con la propiedad de ABB.
Indicar y justificar la complejidad del algoritmo.
Ayuda: ponete ejemplos, porque sino es probable que te pierdas de algunos casos.

*/

/*
Comentario del planteo:
(no hace falta fijarte que tenga mas de dos hijos, ya estas en la estructura del arbol binario)
CAÍSTE EN LA TRAMPA MORTAL. Un ABB NO ES solo que "el hijo izquierdo sea menor y el derecho mayor".
hay que fijarse en los subHijos de estos también.
Para validarlo, hay que arrastrar los límites (Mínimo y Máximo) por cada recursión. Como los datos son genéricos (T), usamos punteros (*T) para representar el "infinito" cuando un límite no está definido.
*/

type ab[T any] struct {
	izquierdo *ab[T]
	derecho   *ab[T]
	dato      T
}

func (arbol *ab[T]) CumplePropiedad(cmp func(T, T) int) bool {
	// Llamamos a una función auxiliar pasando nil como límites infinitos
	return arbol.cumpleRecursivo(cmp, nil, nil)
}

func (arbol *ab[T]) cumpleRecursivo(cmp func(T, T) int, min *T, max *T) bool {
	if arbol == nil {
		return true
	}

	// Verificamos si rompe el límite inferior (debe ser estrictamente mayor al min)
	if min != nil && cmp(arbol.dato, *min) <= 0 {
		return false
	}

	// Verificamos si rompe el límite superior (debe ser estrictamente menor al max)
	if max != nil && cmp(arbol.dato, *max) >= 0 {
		return false
	}

	// Para el hijo izquierdo, su nuevo máximo es el dato actual (arbol.dato)
	// Para el hijo derecho, su nuevo mínimo es el dato actual (arbol.dato)
	return arbol.izquierdo.cumpleRecursivo(cmp, min, &arbol.dato) && arbol.derecho.cumpleRecursivo(cmp, &arbol.dato, max)
}

/*
Complejidad:
Temporal: O(n), siendo n la cantidad de nodos del árbol. Visitamos cada nodo exactamente una vez. Como las validaciones internas (la comparación cmp) son O(1), por Teorema Maestro resulta T(n) = 2T(n/2) + O(1) -> O(n).
Espacial: O(h) siendo h la altura del árbol, debido al stack de llamadas de la recursividad (en el peor caso h=n si es una lista degenerada, O(log n) si está balanceado).
*/
