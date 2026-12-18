package pre_parcial

/*
MERGE PILAS

Dadas dos pilas de enteros positivos (con posibles valores repetidos) cuyos elementos fueron ingresados de menor a mayor.
se pide implementar una función func MergePilas(pila1, pila2 Pila[int]) []int que devuelva un slice ordenado de menor a mayor con todos los valores de ambas pilas sin repeticiones.
Detallar y justificar la complejidad del algoritmo considerando que el tamaño de las pilas es N y M respectivamente.
*/

/*
func apilarSiNoEstaEnTope(aux Pila[int], elem int) {
	if aux.EstaVacia() || aux.VerTope() != elem {
		aux.Apilar(elem)
	}
}

func MergePilas(pila1, pila2 Pila[int]) []int {
	aux := CrearPilaDinamica[int]()
	for !pila1.EstaVacia() && !pila2.EstaVacia() { // O(min(N, M))
		if pila1.VerTope() > pila2.VerTope() {
			apilarSiNoEstaEnTope(aux, pila1.Desapilar())
		} else {
			apilarSiNoEstaEnTope(aux, pila2.Desapilar())
		}
	}
	for !pila1.EstaVacia() { // O(N)
		apilarSiNoEstaEnTope(aux, pila1.Desapilar()) // O(1)
	}
	for !pila2.EstaVacia() {
		apilarSiNoEstaEnTope(aux, pila2.Desapilar())
	}
	res := make([]int, 0)
	for !aux.EstaVacia() {
		res = append(res, aux.Desapilar())
	}
	return res
}

// T(N, M) = O(min(N, M)) + O(N) + O(M) = O(N + M)
*/
