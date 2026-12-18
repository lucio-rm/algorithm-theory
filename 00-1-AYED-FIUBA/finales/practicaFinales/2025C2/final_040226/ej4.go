package final040226

/*
Enunciado ejercicio 4:

Implementar una primitiva para el árbol binario esABB(comparacion func(T, T) int) bool que determine si el mismo cumple propiedad de ABB dada la función de comparación pasada por parámetro.
Indicar y justificar la complejidad del algoritmo implementado.
La estructura del árbol es:
type Arbol[T any] struct {
	izq *Arbol[T]
	der *Arbol[T]
	dato T
}

*/

/*
PLANTEO:
Para validar un ABB genérico [T any], NO podemos usar "nil" directamente con el dato T porque no compila en Go. Debemos usar punteros *T para representar los límites que aún no existen (infinito negativo o positivo).
Al ir hacia el hijo izquierdo, el nuevo límite MÁXIMO es el dato del padre actual.
Al ir hacia el hijo derecho, el nuevo límite MÍNIMO es el dato del padre actual.
La función de comparación devuelve un int (como dicta la convención de la cátedra, <0 si es menor, 0 si es igual, >0 si es mayor). Tu enunciado decía `func(T, T) int`, pero en tu código pusiste `bool`. Voy a respetar la firma correcta con `int`.
*/

type arbol[T any] struct {
	izq  *arbol[T]
	der  *arbol[T]
	dato T
}

func (a *arbol[T]) esABB(cmp func(T, T) int) bool {
	return buscoPropiedadRec(a, cmp, nil, nil)
}

func buscoPropiedadRec[T any](nodo *arbol[T], cmp func(T, T) int, min *T, max *T) bool {
	if nodo == nil {
		return true
	}

	// Verificamos límite inferior: nodo.dato DEBE SER mayor estricto que min
	// cmp(nodo.dato, *min) <= 0 significa que rompió la regla (es menor o igual al mínimo permitido)
	if min != nil && cmp(nodo.dato, *min) <= 0 {
		return false
	}

	// Verificamos límite superior: nodo.dato DEBE SER menor estricto que max
	// cmp(nodo.dato, *max) >= 0 significa que rompió la regla (es mayor o igual al máximo permitido)
	if max != nil && cmp(nodo.dato, *max) >= 0 {
		return false
	}

	// Al ir por la izquierda, el máximo permitido ahora es nodo.dato
	// Al ir por la derecha, el mínimo permitido ahora es nodo.dato
	return buscoPropiedadRec(nodo.izq, cmp, min, &nodo.dato) &&
		buscoPropiedadRec(nodo.der, cmp, &nodo.dato, max)
}

/*
COMPLEJIDAD:
Temporal: O(N), siendo N la cantidad de nodos. En el peor caso (es un ABB válido), visitamos cada nodo exactamente una vez. Las validaciones internas toman tiempo constante O(1). Por Teorema Maestro: T(N) = 2T(N/2) + O(1) -> O(N).
Espacial: O(H), donde H es la altura del árbol, por el espacio utilizado en la pila de llamadas del sistema operativo durante la recursión. En el peor caso H=N, en el mejor H=log(N).
*/
