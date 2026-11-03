package lista

type nodoLista[T any] struct {
	dato      T
	siguiente *nodoLista[T]
}

type listaEnlazada[T any] struct {
	primero *nodoLista[T]
	ultimo  *nodoLista[T]
	largo   int
}

// pre condiciones: le paso por parametro un dato tipo [T any]
// post condiciones: crea y devuelve un nodo con sus valores default + el dato pasado.
func crearNodo[T any](dato T) *nodoLista[T] {
	return &nodoLista[T]{
		dato: dato,
	}
}

// pre condiciones: -
// post condiciones: devuelve un tipo Lista con sus respectivas primitivas y con los valores default.
func CrearListaEnlazada[T any]() Lista[T] {
	return &listaEnlazada[T]{}
}

func (lista *listaEnlazada[T]) EstaVacia() bool {
	return lista.largo == 0
}

func (lista *listaEnlazada[T]) InsertarPrimero(dato T) {
	nuevoNodo := crearNodo(dato)
	if lista.EstaVacia() {
		lista.ultimo = nuevoNodo
	} else {
		nuevoNodo.siguiente = lista.primero
	}
	lista.primero = nuevoNodo
	lista.largo++
}

func (lista *listaEnlazada[T]) InsertarUltimo(dato T) {
	nuevoNodo := crearNodo(dato)
	if lista.EstaVacia() {
		lista.primero = nuevoNodo
	} else {
		lista.ultimo.siguiente = nuevoNodo
	}
	lista.ultimo = nuevoNodo
	lista.largo++
}

func (lista *listaEnlazada[T]) BorrarPrimero() T {
	if lista.EstaVacia() {
		panic("La lista esta vacia")
	}
	datoBorrado := lista.primero.dato
	lista.primero = lista.primero.siguiente

	// cubro el caso de si al borrar el primero la lista quedó vacia el último tambien apunta a nada
	if lista.primero == nil {
		lista.ultimo = nil
	}

	lista.largo--

	return datoBorrado
}

func (lista *listaEnlazada[T]) VerPrimero() T {
	if lista.EstaVacia() {
		panic("La lista esta vacia")
	}
	return lista.primero.dato
}

func (lista *listaEnlazada[T]) VerUltimo() T {
	if lista.EstaVacia() {
		panic("La lista esta vacia")
	}
	return lista.ultimo.dato
}

func (lista *listaEnlazada[T]) Largo() int {
	return lista.largo
}

// Iterador Interno

func (lista *listaEnlazada[T]) Iterar(visitar func(T) bool) {
	actual := lista.primero
	for actual != nil {
		if !visitar(actual.dato) {
			return
		}
		actual = actual.siguiente
	}
}

// Iterador Externo
type iterListaEnlazada[T any] struct {
	lista    *listaEnlazada[T]
	actual   *nodoLista[T]
	anterior *nodoLista[T]
}

func (lista *listaEnlazada[T]) Iterador() IteradorLista[T] {
	return &iterListaEnlazada[T]{
		lista:  lista,
		actual: lista.primero,
	}
}

func (iter *iterListaEnlazada[T]) VerActual() T {
	if !iter.HayAlgoMas() {
		panic("El iterador termino de iterar")

	}
	return iter.actual.dato
}

func (iter *iterListaEnlazada[T]) HayAlgoMas() bool {
	return iter.actual != nil
}

func (iter *iterListaEnlazada[T]) Avanzar() {
	if !iter.HayAlgoMas() {
		panic("El iterador termino de iterar")
	}
	iter.anterior = iter.actual
	iter.actual = iter.actual.siguiente
}

func (iter *iterListaEnlazada[T]) Insertar(dato T) {
	nuevoNodo := crearNodo(dato)
	nuevoNodo.siguiente = iter.actual

	if iter.anterior == nil {
		// si se pone al principio (el anterior es nil)
		iter.lista.primero = nuevoNodo
	} else {
		// caso que se inserte en el medio
		iter.anterior.siguiente = nuevoNodo
	}

	if iter.actual == nil { // si se inserta al final
		iter.lista.ultimo = nuevoNodo
	}

	iter.actual = nuevoNodo
	iter.lista.largo++
}

func (iter *iterListaEnlazada[T]) Borrar() T {
	if !iter.HayAlgoMas() {
		panic("El iterador termino de iterar")
	}

	datoBorrado := iter.actual.dato

	if iter.anterior == nil {
		iter.lista.primero = iter.actual.siguiente
	} else {
		iter.anterior.siguiente = iter.actual.siguiente
	}

	if iter.actual.siguiente == nil {
		iter.lista.ultimo = iter.anterior
	}

	iter.actual = iter.actual.siguiente

	iter.lista.largo--

	return datoBorrado
}
