package u6

/*
pag 29 - 6.6: -
(***) ¿Puede utilizarse un Heap para implementar el TDA cola (FIFO) ? ¿Y para implementar el TDA pila?
*/
/*

siendo un Heap de maximos, se puede implementar un TDA Cola o TDA Pila.
Ya que lo que hay que hacer es cambiar la funcion de comparacion.
Para el TDA Cola, es de forma FIFO, el primero que habiamos encolado, tiene que desencolarse.
El que llegó primero, el que esta alf rente, el que habiamos encolado primero en todo el heap tiene que irse.

Para el TDA Pila, es de forma LIFO, el último que habiamos encolado en el heap, tiene que desencolarse.
el que lelgó ultimo, el que encolamos último, ese tiene que irse.

Entonces, lo que vamos a hacer es crear un tipo de dato que me indique:
1 - el valor original que íria (T any)
2- el orden de llegada (int)

entonces para usar el Heap, siendo TDA Cola, vamos a hacer un Heap de Minimos. Siendo el que esta en la primer posicion el de orden de llegada = 0 (o 1 si no "existe" el orden de llegada 0 en la vida real)

y para usar el Heap simulando el TDA Pila, al reves. usamos el Heap de Máximos. Siendo el último en llegar el que esta en la pos[0], y el primero en desencolarse.


*/
import "tdas/cola_prioridad"

type elementoCola[T any] struct {
	dato  T
	orden int
}

type colaConHeap[T any] struct {
	heap     cola_prioridad.ColaPrioridad[elementoCola[T]]
	contador int
}

// funcion de comparación para Min-Heap (Cola)
func cmpMinHeap[T any](a, b elementoCola[T]) int {
	// Queremos que el que tenga MENOR orden (el más viejo) tenga MAYOR prioridad
	// Por lo tanto, si 'a' es más viejo que 'b' (a.orden < b.orden), 'a' tiene que ganar.
	return b.orden - a.orden
}

func CrearColaConHeap[T any]() *colaConHeap[T] {
	return &colaConHeap[T]{
		heap:     cola_prioridad.CrearHeap[elementoCola[T]](cmpMinHeap[T]),
		contador: 0,
	}
}

func (cola *colaConHeap[T]) Encolar(dato T) {
	// Envolvemos el dato crudo en tu struct "premium" con el orden actual
	nuevoElem := elementoCola[T]{
		dato:  dato,
		orden: cola.contador,
	}
	cola.heap.Encolar(nuevoElem)
	cola.contador++ // Avanzamos el reloj para el próximo
}

func (cola *colaConHeap[T]) Desencolar() T {
	// El heap nos devuelve el wrapper. Lo sacamos y extraemos el dato original.
	elem := cola.heap.Desencolar()
	return elem.dato
}

func (cola *colaConHeap[T]) EstaVacia() bool {
	return cola.contador == 0
}

func (cola *colaConHeap[T]) VerPrimero() T {
	primero := cola.heap.VerMax()
	return primero.dato
}
