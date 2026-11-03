package final140725

/*
Enunciado ejercicio 4:

Implementar para la lista enlazada la *primitiva* Downsample (k int). Esta debe eliminar todos los elementos que se encuentren en posiciones múltiplos de k (k > 1).
La primera posición es la posición 0.
Indicar y justificar la complejidad del algoritmo implementado.


*/
/*
PLANTEO:
Nos piden borrar elementos en posiciones múltiplos de K. Ojo que posición 0 % k == 0 siempre.
Tenemos que llevar un puntero `anterior` para poder "saltear" (borrar) el `actual` en O(1).
Como la posición 0 siempre se borra, hay que actualizar el `lista.primero` de entrada.
Usamos la matemática simple: un `posicion++` y un if `posicion % k == 0`.
*/

type nodoLista[T any] struct {
	dato      T
	siguiente *nodoLista[T]
}

type lista[T any] struct {
	primero *nodoLista[T]
	ultimo  *nodoLista[T]
	largo   int
}

func (l *lista[T]) Downsample(k int) {
	if l.primero == nil || k <= 1 {
		return
	}

	var anterior *nodoLista[T] = nil
	actual := l.primero
	posicion := 0

	for actual != nil {
		if posicion%k == 0 {
			// Logica de borrado
			if anterior == nil {
				l.primero = actual.siguiente // Borramos el primero real
			} else {
				anterior.siguiente = actual.siguiente // Puenteamos el actual
			}
			l.largo--

			// Si acabamos de borrar el último, arreglamos el puntero
			if actual.siguiente == nil {
				l.ultimo = anterior
			}
		} else {
			// Solo avanzamos 'anterior' si NO borramos el nodo
			anterior = actual
		}

		actual = actual.siguiente
		posicion++
	}
}

/*
COMPLEJIDAD:
Temporal: O(n), siendo n la cantidad de nodos. Recorremos la lista exactamente una sola vez, ejecutando asignaciones de punteros y matemática modular, lo cual cuesta O(1) en cada paso.
Espacial: O(1). Solo usamos tres variables enteras/punteros (`actual`, `anterior`, `posicion`), modificando la lista in-place.
*/
