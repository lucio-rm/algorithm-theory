package extra4

/*
Enunciado Ejercicio 4 (TDA Lista Enlazada - Intercalado in-place):
Implementar la primitiva `Intercalar(otra *ListaEnlazada[T])` para el TDA ListaEnlazada.
Esta primitiva debe modificar la lista actual de forma tal que intercale uno a uno sus nodos
con los de la lista 'otra'. La lista 'otra' debe quedar vacía al finalizar.
Ejemplo: Si la actual es A->B->C y otra es 1->2->3, la actual debe quedar A->1->B->2->C->3.
Si una es más larga que la otra, los nodos sobrantes se agregan al final.
Restricción: O(n) temporal, y O(1) espacial extra. NO se pueden instanciar nuevos nodos,
solo se deben reconectar los punteros existentes.
*/

type nodoLista[T any] struct {
	dato      T
	siguiente *nodoLista[T]
}

type ListaEnlazada[T any] struct {
	primero *nodoLista[T]
	ultimo  *nodoLista[T]
	largo   int
}

func (lista *ListaEnlazada[T]) Intercalar(otra *ListaEnlazada[T]) {
	// Caso base 1: Si la otra lista está vacía, no hay nada que intercalar
	if otra.primero == nil {
		return
	}

	// Caso base 2: Si la lista actual está vacía, simplemente adoptamos toda la otra lista
	if lista.primero == nil {
		lista.primero = otra.primero
		lista.ultimo = otra.ultimo
		lista.largo = otra.largo

		// Vaciamos la lista 'otra' según exige el enunciado
		otra.primero = nil
		otra.ultimo = nil
		otra.largo = 0
		return
	}

	// Inicializamos los punteros de recorrido
	act1 := lista.primero
	act2 := otra.primero

	// El bucle corre mientras tengamos elementos en ambas listas para intercalar
	for act1 != nil && act2 != nil {
		// RESPALDO CRUCIAL: Guardamos el futuro de ambas listas antes de romper los enlaces
		sig1 := act1.siguiente
		sig2 := act2.siguiente

		// Si act1.siguiente es nil, significa que act1 es el último de la lista actual.
		// En ese caso, la intercalación directa se frena y el bloque de abajo conectará el resto.
		if sig1 == nil {
			break
		}

		// HACEMOS EL COSIDO DE PUNTEROS
		act1.siguiente = act2 // El nodo de la lista 1 apunta al nodo de la lista 2
		act2.siguiente = sig1 // El nodo de la lista 2 apunta al que seguía en la lista 1

		// Avanzamos los punteros al futuro que habíamos respaldado
		act1 = sig1
		act2 = sig2
	}

	// =========================================================================
	//   MANEJO DE SOBRANTES (Si una lista era más larga que la otra)
	// =========================================================================

	// Caso A: La lista 'otra' era más larga o quedaron elementos colgados de ella.
	// Enganchamos el resto de 'otra' al final del nodo actual donde se frenó el bucle.
	if act2 != nil {
		act1.siguiente = act2
		lista.ultimo = otra.ultimo // El nuevo último de la lista actual es el último de 'otra'
	}

	// Caso B: Si la lista actual era más larga, 'act1.siguiente' ya está conectado
	// a su propio resto de nodos en el bucle, por lo que el 'lista.ultimo' original se mantiene.

	// Actualizamos el estado general de las estructuras
	lista.largo += otra.largo

	// Dejamos la lista 'otra' completamente vacía y limpia
	otra.primero = nil
	otra.ultimo = nil
	otra.largo = 0
}

/*
===============================================================================
                       JUSTIFICACIÓN DE LA COMPLEJIDAD
===============================================================================

Definimos N como el largo de la lista actual y M como el largo de la lista 'otra'.

1. COMPLEJIDAD TEMPORAL: Es O(N + M) -> lineal respecto al tamaño total.
   - El bucle 'for' recorre los nodos de manera secuencial realizando avances
     de punteros de a un paso por iteración.
   - El ciclo se detiene exactamente cuando se agotan los nodos de la lista más
     corta. Conectar los nodos sobrantes de la lista más larga se resuelve en
     tiempo constante O(1) mediante una única asignación directa de punteros
     ('act1.siguiente = act2').
   - Al realizar operaciones puramente constantes O(1) dentro de cada paso del
     recorrido, la complejidad escala de forma lineal con respecto a la cantidad
     total de elementos involucrados.

2. COMPLEJIDAD ESPACIAL: Es O(1) (Constante estricto).
   - El enunciado prohíbe explícitamente instanciar nuevos nodos o duplicar datos
     en memoria auxiliar.
   - El algoritmo cumple con la condición de ser "In-Place" debido a que altera
     únicamente la topología de la red de nodos existente mediante la reasignación
     de enlaces.
   - Solo se utilizan 4 variables temporales de punteros ('act1', 'act2', 'sig1',
     'sig2') para gestionar el recorrido, por lo que el consumo de memoria extra
     no escala en absoluto con el tamaño de las listas de entrada.
*/
