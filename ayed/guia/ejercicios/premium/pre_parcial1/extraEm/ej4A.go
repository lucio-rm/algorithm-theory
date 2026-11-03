package extraEm

/*

Dada una ListaEnlazada, implementar InvertirPrimeros(k int) que invierta los primeros k nodos.
O(k), O(1) extra.


*/
// invertir : el que estba primero pasa a ser ultimo, y asi.

type nodoLista[T any] struct {
	dato      T
	siguiente *nodoLista[T]
}

type listaEnlazada[T any] struct {
	primero *nodoLista[T]
	ultimo  *nodoLista[T]
	largo   int
}

func (lista *listaEnlazada[T]) InvertirPrimeros(k int) {
	// Casos base: si la lista está vacía, tiene un elemento o k no pide invertir nada
	if lista.primero == nil || lista.primero == lista.ultimo || k <= 1 {
		return
	}

	// Si k es mayor que el largo, nos limitamos a invertir toda la lista
	if k > lista.largo {
		k = lista.largo
	}

	var anterior *nodoLista[T] = nil
	actual := lista.primero
	primerNodoOriginal := lista.primero // Guardamos el que hoy es primero, porque será el último del tramo invertido

	// Un solo ciclo O(k) para dar vuelta las flechas
	for i := 0; i < k && actual != nil; i++ {
		siguienteTemporal := actual.siguiente // 1. Respaldamos el futuro
		actual.siguiente = anterior           // 2. Damos vuelta la flecha (Inversión)
		anterior = actual                     // 3. Avanzamos el anterior
		actual = siguienteTemporal            // 4. Avanzamos el actual
	}

	// Reenganchamos el tramo invertido con el resto de la lista (nodo k+1)
	primerNodoOriginal.siguiente = actual

	// Actualizamos la cabeza de la lista: el que era el nodo k ahora es el primero
	lista.primero = anterior

	// Caso borde: Si invertimos TODOS los elementos de la lista,
	// el que era el primero original ahora pasa a ser el último físico.
	if actual == nil {
		lista.ultimo = primerNodoOriginal
	}
}
