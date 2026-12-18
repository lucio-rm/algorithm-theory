package extra

/*
Ejercicio 2:
Se cuenta con un arreglo de enteros ordenado de manera ascendente que contiene exactamente un número duplicado (es decir, todos los demás elementos son distintos).

Implementar una función que encuentre dicho número utilizando División y Conquista.

Indicar y justificar la complejidad del algoritmo, utilizando el Teorema Maestro
*/

/*
pienso en buscar algo de complejidad O(logn) si es posible.

para eso necesito A = B y logB(A) > C.
busco un C = 0 usando solo tiempos constantes. y A y B busco que sean 1 o 2.
*/

// HayDuplicado encuentra el único número duplicado en un arreglo ordenado.
// Si no hay elementos suficientes para un duplicado, lanza un pánico.
func HayDuplicado(arr []int) int {
	if len(arr) < 2 {
		panic("El arreglo debe tener al menos dos elementos")
	}
	return duplicacionRec(arr, 0, len(arr)-1)
}

func duplicacionRec(arreglo []int, inicio, fin int) int {
	// Caso base fundamental: cuando nos quedan solo 2 elementos adyacentes
	if inicio+1 == fin {
		if arreglo[inicio] == arreglo[fin] {
			return arreglo[inicio]
		}
	}

	medio := (inicio + fin) / 2

	// Chequeo inmediato en el medio por las dudas
	if medio < len(arreglo)-1 && arreglo[medio] == arreglo[medio+1] {
		return arreglo[medio]
	}
	if medio > 0 && arreglo[medio] == arreglo[medio-1] {
		return arreglo[medio]
	}

	// COMPARACIÓN CLAVE PARA DESCARTAR UNA MITAD:
	// Contamos cuántos elementos teóricos debería haber entre el 'inicio' y el 'medio'
	// si no hubiera duplicados, y lo comparamos con la diferencia real de sus valores.
	distanciaIndices := medio - inicio
	distanciaValores := arreglo[medio] - arreglo[inicio]

	if distanciaValores < distanciaIndices {
		// Si la diferencia de valores es menor que la de índices, significa que
		// el duplicado ya ocurrió en la mitad izquierda. Descartamos la derecha.
		return duplicacionRec(arreglo, inicio, medio)
	} else {
		// Si los valores guardan la distancia perfecta, la mitad izquierda está limpia.
		// El duplicado está obligatoriamente en la mitad derecha.
		return duplicacionRec(arreglo, medio, fin)
	}
}

/*
===============================================================================
                       RESPUESTA TEÓRICA DEL EXAMEN
===============================================================================

JUSTIFICACIÓN DE COMPLEJIDAD MEDIANTE TEOREMA MAESTRO

Para evaluar la complejidad del algoritmo implementado, aplicamos el Teorema Maestro,
el cual responde a la siguiente ecuación de recurrencia:

T(N) = A * T(N / B) + O(N^C)

Donde los parámetros representan:
- A = 1: Cantidad de llamadas recursivas efectivas por nivel. Aunque en el código
  existen dos bloques 'return' con llamadas recursivas, estos se encuentran dentro
  de una estructura condicional (if-else). En cada paso del algoritmo se decide
  descartar por completo una mitad, ejecutando únicamente una llamada.
- B = 2: Factor de división del problema. Al calcular el índice 'medio', el rango
  de búsqueda se reduce exactamente a la mitad en cada paso.
- C = 0: Costo del trabajo realizado fuera de las llamadas recursivas (operaciones
  constantes). El cálculo del punto medio, las restas y las comparaciones lógicas
  no involucran bucles iterativos, por lo que su costo es constante O(1), lo cual
  equivale a O(N^0).

Evaluación del Teorema:
Calculamos log_B(A) -> log_2(1) = 0.
Al comparar este resultado con el exponente C de los costos locales, observamos
que se cumple el caso de igualdad: log_B(A) == C  (0 == 0).

Según el Teorema Maestro, cuando se cumple esta condición, la complejidad temporal
del algoritmo es de orden:
T(N) = O(N^C * log N) -> O(N^0 * log N) -> O(1 * log N) => O(log N)

Conclusión:
El algoritmo planteado es óptimo y resuelve el problema en tiempo logarítmico O(log N)
para el peor, mejor y caso promedio, aprovechando la precondición de ordenamiento del arreglo.
*/
