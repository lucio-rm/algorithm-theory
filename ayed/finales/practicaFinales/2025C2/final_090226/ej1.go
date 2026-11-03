package final_090226

/*
Enunciado ejercicio 1:


Implementar una funcion que reciba dos diccionarios y devuelva 'true' si ambos diccionarios son iguales, o 'false' en caso contrario.
Los diccionarios son iguales en caso que tanto las claves que contienen sean las mismas, como los valores asociadas a ellas.
Se recibe una funcion de comparacion para los valores. Indicar y justificar la complejidad de la funcion implementada.

*/
/*
Planteo:
Acá cometiste un ERROR CONCEPTUAL GRAVÍSIMO de esos que restan muchísimos puntos. Hiciste avanzar iter1 y iter2 al mismo tiempo. ¡Los Hash no garantizan orden! Si el Dicc1 tiene {"A": 1, "B": 2} y el Dicc2 tiene {"B": 2, "A": 1}, al iterarlos a la vez el Iter1 te puede dar "A" y el Iter2 te puede dar "B", tu código fallaría miserablemente diciendo que no son iguales cuando sí lo son.
La forma correcta: Iterás SOLAMENTE el primer diccionario, obtenés su clave/valor, y te fijas si esa clave EXISTE en el segundo y si el valor en el segundo diccionario es igual usando la función f.
*/
import TDADiccionario "tdas/diccionario"

func DiccIguales[K comparable, V any](primer, segundo TDADiccionario.Diccionario[K, V], f func(V, V) bool) bool {
	// Si no tienen la misma cantidad, es imposible que sean iguales
	if primer.Cantidad() != segundo.Cantidad() {
		return false
	}

	iter := primer.Iterador()

	for iter.HayAlgoMas() {
		clave, valorPrimer := iter.VerActual()

		// Verificamos si la clave existe en el segundo dicc
		if !segundo.Pertenece(clave) {
			return false
		}

		// Si existe, obtenemos el valor y comparamos
		valorSegundo := segundo.Obtener(clave)
		if !f(valorPrimer, valorSegundo) {
			return false
		}

		iter.Avanzar()
	}

	return true
}

/*
Complejidad:
Temporal: O(n), siendo n la cantidad de elementos. Recorremos el primer diccionario en O(n). Dentro del bucle hacemos Pertenece y Obtener en el segundo diccionario, los cuales en un Hash toman un tiempo promedio de O(1). Por lo tanto, n iteraciones * O(1) = O(n).
Espacial: O(1) (si el iterador ocupa memoria constante).
*/
