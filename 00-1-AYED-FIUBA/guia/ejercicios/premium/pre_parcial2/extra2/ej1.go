package extra2

/*
ejercicio 1:
Un árbol binario se considera "Zurdo" si para absolutamente todos sus nodos se cumple que la altura de su subárbol izquierdo es mayor o igual a la altura de su subárbol derecho.
Implementar en Go una primitiva EsZurdo() bool para el árbol binario (AB) que determine si cumple esta propiedad.
Restricción: La complejidad de la primitiva DEBE ser O(N). Indicar y justificar la misma.

	type ab[T any] struct {
		izquierda *ab[T]
		derecha *ab[T]
		dato T
	}
*/
type ab[T any] struct {
	izquierda *ab[T]
	derecha   *ab[T]
	dato      T
}

func (arbol *ab[T]) EsZurdo() bool {
	esZurdo, _ := arbol.esZurdoAux()
	return esZurdo
}

func (arbol *ab[T]) esZurdoAux() (bool, int) {
	if arbol == nil {
		return true, 0 // Un árbol vacío es zurdo y su altura es 0
	}

	zurdoIzq, altIzq := arbol.izquierda.esZurdoAux()
	zurdoDer, altDer := arbol.derecha.esZurdoAux()

	// Es zurdo si sus dos hijos son zurdos, y además la altura izq >= altura der
	esZurdoActual := zurdoIzq && zurdoDer && (altIzq >= altDer)

	// La altura de este nodo es 1 + la máxima de sus hijos
	alturaActual := 1 + max(altIzq, altDer)

	return esZurdoActual, alturaActual
}

/*
Justificación de Complejidad:
(hace un recorrido POST-ORDER)
O(N) donde N es la cantidad de nodos del árbol.
Por Teorema Maestro: T(N) = 2T(N/2) + O(1) --> O(N).
Se recorre cada nodo exactamente una vez, haciendo operaciones O(1) en cada paso.

*/
