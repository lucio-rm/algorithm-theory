package literalmente1erparcial270426

/*
La NASA está preparando el lanzamiento de Artemis III y necesita de nuestra ayuda para que el sistema no sufra desperfectos. El satélite utilizará una implementación de ListaEnlazada con esta estructura interna:

	type listaEnlazada[T any] struct {
		primero *nodoLista[T]
	}

	type nodoLista[T any] struct {
		dato T
		siguiente *nodoLista[T]
	}

Debido a la ingerencia de rayos cósmicos, la integridad de esta estructura enlazada puede verse afectada. Estos rayos pueden generar que el siguiente de cada NodoLista se vea afectado y en vez de apuntar al nodo siguiente que le corresponde, apuntar a otro anterior, generando ciclos.

Se pide implementar una primitiva que detecte si la lista tiene un ciclo. la función debe tener una complejidad temporal de O(n) (siendo n la cantidad de elementos de la lista) y espacial de O(1).

Pista: pensar en el ejercicio (y resolución) para obtener el K-último de una lista sin tener largo, en una única iteración.
*/
type listaEnlazada[T any] struct {
	primero *nodoLista[T]
}

type nodoLista[T any] struct {
	dato      T
	siguiente *nodoLista[T]
}

func (lista *listaEnlazada[T]) TieneCiclo() bool {
	lento := lista.primero
	rapido := lista.primero

	// Verificamos rapido y el que le sigue para evitar el panic
	for rapido != nil && rapido.siguiente != nil {
		lento = lento.siguiente             // Avanza 1 paso
		rapido = rapido.siguiente.siguiente // Avanza 2 pasos

		// Si se encuentran, hay un ciclo infinito
		if lento == rapido {
			return true
		}
	}

	// Si el rápido llegó al final (nil), la lista es finita
	return false
}
