package extraEm

/*
Dada una matriz nxn donde cada fila y columna esta ordenada, buscar si existe un elemento k.
O(n)
*/
func ExisteKEnMatriz(matriz [][]int, k int) bool {
	n := len(matriz)
	if n == 0 || len(matriz[0]) == 0 {
		return false
	}

	// Arrancamos estratégicamente en la esquina superior derecha
	fila := 0
	columna := n - 1

	// El bucle se ejecuta mientras estemos dentro de los límites de la matriz
	for fila < n && columna >= 0 {
		actual := matriz[fila][columna]

		if actual == k {
			return true // ¡Elemento encontrado!
		} else if actual > k {
			// Si el valor actual es más grande que K, todo lo que está abajo en esta
			// columna también será más grande. Descartamos la columna moviéndonos a la izquierda.
			columna--
		} else {
			// Si el valor actual es más chico que K, todo lo que está a la izquierda en esta
			// fila también será más chico. Descartamos la fila moviéndonos hacia abajo.
			fila++
		}
	}

	// Si salimos del bucle es porque nos fuimos de rango y el elemento no existe
	return false
}

/*
===============================================================================
                       JUSTIFICACIÓN DE LA COMPLEJIDAD TEMPORAL
===============================================================================
Definimos N como el ancho/alto de la matriz de N x N (cantidad de filas o columnas).

La complejidad temporal del algoritmo implementado es O(N) en el peor de los casos.
A pesar de estar operando sobre una estructura bidimensional que contiene N² elementos
totales, el algoritmo no realiza un recorrido de fuerza bruta.

En cada iteración del bucle 'for', se realiza obligatoriamente un descarte físico:
o se decrementa la variable 'columna' en 1, o se incrementa la variable 'fila' en 1.
Dado que el camino máximo desde la esquina superior derecha hasta la esquina inferior
izquierda del tablero requiere transitar a lo sumo N filas y N columnas, el bucle
se ejecutará un máximo de 2N veces. Al realizar operaciones puramente constantes
O(1) dentro de cada paso (comparaciones de enteros), la complejidad asintótica se
mantiene lineal respecto a la dimensión del tablero: O(N).
*/
