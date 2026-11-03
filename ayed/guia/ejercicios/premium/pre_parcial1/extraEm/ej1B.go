package extraEm

/*

Implementar un TDACola usando únicamente dos Pilas internas.
Justificar complejidad amortizada

*/
// Resolucion:

/*
FIFO:
First in First out.

Como mantengo eso usando dos pilas?
una con los que van llegando
una con el fifo

*/
import TDAPila "tdas/pila"

type colaPilas[T any] struct {
	entrada TDAPila.Pila[T]
	salida  TDAPila.Pila[T]
}

func CrearColaPilas[T any]() *colaPilas[T] {
	return &colaPilas[T]{
		entrada: TDAPila.CrearPilaDinamica[T](),
		salida:  TDAPila.CrearPilaDinamica[T](),
	}
}

func (cola *colaPilas[T]) EstaVacia() bool {
	return cola.entrada.EstaVacia() && cola.salida.EstaVacia()
}

func (cola *colaPilas[T]) Encolar(valor T) {
	cola.entrada.Apilar(valor)
}

func (cola *colaPilas[T]) traspasarElementos() {
	// Si la pila de salida está vacía, volcamos todo lo de la entrada para invertir el orden
	if cola.salida.EstaVacia() {
		for !cola.entrada.EstaVacia() {
			elemento := cola.entrada.Desapilar()
			cola.salida.Apilar(elemento)
		}
	}
}

func (cola *colaPilas[T]) VerPrimero() T {
	if cola.EstaVacia() {
		panic("La cola esta vacia")
	}
	// Aseguramos que los elementos migren a la pila de salida si corresponde
	cola.traspasarElementos()

	// Miramos el tope de la salida (que representa el frente de la cola) sin removerlo
	return cola.salida.VerTope()
}

func (cola *colaPilas[T]) Desencolar() T {
	if cola.EstaVacia() {
		panic("La cola esta vacia")
	}
	// Aseguramos que los elementos migren a la pila de salida si corresponde
	cola.traspasarElementos()

	// Removemos y devolvemos el frente legítimo de la cola
	return cola.salida.Desapilar()
}

/*
===============================================================================
               JUSTIFICACIÓN DE LA COMPLEJIDAD AMORTIZADA
===============================================================================

Definimos N como la cantidad de elementos operados en la cola.

1. Operación Encolar: Su complejidad es estrictamente O(1) en el peor caso, ya
   que se limita a realizar un único '.Apilar()' en la pila de entrada.

2. Operaciones Desencolar / VerPrimero:
   - En el peor de los casos (cuando la pila de salida está vacía y hay N elementos
     esperando en la entrada), el método auxiliar 'traspasarElementos' debe vaciar
     la pila de entrada para cargar la de salida, realizando N desapilados y N
     apilados, lo que cuesta un tiempo lineal O(N).
   - Sin embargo, cada elemento que entra a la cola realiza este viaje de traspaso
     exactamente UNA SOLA VEZ en toda su vida útil dentro de la estructura.
   - Una vez que los elementos se encuentran en la pila de salida, los siguientes
     N-1 llamados a 'Desencolar()' se resolverán de manera inmediata haciendo un
     único '.Desapilar()' de costo constante O(1).

Conclusión de la Complejidad Amortizada:
Si distribuimos (amortizamos) el costo del peor caso O(N) entre las N operaciones
legítimas que se benefician de dicho movimiento, el costo promedio por operación
es una constante. Por lo tanto, la complejidad temporal amortizada de Desencolar
y VerPrimero es de orden constante: **O(1)**.
*/
