package u2

/*
Implementar un algoritmo en Go que reciba un arreglo de enteros de tamaño n,
ordenado ascendentemente y sin elementos repetidos, y determine en O(log n) si es
mágico. Un arreglo es mágico si existe algún valor i tal que 0 ≤ i < n y arr[i] = i.
Justificar el orden del algoritmo.
Ejemplos:
A = [ -3, 0, 1, 3, 7, 9 ] es mágico porque A[3] = 3.
B = [ 1, 2, 4, 6, 7, 9 ] no es mágico porque B[i] != i para todo i.
*/
func ArregloEsMagico(arr []int) bool {
	return arregloEsMagico(arr, 0, len(arr)-1)
}

func arregloEsMagico(arr []int, inicio int, fin int) bool {
	if inicio > fin {
		return false
	}
	medio := (inicio + fin) / 2
	if arr[medio] == medio {
		return true
	}
	if arr[medio] < medio {
		return arregloEsMagico(arr, medio+1, fin)
	} else {
		return arregloEsMagico(arr, inicio, medio-1)
	}
}

/*
Demostración de la complejidad:
Veamos la ecuación de recurrencia.
Hay escritos dos llamados recursivos, cada uno se invoca con la mitad del problema (mitad izquierda o derecha), y todo lo que cuesta partir y juntar no son más que algunas operaciones básicas de tiempo constante. Lo importante es que si bien hay escritos dos llamados recursivos, nunca se llamará a ambos.
Siempre se llamará bien para el lado izquierdo, bien para el derecho.
Por lo tanto, la ecuación de recurrencia quedará:
T (n) = T(n/2) + O(1)
Es, evidentemente, igual a la de Búsqueda Binaria, por lo que tendrá el mismo orden pero aplicamos el Teorema Maestro para corroborar:
A = 1; B = 2; C = 0 → logB(A) = log2(1) = 0 = C
Caemos en el caso de logB(A) = C, porl o que el orden del algoritmo será
O(n^c logn) = O(logn)
*/
