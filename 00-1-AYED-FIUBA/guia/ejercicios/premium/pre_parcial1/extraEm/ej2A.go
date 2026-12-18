package extraEm

/*

Dado un slice ordenado de n enteros y un valor x, determinar si x aparece más de n/2 veces.
O(logn)


*/

func DeterminoCantidadApariciones(arrOrdenado []int, x int) bool {
	tope := len(arrOrdenado)
	if tope == 0 {
		return true
	}

	cant := x / 2
	primeraAp := buscoPrimeraPosicion(arrOrdenado, x, 0, tope-1)

	if primeraAp == -1 { // si da -1, no aparece x en el arr
		return false
	}
	ultimaAp := buscoUltimaPosicion(arrOrdenado, x, 0, tope-1)

	cantidadAp := (primeraAp - ultimaAp) + 1

	return cant > cantidadAp

}

func buscoPrimeraPosicion(slice []int, k int, inicio int, fin int) int {
	if inicio > fin {
		return -1
	}

	medio := (inicio + fin) / 2

	if slice[medio] == k {
		// Encontramos K. Es el primero si es el índice 0,
		// o si el elemento anterior no es K.
		if medio == 0 || slice[medio-1] != k {
			return medio
		}
		// Si no es el primero, seguimos buscando en la mitad izquierda
		return buscoPrimeraPosicion(slice, k, inicio, medio-1)
	} else if slice[medio] > k {
		return buscoPrimeraPosicion(slice, k, inicio, medio-1)
	} else {
		return buscoPrimeraPosicion(slice, k, medio+1, fin)
	}
}

func buscoUltimaPosicion(slice []int, k int, inicio int, fin int) int {
	if inicio > fin {
		return -1
	}

	medio := (inicio + fin) / 2

	if slice[medio] == k {
		// Encontramos K. Es el último si es el último índice del slice,
		// o si el elemento siguiente no es K.
		if medio == len(slice)-1 || slice[medio+1] != k {
			return medio
		}
		// Si no es el último, seguimos buscando en la mitad derecha
		return buscoUltimaPosicion(slice, k, medio+1, fin)
	} else if slice[medio] > k {
		return buscoUltimaPosicion(slice, k, inicio, medio-1)
	} else {
		return buscoUltimaPosicion(slice, k, medio+1, fin)
	}
}
