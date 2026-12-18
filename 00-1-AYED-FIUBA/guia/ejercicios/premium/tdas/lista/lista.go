package lista

type Lista[T any] interface {
	// pre condiciones: -
	// post condiciones: devuelve true/false dependiendo si la lista esta vacia, o no
	EstaVacia() bool

	// pre condiciones: se le pasa por parametro un dato de tipo [T any]
	// post condiciones: el primer elemento pasa a ser el segundo. Y el dato pasado, pasa a ser el primer elemento de la lista.
	InsertarPrimero(T)

	// pre condiciones: se le pasa por parámetro un dato de tipo [T any]
	// post condiciones: el último elemento pasa a ser el anteúltimo. y el dato pasado, pasa a ser el último elemento de la lista
	InsertarUltimo(T)

	// pre condiciones: -
	// post condiciones: Borra el primer elemento de la lista, y el segundo elemento pasa a ser el primero. Devuelve el dato borrado. Tira "panic" si la lista esta vacía con su respectivo mensaje.
	BorrarPrimero() T

	// pre condiciones: -
	// post condiciones: Devuelve el primer dato de la lista. Tira "panic" si la lista esta vacía con su respectivo mensaje
	VerPrimero() T

	// pre condiciones: -
	// post condiciones: devuelve el último dato de la lista. Tira "panic" si la lista esta vacía con su respectivo mensaje
	VerUltimo() T

	// pre condiciones: -
	// post condicionces:Devuelve el largo de la lista (un valor entero)
	Largo() int

	/*
		Iterar recibe una funcion 'visitar' que aplica a todos los datos de la lista, hasta que la lista termine o la funcion devuelva false.
	*/
	Iterar(visitar func(T) bool)

	// pre condiciones: -
	// post condiciones: devuelve un " IteradorLista[T]" (con primitivas explicadas abajo)
	Iterador() IteradorLista[T]
}

type IteradorLista[T any] interface {
	// pre condiciones: -
	// post condiciones: El iterador devuelve el valor en el que esta posicionado en el momento ejecutado. Si el iterador ya iteró sobre todos los elementos, entra en "panic" con un mensaje "El iterador termino de iterar".
	VerActual() T

	// pre condiciones: -
	// post condiciones: devuelve true/false dependiendo si el puntero del dato en el que el iterador esta posicionado apunta a otro dato (nodo, devuelve true) o a nada (nil, devuelve false)
	HayAlgoMas() bool

	// pre condiciones: -
	// post condiciones: Avanza al siguiente dato de la lista. Si el iterador ya iteró sobre todos los elementos, entra en "panic" con un mensaje "El iterador termino de iterar"
	Avanzar()

	// pre condiciones: recibe un valor de tipo [T any]
	// post condiciones: el valor ingresado el iterador lo pone en el lugar donde esta posicionado en la lista
	Insertar(T)

	// pre condiciones: -
	// post condiciones: el iterador borra el elemento de la lista donde esta posicionado. Si el iterador ya iteró sobre todos los elementos, entra en "panic" con un mensaje "El iterador termino de iterar"
	Borrar() T
}
