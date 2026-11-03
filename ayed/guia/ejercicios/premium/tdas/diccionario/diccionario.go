package diccionario

type Diccionario[K comparable, V any] interface {
	// pre condiciones: recibe una clave K (comparable) y un dato V (genérico)
	// post condiciones: guarda el par clave-dato en el Diccionario. Si la clave ya se encontraba se actualiza el dato asociado.
	Guardar(clave K, dato V)

	// pre condiciones: recibe una clave K (comparable)
	// post condiciones: devuelve true si una clave ya se encuentra en el diccionario, o false en caso contrario.
	Pertenece(clave K) bool

	// pre condiciones: recibe una clave K (comparable)
	// post condiciones: devuelve el dato asociado a una clave. si la clave no pertenece, entra en "panic" con un mensaje de "la clave no pertenece al diccionario".
	Obtener(clave K) V

	// pre condiciones: recibe una clave K (comparable)
	// post condiciones: borra del Diccionario la clave indicada, devolviendo el dato que se encontraba asociado. Si la clave no pertenece al diccionario, debe entrar en pánico con un mensaje "la clave no pertenece al diccionario".
	Borrar(clave K) V

	// pre condiciones: -
	// post condiciones: devuelve la cantidad de elementos dentro del diccionario
	Cantidad() int

	// Iterar itera internamente el diccionario, aplicando la función pasada por parámetro a todos los elementos del mismo
	Iterar(func(clave K, dato V) bool)

	// Iterador devuelve un IterDiccionario para este Diccionario
	Iterador() IterDiccionario[K, V]
}

type IterDiccionario[K comparable, V any] interface {
	// pre condiciones: -
	// post condiciones: devuelve true si hay más datos para ver (si en el lugar donde se encuentra parado el iterador hay un elemento)
	HayAlgoMas() bool

	// pre condiciones: -
	// post condiciones: devuelve la clave y el dato del elemento actual en el que se encuentra posicionado el iterador. Si HaySiguiente devuelve false, debe entrar en "panic" con el mensaje "El iterador termino de iterar".
	VerActual() (K, V)

	// pre condiciones: -
	// post condiciones: si HaySiguiente devuelve true avanza al siguiente elemento en el diccionario. Si HaySiguiente devuelve false, tiene que entrar en "panic" con el mensaje a devolver "El iterador termino de iterar"
	Avanzar()
}
