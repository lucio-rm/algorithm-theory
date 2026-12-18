package extraEm

/*

Dada una ListaEnlazada, implementar Intercalar(otra *ListaEnlazada) que intercale nodo a nodo ambas listas.
O(n)

*/

type nodOLista[T any] struct {
	dato      T
	siguiente *nodoLista[T]
}

type listAEnlazada[T any] struct {
	primero *nodoLista[T]
	ultimo  *nodoLista[T]
	largo   int
}

func (lista *listAEnlazada[T]) Intercalar(otra *listAEnlazada[T]) {
	// Caso base: si alguna de las dos listas está vacía, no hay nada que intercalar
	if lista.primero == nil || otra.primero == nil {
		if lista.primero == nil {
			// Si la primera estaba vacía, ahora adopta todo lo de la otra
			lista.primero = otra.primero
			lista.ultimo = otra.ultimo
			lista.largo = otra.largo
		}
		return
	}

	actualA := lista.primero
	actualB := otra.primero

	// Iteramos mientras tengamos nodos en ambas listas para intercalar
	for actualA != nil && actualB != nil {
		sigA := actualA.siguiente // Respaldamos el siguiente de la lista A
		sigB := actualB.siguiente // Respaldamos el siguiente de la lista B

		// Si todavía nos queda camino en A, metemos el nodo de B en el medio
		if sigA != nil {
			actualA.siguiente = actualB
			actualB.siguiente = sigA
		} else {
			// Si A llegó a su último nodo original, simplemente le colgamos
			// todo el resto que quede de la lista B y actualizamos el último
			actualA.siguiente = actualB
			lista.ultimo = otra.ultimo
			break
		}

		// Avanzamos los punteros de control a sus posiciones originales respaldadas
		actualA = sigA
		actualB = sigB
	}

	// Actualizamos el largo total de la lista principal
	lista.largo += otra.largo

	// Vaciamos la otra lista según las buenas prácticas de este tipo de ejercicios
	otra.primero = nil
	otra.ultimo = nil
	otra.largo = 0
}
