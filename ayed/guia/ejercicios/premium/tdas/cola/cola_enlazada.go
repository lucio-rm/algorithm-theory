package cola

type nodoCola[T any] struct {
	dato      T
	siguiente *nodoCola[T]
}

type colaEnlazada[T any] struct {
	//puntero al primero para desencolar, y al último para enganchar al "nuevo"
	primero *nodoCola[T]
	ultimo  *nodoCola[T]
}

// pre condiciones: -
// post condiciones: devuelve una cola vacia para ser usada.
func CrearColaEnlazada[T any]() Cola[T] {
	//primero y ultimo arrancan en su default (nil)
	return new(colaEnlazada[T])
}

// pre condiciones: la cola tuvo que haber sido creada
// post condiciones: devuelve true si no hay elementos encolados (si 'primero' apunta a nil), sino false
func (cola *colaEnlazada[T]) EstaVacia() bool {
	return cola.primero == nil
}

// pre condiciones: recibe una cola ya creada.
// post condiciones: devuelve el valor del primero de la cola. si esta vacía devuelve un mensaje (y realiza el 'panic')
func (cola *colaEnlazada[T]) VerPrimero() T {
	if cola.EstaVacia() {
		panic("La cola esta vacia")
	}
	return cola.primero.dato
}

// pre condiciones: recibe una cola ya creada
// post condiciones: agrega un nuevo elemento a la cola, al final de ésta.
func (cola *colaEnlazada[T]) Encolar(nuevo_e T) {
	nuevo_nodo := crearNodo(nuevo_e)

	if cola.EstaVacia() {
		cola.primero = nuevo_nodo
	} else {
		cola.ultimo.siguiente = nuevo_nodo
	}

	cola.ultimo = nuevo_nodo

}

// pre condiciones: recibe una cola creada.
// post condiciones: saca el primer elemento de la cola y devuelve su valor. si esta vacia, entra en 'panic' y devuelve un mensaje.
func (cola *colaEnlazada[T]) Desencolar() T {
	if cola.EstaVacia() {
		panic("La cola esta vacia")
	}
	a_devolver := cola.primero.dato

	cola.primero = cola.primero.siguiente
	// cubro el caso de si habia 1 solo nodo en la cola (si se vacio, el ultimo tambien es nil)
	if cola.primero == nil {
		cola.ultimo = nil
	}
	return a_devolver
}

func crearNodo[T any](valor T) *nodoCola[T] {
	return &nodoCola[T]{
		dato:      valor,
		siguiente: nil,
	}
}
