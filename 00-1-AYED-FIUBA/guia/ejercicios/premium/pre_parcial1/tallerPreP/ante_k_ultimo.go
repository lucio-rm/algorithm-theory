package pre_parcial

/*
ANTE-K-ÚLTIMO
Dada una lista enlazada implementada con las siguientes estructuras:

	type nodoLista[T any] struct {
	   prox *nodoLista[T]
	   dato T
	}

	type ListaEnlazada[T any] struct {
	   prim *nodoLista[T]
	}

Escribir una primitiva de lista que devuelva el elemento que esté a k posiciones del final (el ante-k-último), recorriendo la lista una sola vez y sin usar estructuras auxiliares.
Considerar que k es siempre menor al largo de la lista.

Por ejemplo, si se recibe la lista [1, 5, 10, 3, 6, 8], y k = 4, debe devolver 10.

Indicar y justificar el orden de complejidad de la primitiva.
*/
type nodoLista[T any] struct {
	prox *nodoLista[T]
	dato T
}

type ListaEnlazada[T any] struct {
	prim *nodoLista[T]
}

func (l *ListaEnlazada[T]) ObtenerKUltimo(k int) T {
	rapido := l.prim
	lento := l.prim

	for range k {
		rapido = rapido.prox
	}

	for rapido.prox != nil {
		rapido = rapido.prox
		lento = lento.prox
	}

	return lento.dato
}
