package pila

/* Definición del struct pila proporcionado por la cátedra. */

type pilaDinamica[T any] struct {
	datos    []T
	cantidad int
}

const (
	CAPACIDAD_INICIAL   = 10
	FACTOR_CRECIMIENTO  = 2
	FACTOR_REDUCCION    = 2
	PRINCIPIO_REDUCCION = 4 // este es porque el 25% es igual a (capacidad / 4)
)

// pre condiciones: -
// post condiciones: devuelve una pila vacia para ser usada, con su capacidad en memoria reservada.
func CrearPilaDinamica[T any]() Pila[T] {

	pila := new(pilaDinamica[T])
	pila.datos = make([]T, CAPACIDAD_INICIAL)
	pila.cantidad = 0

	return pila
}

// pre condiciones: la pila tiene que estar creada.
// post condiciones: el arreglo interno de la pila cambia a la nueva capacidad
func (p *pilaDinamica[T]) redimensionar(nueva_cap int) {
	nuevo_arr := make([]T, nueva_cap)

	//uso copy en vez del for
	copy(nuevo_arr, p.datos)

	p.datos = nuevo_arr
}

// pre condiciones: la pila tuvo que haber sido creada.
// post condiciones: devuelve True si la cantidad de elementos es 0, false sino.
func (p *pilaDinamica[T]) EstaVacia() bool {
	return p.cantidad == 0
}

// pre condiciones: la pila tuvo que haber sido creada y NO tiene que estar vacía
// post condiciones: devuelve el valor del elemento que se encuentra en la 'cima' (tope) de la pila. la pila no se modifica
func (p *pilaDinamica[T]) VerTope() T {
	if p.EstaVacia() {
		panic("La pila esta vacia")
	}
	return p.datos[p.cantidad-1]
}

// pre condiciones: la pila debe haber sido creada
// post condiciones: el nuevo elemento se encuentra en el tope de la pila. la cantidad total de elementos aumenta en 1.
func (p *pilaDinamica[T]) Apilar(nuevo_d T) {
	// si me quedo sin espacio, duplico la capacidad (redimensiono)
	if len(p.datos) == p.cantidad {
		p.redimensionar(len(p.datos) * FACTOR_CRECIMIENTO)
	}
	p.datos[p.cantidad] = nuevo_d
	p.cantidad++
}

// pre condiciones: la pila debe haber sido creada y no tiene que estar vacía
// post condiciones: se elimina el elemento del tope de la pila y se devuelve su valor. la cant. de elementos disminuye en 1.
func (p *pilaDinamica[T]) Desapilar() T {
	if p.EstaVacia() {
		panic("La pila esta vacia")
	}

	p.cantidad--
	elem_devuelto := p.datos[p.cantidad]

	if (p.cantidad*PRINCIPIO_REDUCCION) <= len(p.datos) && len(p.datos) > CAPACIDAD_INICIAL {

		nueva_cap := len(p.datos) / FACTOR_REDUCCION

		//solo por si la division me da un numero menor a 10:
		if nueva_cap < CAPACIDAD_INICIAL {
			nueva_cap = CAPACIDAD_INICIAL
		}

		p.redimensionar(nueva_cap)
	}

	return elem_devuelto
}
