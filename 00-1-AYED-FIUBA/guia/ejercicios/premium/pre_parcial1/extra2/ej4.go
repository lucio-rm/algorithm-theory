package extra2

/*


Ejercicio 4

Implementar un algoritmo que determine si un arreglo se encuentra ordenado ascendentemente, o no
. No está permitido iterar el arreglo de manera secuencial tradicional; el algoritmo debe resolverlo partiendo el problema en subproblemas más pequeños de forma recursiva (utilizando el paradigma adecuado para esto)
. Indicar y justificar la complejidad del algoritmo implementado



*/

func OrdenadoAscendentemente(arr []int) bool {
	if len(arr) <= 1 {
		return true
	}
	return buscoRecursivamente(arr, 0, len(arr)-1)
}

func buscoRecursivamente(arr []int, inicio, fin int) bool {
	// Caso base: si el subarreglo tiene 1 solo elemento o ninguno, está ordenado
	if inicio >= fin {
		return true
	}

	medio := (inicio + fin) / 2

	// 1. PASO CLAVE DE COMBINACIÓN (El puente entre las dos mitades)
	// Chequeamos si el último elemento de la mitad izquierda es mayor al primero de la derecha.
	// Si pasa eso, el arreglo global ya está desordenado, cortamos la recursión inmediatamente.
	if arr[medio] > arr[medio+1] {
		return false
	}

	// 2. PASO DE CONQUISTA
	// Evaluamos si la mitad izquierda está ordenada AND si la mitad derecha también lo está.
	// Al usar el operador '&&', si la izquierda da false, Go ni siquiera ejecuta la derecha (ahorra tiempo).
	izqOrdenada := buscoRecursivamente(arr, inicio, medio)
	derOrdenada := buscoRecursivamente(arr, medio+1, fin)

	return izqOrdenada && derOrdenada
}

/*
===============================================================================
                       RESPUESTA TEÓRICA DEL EXAMEN
===============================================================================

JUSTIFICACIÓN DE LA COMPLEJIDAD MEDIANTE TEOREMA MAESTRO

Para analizar la complejidad de este algoritmo de División y Conquista, planteamos
la ecuación de recurrencia del Teorema Maestro:

T(N) = A * T(N / B) + O(N^C)

Donde los parámetros para el peor caso son:
- A = 2: Cantidad de llamadas recursivas. Dado que un arreglo desordenado puede
  tener el error en cualquier parte (o estar perfectamente ordenado), nos vemos
  obligados a procesar de forma exhaustiva tanto la mitad izquierda como la derecha.
- B = 2: Factor de división. El problema se divide exactamente a la mitad calculando
  el índice 'medio' en cada paso.
- C = 0: Costo del trabajo local. Las comparaciones de índices, el cálculo del medio
  y el chequeo de la unión (arr[medio] > arr[medio+1]) toman tiempo constante O(1),
  lo que equivale a O(N^0).

Evaluación del Teorema:
Calculamos log_B(A) -> log_2(2) = 1.
Al comparar este resultado con el exponente C de los costos locales (0), vemos
que se cumple la primera condición del teorema: log_B(A) > C  (1 > 0).

Según el Teorema Maestro, cuando se cumple esta relación, la complejidad está
dominada por el costo del árbol de recursión profunda, resultando en:
T(N) = O(N^(log_B(A))) -> O(N^(log_2(2))) => O(N)

Conclusión:
La complejidad temporal en el peor caso (arreglo ordenado o casi ordenado) es O(N)
(Lineal). Esto demuestra que, aunque usemos División y Conquista, el algoritmo sigue
teniendo que inspeccionar de alguna manera los N elementos para asegurar el orden,
lo cual es óptimo ya que es imposible verificar el orden de un arreglo sin mirar
todos sus componentes.
*/
