package pre_parcial

/*
ELIMINAR REPETIDOS

Dada una Lista[T], implementar una función que devuelva una nueva Lista[T] con todos los elementos de la lista original que no estén repetidos, y en el mismo orden relativo a la lista original con un orden de complejidad de O(N).

Ejemplos:
[1, 2, 1, 3, 4, 2, 1, 5, 0, 5] → [3, 4, 0]
["a","b","a","q","a", "q"] → []

Justificar el orden de complejidad de la primitiva.
*/

/* rta:
func eliminarRepetidos[T comparable](lista tdas.Lista[T]) tdas.Lista[T] {
	contadores := tdas.CrearHash[T, int]()

	lista.Iterar(func(t T) bool { // O(n)
		if !contadores.Pertenece(t) {
			contadores.Guardar(t, 1)
		} else {
			contadores.Guardar(t, contadores.Obtener(t)+1)
		}
		return true
	})

	res := tdas.CrearListaEnlazada[T]()
	lista.Iterar(func(t T) bool {
		if contadores.Obtener(t) == 1 {
			res.InsertarUltimo(t)
		}
		return true
	})
	return res
}

// T(n) = O(n) + O(n) = 2 O(n) = O(n)

*/
