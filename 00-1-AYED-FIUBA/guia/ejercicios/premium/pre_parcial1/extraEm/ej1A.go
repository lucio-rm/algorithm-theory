package extraEm

/*

Implementar un TDA ColaConMinimo que además de las primitivas normales de Cola, tenga un aprimitiva Minimo() que devuelva el mínimo elemento actual.
Todo en O(1)

*/
// resolucion:

/*
PRIMITIVAS DE LA COLA
VerPrimero()
VerUltimo()
EstaVacia()
Encolar()
Desencolar()
*/
type nodoCola[T any] struct {
	dato      T
	siguiente *nodoCola[T]
}

type colaEnlazadaMinimo[T any] struct {
	primero *nodoCola[T]
	ultimo  *nodoCola[T]
	minimo  *nodoCola[T]
}

func (cola *colaEnlazadaMinimo[T]) VerPrimero() *nodoCola[T] {
	if cola.EstaVacia() {
		panic("La cola esta vacia")
	}
	return cola.primero
}

func (cola *colaEnlazadaMinimo[T]) VerUltimo() *nodoCola[T] {
	if cola.EstaVacia() {
		panic("La cola esta vacia")
	}
	return cola.ultimo
}

func (cola *colaEnlazadaMinimo[T]) EstaVacia() bool {
	return cola.primero == nil
}

func crearNodo[T any](valor T) *nodoCola[T] {
	return &nodoCola[T]{
		dato:      valor,
		siguiente: nil,
	}
}
func (cola *colaEnlazadaMinimo[T]) Encolar(nuevo_e T) {
	nuevo_nodo := crearNodo(nuevo_e)

	if cola.EstaVacia() {
		cola.primero = nuevo_nodo
	} else {
		cola.ultimo.siguiente = nuevo_nodo
	}

	cola.ultimo = nuevo_nodo
}

func (cola *colaEnlazadaMinimo[T]) Desencolar() T {
	if cola.EstaVacia() {
		panic("La cola esta vacia")
	}
	a_devolver := cola.primero.dato

	cola.primero = cola.primero.siguiente
	if cola.primero == nil {
		cola.ultimo = nil
	}
	return a_devolver
}

func (cola *colaEnlazadaMinimo[T]) Minimo() *nodoCola[T] {
	return cola.minimo
}
