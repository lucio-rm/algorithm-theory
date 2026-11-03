package final_090226

/*
Enunciado ejercicio 2:

Se tiene un arreglo de enteros de tamaño conocido 'n', inicialmente ordenado de menor a mayor y sin elementos repetidos.
Al mismo se le aplica un corrimiento de una cierta cantidad 'k' de elementos.
Esto es, todos los elementos que estan a partir del índice 'k' se los correrá hacia la izquierda 'k' posiciones.
Los elementos entre las posiciones 0 y k-1, estarán ahora al final del arreglo (cada sub-segmento mantendrá el orden original de los elementos).
Por ejemplo = [0, 1, 3, 5, 7, 8, 9] luego de correrlo con k = 3 resulta en v = [5, 7, 8, 9, 0, 1, 3]

Implementar en Go una función que devuelva el *valor de* k (1 <= k <= n-1) para un arreglo ya corrido en dicha cantidad k desconocida, utilizando un algoritmo de complejidad O(logn)

La firma d ela función es: func buscarK(v int[], ini int, fin int) int, y será llamada inicialmente con : buscarK(v, 0, n-1).
Justificar la complejidad del algoritmo propuesto.
*/
/*
Planteo:
Estuviste RE cerca, la lógica es Búsqueda Binaria porque es un arreglo ordenado y piden O(log n).
Pero te liaste con los índices y qué retornar. La cantidad de corrimientos K en un arreglo corrido a la izquierda se calcula como: (Largo - IndiceDelMinimo) % Largo.
Por ejemplo: Si [0, 1, 3, 5, 7, 8, 9] se corre K=3 a la izquierda, queda [5, 7, 8, 9, 0, 1, 3]. El mínimo (0) está en la posición 4. El largo es 7. Entonces K = 7 - 4 = 3.
Por ende, la misión no es buscar "K" mágicamente, es buscar el índice del elemento más chico.
¿Cómo se busca en O(log N)? Si el medio es menor al anterior, el medio es el mínimo. Si el medio es mayor al siguiente, el siguiente es el mínimo. Sino, decidimos qué mitad descartar fijándonos si está ordenado con respecto al fin.
*/

func buscarK(v []int, ini int, fin int) int {
	// Si la porción ya está ordenada, el mínimo es el inicial.
	// Esto pasa si nunca hubo salto, o si k = 0.
	if v[ini] <= v[fin] {
		if ini == 0 {
			return 0
		}
		return len(v) - ini
	}

	medio := (ini + fin) / 2

	// ¿El salto está justo después del medio?
	if medio < fin && v[medio] > v[medio+1] {
		return len(v) - (medio + 1)
	}
	// ¿El salto está justo en el medio?
	if medio > ini && v[medio] < v[medio-1] {
		return len(v) - medio
	}

	// Descartar la mitad ordenada
	if v[ini] <= v[medio] {
		// La mitad izquierda está ordenada, el problema (el salto) está en la derecha
		return buscarK(v, medio+1, fin)
	} else {
		// La mitad derecha está ordenada, el salto está en la izquierda
		return buscarK(v, ini, medio-1)
	}
}

/*

Complejidad:
Temporal: O(log n). Según el Teorema Maestro: T(n) = 1 T(n/2) + O(1). A=1, B=2, C=0. Como log_2(1) == 0, la complejidad cae en O(n^0 * log n) = O(log n).
Espacial: O(log n) por la pila de llamados de la recursividad (O(1) si se implementa iterativo).

*/
