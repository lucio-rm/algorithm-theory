package final121225

/*
Enunciado ejercicio 1:

Explicar en detalle cómo implementar una estructura de pila enlazada como implementación del TDA Pila tal que asegure que todas las primitivas del TDA se ejecuten en tiempo constante.


*/
/*
PLANTEO:
No necesitás una lista DOBLEMENTE enlazada (con puntero 'anterior') ni un puntero al 'último'.
Una pila LIFO perfecta en O(1) se logra con una Lista SIMPLEMENTE Enlazada donde la cabeza (primero) opera como el TOPE de la pila.
- Para apilar: creás un nodo, su 'siguiente' apunta al tope actual, y él pasa a ser el nuevo tope.
- Para desapilar: guardás el dato del tope, y el nuevo tope pasa a ser tope.siguiente.
*/

type nodoPila[T any] struct {
	dato      T
	siguiente *nodoPila[T]
}

type PilaEnlazada[T any] struct {
	tope     *nodoPila[T]
	cantidad int
}

func (p *PilaEnlazada[T]) Apilar(elem T) {
	nuevoNodo := &nodoPila[T]{dato: elem, siguiente: p.tope}
	p.tope = nuevoNodo
	p.cantidad++
}

func (p *PilaEnlazada[T]) Desapilar() T {
	if p.EstaVacia() {
		panic("La pila esta vacia")
	}
	dato := p.tope.dato
	p.tope = p.tope.siguiente // Desenganchamos el tope
	p.cantidad--
	return dato
}

func (p *PilaEnlazada[T]) VerTope() T {
	if p.EstaVacia() {
		panic("La pila esta vacia")
	}
	return p.tope.dato
}

func (p *PilaEnlazada[T]) EstaVacia() bool {
	return p.cantidad == 0
}

/*
COMPLEJIDAD:
Temporal: O(1) para absolutamente todas las operaciones. Solo se reasignan un par de punteros sin importar el tamaño de la pila.
Espacial: O(1) por cada primitiva invocada.
*/
