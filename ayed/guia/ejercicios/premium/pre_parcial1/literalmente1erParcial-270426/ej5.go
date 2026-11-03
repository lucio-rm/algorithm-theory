package literalmente1erparcial270426

/*

Implementar una función que reciba un slice de enteros ordenado y un valor K y devuelva cuántas veces aparece ese valor en el mismo.
Indicar y justificar la complejidad del algoritmo implementado.

*/

func CuantasVApareces(slice []int, k int) int {
	if len(slice) == 0 {
		return 0
	}

	primeraPos := buscarPrimeraPosicion(slice, k, 0, len(slice)-1)

	// Si no encontró el elemento (devuelve -1), aparece 0 veces
	if primeraPos == -1 {
		return 0
	}

	ultimaPos := buscarUltimaPosicion(slice, k, 0, len(slice)-1)

	return (ultimaPos - primeraPos) + 1
}

func buscarPrimeraPosicion(slice []int, k int, inicio int, fin int) int {
	if inicio > fin {
		return -1 // No se encontró
	}

	medio := (inicio + fin) / 2

	if slice[medio] == k {
		// Encontramos K. Es el primero si es el índice 0,
		// o si el elemento anterior no es K.
		if medio == 0 || slice[medio-1] != k {
			return medio
		}
		// Si no es el primero, seguimos buscando en la mitad izquierda
		return buscarPrimeraPosicion(slice, k, inicio, medio-1)
	} else if slice[medio] > k {
		return buscarPrimeraPosicion(slice, k, inicio, medio-1)
	} else {
		return buscarPrimeraPosicion(slice, k, medio+1, fin)
	}
}

func buscarUltimaPosicion(slice []int, k int, inicio int, fin int) int {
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
		return buscarUltimaPosicion(slice, k, medio+1, fin)
	} else if slice[medio] > k {
		return buscarUltimaPosicion(slice, k, inicio, medio-1)
	} else {
		return buscarUltimaPosicion(slice, k, medio+1, fin)
	}
}

/*
Algoritmo utilizado: El algoritmo se basa en dos ejecuciones independientes de una Búsqueda Binaria modificada sobre el arreglo ordenado original. La primera busca el índice de la primera aparición del elemento y la segunda busca el índice de la última aparición.

Análisis por Teorema Maestro: Cada una de las funciones auxiliares recursivas es una variante de Búsqueda Binaria. En cada llamado recursivo, el problema se divide a la mitad (se analiza o la mitad izquierda o la mitad derecha), y se realizan comparaciones básicas (operaciones O(1)).
La ecuación de recurrencia para cada búsqueda es:
T(N)=A⋅T(N/B)+O(N^C)
A=1 (sólo se realiza una llamada recursiva, nos quedamos con una mitad).
B=2 (el arreglo se divide en 2 partes en cada paso).
C=0 (el costo de calcular el medio y comparar es O(1)).

Aplicando el Teorema Maestro:
logB(A)=log2(1)=0. Como logB(A)==C (0==0), el costo de cada búsqueda es O(NClogN)→O(N0logN)→O(logN).

Complejidad Temporal Final: Como realizamos dos búsquedas secuenciales (una después de la otra, no anidadas), el tiempo total es O(logN)+O(logN)=O(2logN), que por notación Big-O resulta en O(logN).
*/
