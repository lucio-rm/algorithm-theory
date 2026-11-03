package cola_prioridad

const (
	TAM_INICIAL      = 10
	FACTOR_REDIM     = 2
	FACTOR_CARGA_MIN = 4
)

type heap[T any] struct {
	datos    []T
	cantidad int
	cmp      func(T, T) int
}

// func. aux
func upheap[T any](arreglo []T, pos int, cmp func(T, T) int) {
	if pos == 0 {
		return
	}

	padre := (pos - 1) / 2
	if cmp(arreglo[pos], arreglo[padre]) > 0 {
		// si da mayor a 0, el hijo es mayor que el padre.

		arreglo[pos], arreglo[padre] = arreglo[padre], arreglo[pos]
		//swap, elem. en la pos padre, volvemos a llamar ahsta que llegue a la raiz
		upheap(arreglo, padre, cmp)
	}
}

func downheap[T any](arreglo []T, cant int, pos int, cmp func(T, T) int) {
	padre := pos
	hijoIzq := 2*padre + 1
	hijoDer := 2*padre + 2

	max := padre

	if hijoIzq < cant && cmp(arreglo[hijoIzq], arreglo[max]) > 0 {
		//nos fijamos si el h_izq existe y si su valor es mayor que el de "max" (que seria por ahora el padre), actualizamos max
		max = hijoIzq
	}

	if hijoDer < cant && cmp(arreglo[hijoDer], arreglo[max]) > 0 {
		max = hijoDer
	}

	if max != padre {
		// si el padre cambio, la regla del heap (en maximo) esta rota
		arreglo[padre], arreglo[max] = arreglo[max], arreglo[padre]

		downheap(arreglo, cant, max, cmp)
	}

}

func heapify[T any](arreglo []T, cmp func(T, T) int) {
	cant := len(arreglo)
	for i := cant/2 - 1; i >= 0; i-- {
		downheap(arreglo, cant, i, cmp)
	}
}

// primitivas y heapsort
func CrearHeap[T any](funcionCmp func(T, T) int) ColaPrioridad[T] {
	return &heap[T]{
		datos: make([]T, TAM_INICIAL),
		cmp:   funcionCmp,
	}
}

func CrearHeapArr[T any](arreglo []T, funcionCmp func(T, T) int) ColaPrioridad[T] {
	//heapify

	cant := len(arreglo)
	capacidad := cant
	if capacidad < TAM_INICIAL {
		capacidad = TAM_INICIAL
	}

	nuevosDatos := make([]T, capacidad)
	copy(nuevosDatos, arreglo)
	//no modificamos el arr. original

	heapify(nuevosDatos[:cant], funcionCmp)
	return &heap[T]{
		datos:    nuevosDatos,
		cantidad: cant,
		cmp:      funcionCmp,
	}

}

func HeapSort[T any](elementos []T, funcionCmp func(T, T) int) {
	//in place
	heapify(elementos, funcionCmp)
	cant := len(elementos)

	for i := cant - 1; i > 0; i-- {
		elementos[0], elementos[i] = elementos[i], elementos[0]
		downheap(elementos, i, 0, funcionCmp)
		// le pasamos "i" como cantidad para que el downheap ignore los elementos que ya fuimos dejando al final del arreglo, para el downheap el arreglo se va a chicando en cada ciclo
	}
}

// primitivas de la cola de prioridad
func (cola *heap[T]) EstaVacia() bool {
	return cola.cantidad == 0
}

func (cola *heap[T]) Cantidad() int {
	return cola.cantidad
}

func (cola *heap[T]) VerMax() T {
	if cola.EstaVacia() {
		panic("La cola esta vacia")
	}
	return cola.datos[0]
}

func (cola *heap[T]) Encolar(elem T) {
	if cola.cantidad == len(cola.datos) {
		cola.redimensionar(len(cola.datos) * FACTOR_REDIM)
		// redimensiono el doble
	}

	cola.datos[cola.cantidad] = elem
	// arbol izquierdista

	upheap(cola.datos, cola.cantidad, cola.cmp) // para que se ubique

	cola.cantidad++
}

func (cola *heap[T]) Desencolar() T {
	if cola.EstaVacia() {
		panic("La cola esta vacia")
	}

	max := cola.datos[0]
	cola.cantidad--

	// el ultimo elemento valido esta en
	cola.datos[0] = cola.datos[cola.cantidad]
	if cola.cantidad > 0 {
		downheap(cola.datos, cola.cantidad, 0, cola.cmp)
	}

	if cola.cantidad > 0 && cola.cantidad*FACTOR_CARGA_MIN <= len(cola.datos) && len(cola.datos)/FACTOR_REDIM >= TAM_INICIAL {
		//si la tabla queda un 75% vacia, reduzco a la mitad. siempre y cuando no achico mas que la capacidad base (TAM_INICIAL)
		cola.redimensionar(len(cola.datos) / FACTOR_REDIM)
	}

	return max
}

func (cola *heap[T]) redimensionar(nuevaCapacidad int) {
	nuevoArreglo := make([]T, nuevaCapacidad)
	copy(nuevoArreglo, cola.datos)
	cola.datos = nuevoArreglo
}
