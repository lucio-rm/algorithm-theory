package literalmente1erparcial270426

/*
Debido a la alta demanda de figuritas por el inminente inicio del Mundial, el supermercado Lo de Diego está más concurrido que nunca. Para evitar el caos, Diego designó al gerente Hollander para supervisar las filas de las cajas. Él puede decidir mover un cliente al inicio de la fila si tiene pocos items.

Implementar la primitiva Colarse para el TDA ColaEnlazada que, dado un dato, lo mueva al desde su lugar (asumir que hay una aparición de cada dato) hasta el inicio de la Cola, para que pueda ser usada por Hollander para mover clientes.

Indicar y Justificar la complejidad de la primitiva.

Importante: dado que la Cola maneja elementos genéricos any para comparar elementos, se puede usar la función reflect.DeepEqual(a, b) que devuelve true si 'a' y 'b' son iguales, false si no lo son.
*/
import (
	"reflect"
)

type nodoCola[T any] struct {
	dato      T
	siguiente *nodoCola[T]
}
type colaEnlazada[T any] struct {
	primero *nodoCola[T]
	ultimo  *nodoCola[T]
}

func (cola *colaEnlazada[T]) Colarse(dato T) {
	// Si la cola está vacía o el dato ya es el primero, no hacemos nada
	if cola.primero == nil || reflect.DeepEqual(cola.primero.dato, dato) {
		return
	}

	// Buscamos el nodo ANTERIOR al que queremos mover
	var actual = cola.primero
	for actual.siguiente != nil && !reflect.DeepEqual(actual.siguiente.dato, dato) {
		actual = actual.siguiente
	}

	// Si salimos del for y actual.siguiente es nil, el dato no estaba en la cola
	if actual.siguiente == nil {
		return
	}

	// El nodo que queremos colar es el siguiente al actual
	nodoAColar := actual.siguiente

	// 1. Desenlazamos el nodo de su posición actual
	actual.siguiente = nodoAColar.siguiente

	// 2. Si el nodo que sacamos era el ÚLTIMO, debemos actualizar cola.ultimo
	//    Ahora el último pasa a ser el 'actual'
	if nodoAColar == cola.ultimo {
		cola.ultimo = actual
	}

	// 3. Movemos el nodo al principio
	nodoAColar.siguiente = cola.primero
	cola.primero = nodoAColar
}

// O(n) en el peor caso, recorres toda la cola. complejidad espacial = O(1), solo variables.
