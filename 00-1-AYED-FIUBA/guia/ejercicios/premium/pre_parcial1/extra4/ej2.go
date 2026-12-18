package extra4

/*
Enunciado Ejercicio 2 (División y Conquista):
Se tiene un arreglo de enteros positivos consecutivos ordenados de menor a mayor, pero falta
exactamente un número en la secuencia (ejemplo: [2, 3, 4, 6, 7, 8], falta el 5).
Implementar un algoritmo por División y Conquista que encuentre y devuelva el número faltante
en tiempo O(log n). Justificar la complejidad de la función paso a paso utilizando el Teorema Maestro.
*/

// EncontrarFaltante busca el número que falta en la secuencia consecutiva en O(log N).
func EncontrarFaltante(arr []int) int {
	if len(arr) < 2 {
		panic("El arreglo debe tener al menos dos elementos")
	}
	return buscarFaltanteRec(arr, 0, len(arr)-1)
}

func buscarFaltanteRec(arr []int, inicio, fin int) int {
	// Caso base: cuando nos quedan exactamente dos elementos adyacentes
	if inicio+1 == fin {
		// Si hay un hueco entre ellos (ej: 14 y 16), el faltante es el del medio
		if arr[fin]-arr[inicio] > 1 {
			return arr[inicio] + 1
		}
	}

	medio := (inicio + fin) / 2

	// Calculamos las distancias teóricas vs reales en la mitad izquierda
	distanciaIndicesIzq := medio - inicio
	distanciaValoresIzq := arr[medio] - arr[inicio]

	if distanciaValoresIzq > distanciaIndicesIzq {
		// Si la diferencia de valores es mayor que la de índices,
		// el número faltante está obligatoriamente en la mitad izquierda.
		return buscarFaltanteRec(arr, inicio, medio)
	} else {
		// Si la matemática da perfecta, la mitad izquierda está limpia.
		// El faltante está en la mitad derecha.
		return buscarFaltanteRec(arr, medio, fin)
	}
}

/*
===============================================================================
                       RESPUESTA TEÓRICA DEL EXAMEN
===============================================================================

JUSTIFICACIÓN DE COMPLEJIDAD MEDIANTE TEOREMA MAESTRO

Para evaluar el algoritmo recursivo de División y Conquista planteado, aplicamos
la ecuación de recurrencia del Teorema Maestro:

T(N) = A * T(N / B) + O(N^C)

Donde definimos los parámetros de la siguiente manera:
- A = 1: Cantidad de llamadas recursivas por nivel. Aunque en el código existen
  dos bloques de ejecución recursiva, estos se encuentran encapsulados dentro de
  una estructura condicional (if-else). Gracias a la propiedad del desfasaje,
  el algoritmo descarta una mitad completa en tiempo O(1) y avanza únicamente
  por un solo camino.
- B = 2: Factor de división del problema. Al calcular el índice 'medio', el rango
  numérico de búsqueda se reduce exactamente a la mitad en cada paso (N / 2).
- C = 0: Costo del trabajo local realizado fuera de las llamadas recursivas.
  Las restas de extremos, la comparación de distancias y el cálculo del punto
  medio involucran operaciones aritméticas básicas de costo constante O(1), lo
  cual equivale asintóticamente a O(N^0).

Evaluación Matemática:
Calculamos log_B(A) -> log_2(1) = 0.
Al comparar con el exponente C de los costos locales, se verifica el caso de
igualdad del teorema: log_B(A) == C  (0 == 0).

Según el Teorema Maestro, ante esta condición la complejidad temporal final es:
T(N) = O(N^C * log N) -> O(N^0 * log N) -> O(1 * log N) => **O(log N)**

Conclusión:
El algoritmo es óptimo y resuelve la búsqueda del número faltante en tiempo
logarítmico O(log N) para el peor, mejor y caso promedio, aprovechando la
precondición de ordenamiento de los enteros consecutivos.
*/
