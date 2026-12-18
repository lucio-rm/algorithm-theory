package extra2

/*
Ejercicio 1

Implementar una primitiva Dividir() (Cola[T], Cola[T]) que devuelva dos colas: una con los elementos de las posiciones pares, y otra con los elementos de las posiciones impares (el primero de la cola puede considerarse como elemento en la posición 0)
. La cola original debe quedar en el mismo estado inicial
. Indicar y justificar la complejidad de la primitiva
*/
type nodoCola[T any] struct {
	dato      T
	siguiente *nodoCola[T]
}

type Cola[T any] struct {
	primero *nodoCola[T]
	ultimo  *nodoCola[T]
}

// Método auxiliar para encolar de forma primitiva en nuestra propia estructura
func (cola *Cola[T]) encolarPrimitivo(dato T) {
	nuevo := &nodoCola[T]{dato: dato, siguiente: nil}
	if cola.primero == nil {
		cola.primero = nuevo
	} else {
		cola.ultimo.siguiente = nuevo
	}
	cola.ultimo = nuevo
}

func (cola *Cola[T]) Dividir() (Cola[T], Cola[T]) {
	// Inicializamos las dos colas con nuestra propia estructura del paquete
	var colaPares Cola[T]
	var colaImpares Cola[T]

	if cola.primero == nil {
		return colaPares, colaImpares
	}

	actual := cola.primero
	esPar := true // Usamos una bandera para alternar posiciones (0 = par, 1 = impar)

	// Recorremos la cola original nodo por nodo de forma segura
	for actual != nil {
		if esPar {
			colaPares.encolarPrimitivo(actual.dato)
		} else {
			colaImpares.encolarPrimitivo(actual.dato)
		}

		// Avanzamos de a uno solo por seguridad (evita nil pointer dereference)
		actual = actual.siguiente
		esPar = !esPar // Alternamos el estado de la bandera
	}

	return colaPares, colaImpares
}

/*
===============================================================================
                       RESPUESTA TEÓRICA DEL EXAMEN
===============================================================================

JUSTIFICACIÓN DE LA COMPLEJIDAD

1. Complejidad Temporal: Es O(N), siendo N la cantidad de elementos de la cola
   original. El algoritmo realiza un único recorrido lineal a través de los nodos
   desde 'cola.primero' hasta 'cola.ultimo'. En cada iteración se realiza una
   operación de inserción en tiempo constante O(1) mediante el método auxiliar
   'encolarPrimitivo' (ya que la estructura cuenta con puntero al 'ultimo' y no
   necesita recorrer la cola para insertar). El estado de la cola original se
   mantiene intacto debido a que solo se leen sus datos sin modificar ningún
   puntero interno de sus nodos.

2. Complejidad Espacial: Es O(N). El algoritmo crea N nodos nuevos repartidos
   entre las dos colas de salida (N/2 nodos en cada una aproximadamente) para
   almacenar las copias de los datos. El espacio utilizado escala de manera
   perfectamente lineal con respecto al tamaño de la cola original.
*/
