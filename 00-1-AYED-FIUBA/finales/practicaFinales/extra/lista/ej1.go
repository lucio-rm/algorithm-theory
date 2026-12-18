package lista

/*

Implementar para la lista enlazada (usando nodoLista con puntero al siguiente) la primitiva Invertir().
Ésta debe invertir internamente los punteros de la lista de tal manera que el que era el último elemento pase a ser el primero, y el que era el primero pase a ser el último.
Aclaración: La operación se debe realizar in-place (no se puede usar un arreglo, slice o TDA Pila/Cola auxiliar).

*/

type nodoLista[T any] struct {
	dato      T
	siguiente *nodoLista[T]
}
type lista[T any] struct {
	primero *nodoLista[T]
	ultimo  *nodoLista[T]
	largo   int
}

/*
PLANTEO:
Para invertir una lista enlazada in-place, necesitamos 3 punteros:
'anterior' (empieza en nil), 'actual' (empieza en el primero) y 'siguiente' (para no perder el resto de la lista al romper el enlace).
Simplemente avanzamos nodo por nodo haciendo que el 'actual' apunte hacia atrás (al 'anterior').
Por último, actualizamos los punteros de la estructura TDA (el que era el primero pasa a ser el último y viceversa).
*/
func (lista *lista[T]) Invertir() {
	if lista.largo <= 1 {
		return // Si está vacía o tiene 1 elemento, no hay nada que invertir
	}

	var anterior *nodoLista[T] = nil
	actual := lista.primero

	// Actualizamos el puntero al último (el viejo primero será el nuevo último)
	lista.ultimo = lista.primero

	// Bucle mágico de 3 punteros
	for actual != nil {
		siguiente := actual.siguiente // 1. Salvamos el resto de la lista
		actual.siguiente = anterior   // 2. Invertimos la flecha hacia atrás

		anterior = actual  // 3. Avanzamos el 'anterior'
		actual = siguiente // 4. Avanzamos el 'actual'
	}

	// Al salir del bucle, 'actual' es nil, y 'anterior' quedó posicionado en el último nodo real.
	lista.primero = anterior
}

/*
COMPLEJIDAD:
Temporal: O(n), siendo n la cantidad de nodos. Recorremos la lista exactamente una vez en el ciclo while.
Espacial: O(1). No usamos arreglos ni TDAs auxiliares, solo 3 variables de tipo puntero.
*/
