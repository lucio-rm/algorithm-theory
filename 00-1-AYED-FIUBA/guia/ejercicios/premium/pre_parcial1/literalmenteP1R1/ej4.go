package literalmenteP1R1

/*
Nuevamente, en el supermercado 'Lo de Diego', el gerente Hollander necesita ayuda para supervisar las filas de las cajas. Así como en el anterior examen necesitaba una primitiva para mover clientes al inicio de la fila, ahora necesita penalizar clientes molestos y moverlos al final de la misma. Implementar la 'primitiva' "Penalizar" para el TDA ColaEnlazada que, dado un dato, lo mueva desde su lugar (asumiento que a lo sumo aparecerá una vez) hasta el final de la Cola, para que pueda ser usada por Hollander para mover clientes.
Indicar y justificar la complejidad de la primitiva.
*/

type nodoCola[T any] struct {
	dato      T
	siguiente *nodoCola[T]
}

type ColaEnlazada[T any] struct {
	primero *nodoCola[T]
	ultimo  *nodoCola[T]
}

func (cola *ColaEnlazada[T]) Penalizar(dato T, cmp func(T, T) bool) {
	// Si la cola está vacía o tiene un solo elemento, no hay nada que reordenar
	if cola.primero == nil || cola.primero == cola.ultimo {
		return
	}

	actual := cola.primero
	var anterior *nodoCola[T] = nil
	var nodoEncontrado *nodoCola[T] = nil

	// 1. RECORRIDO PARA ENCONTRAR EL ELEMENTO MOLESTO
	for actual != nil {
		if cmp(actual.dato, dato) {
			nodoEncontrado = actual
			break
		}
		anterior = actual
		actual = actual.siguiente
	}

	// Si el dato no pertenecía a la cola, no hacemos nada
	if nodoEncontrado == nil {
		return
	}

	// Si el nodo ya se encontraba al final de la cola, no hace falta moverlo
	if nodoEncontrado == cola.ultimo {
		return
	}

	// 2. DESCONEXIÓN DEL NODO ENCONTRADO EN SU LUGAR ORIGINAL
	if nodoEncontrado == cola.primero {
		// Caso A: El elemento molesto era el primero de la fila
		cola.primero = cola.primero.siguiente
	} else {
		// Caso B: El elemento estaba metido en el medio de la fila (Hacemos el puente)
		anterior.siguiente = nodoEncontrado.siguiente
	}

	// 3. RECONEXIÓN AL FINAL DE LA COLA
	// El nodo que antes era el último ahora debe apuntar al nodo penalizado
	cola.ultimo.siguiente = nodoEncontrado
	// El nodo penalizado pasa a ser la nueva cola de la estructura (apunta a nil)
	nodoEncontrado.siguiente = nil
	// Actualizamos el puntero general de la cola al nuevo elemento final
	cola.ultimo = nodoEncontrado
}

/*
===============================================================================
                       JUSTIFICACIÓN DE LA COMPLEJIDAD TEMPORAL
===============================================================================
Definimos N como la cantidad total de clientes/elementos en la cola.

La complejidad temporal de la primitiva en el peor caso es O(N). El algoritmo
debe realizar un recorrido secuencial de búsqueda nodo por nodo partiendo desde
'cola.primero' hasta dar con el elemento objetivo. Si el cliente molesto está al
final o no existe, se iterará N veces. Una vez localizado el nodo, el proceso de
desconexión (modificar el puntero del anterior) y reconexión en la parte trasera
('cola.ultimo.siguiente = nodoEncontrado') toma tiempo estrictamente constante O(1),
ya que la cola cuenta con acceso directo a su último nodo y no necesita volver
a recorrer la estructura para añadir al final.
*/
