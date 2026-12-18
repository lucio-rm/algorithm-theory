package extraEm

/*
Tenes n estudiantes con nombre, legajo (6 digitos) y nota (0-10). Ordenarlos por nota primero, y dentro de la misma nota por legajo.
Elegir el algoritmo mas eficiente y justificar.
*/

type pejota struct {
	nombre string
	legajo int // 6 dígitos (000000 a 999999)
	nota   int // Rango: 0 a 10
}

func OrdenarEstudiantes(estudiantes []pejota) []pejota {
	n := len(estudiantes)
	if n <= 1 {
		return estudiantes
	}

	// PASO 1: Ordenar por el criterio SECUNDARIO (Legajo) usando Radix Sort global
	resultado := radixSortLegajo(estudiantes)

	// PASO 2: Ordenar por el criterio PRIORITARIO (Nota) usando Counting Sort Estable
	resultado = countingSortNota(resultado)

	return resultado
}

// radixSortLegajo ordena los estudiantes por legajo de 6 dígitos en O(N)
func radixSortLegajo(arr []pejota) []pejota {
	resultado := make([]pejota, len(arr))
	copy(resultado, arr)

	// Un legajo de 6 dígitos va desde la posición de las unidades (divisor=1)
	// hasta la posición de las centenas de mil (divisor=100000).
	divisor := 1
	for digito := 0; digito < 6; digito++ {
		resultado = countingSortPorDigito(resultado, divisor)
		divisor *= 10 // Avanzamos al siguiente dígito hacia la izquierda (MSB)
	}

	return resultado
}

// countingSortPorDigito es el motor estable del Radix Sort para un dígito específico (0-9)
func countingSortPorDigito(arr []pejota, divisor int) []pejota {
	n := len(arr)
	frecuencias := make([]int, 10) // Dígitos del 0 al 9

	// 1. Censo de frecuencias del dígito actual
	for i := 0; i < n; i++ {
		digito := (arr[i].legajo / divisor) % 10
		frecuencias[digito]++
	}

	// 2. Sumas acumuladas (Mapa de asientos)
	sumas := make([]int, 10)
	for i := 1; i < 10; i++ {
		sumas[i] = sumas[i-1] + frecuencias[i-1]
	}

	// 3. Ubicación de elementos manteniendo la estabilidad
	salida := make([]pejota, n)
	for i := 0; i < n; i++ {
		digito := (arr[i].legajo / divisor) % 10
		pos := sumas[digito]
		salida[pos] = arr[i]
		sumas[digito]++
	}

	return salida
}

// countingSortNota ordena de forma estable por nota (Rango 0 a 10)
func countingSortNota(arr []pejota) []pejota {
	n := len(arr)
	frecuencias := make([]int, 11) // Notas del 0 al 10

	for i := 0; i < n; i++ {
		frecuencias[arr[i].nota]++
	}

	sumas := make([]int, 11)
	for i := 1; i < 11; i++ {
		sumas[i] = sumas[i-1] + frecuencias[i-1]
	}

	salida := make([]pejota, n)
	for i := 0; i < n; i++ {
		nota := arr[i].nota
		pos := sumas[nota]
		salida[pos] = arr[i]
		sumas[nota]++ // La estabilidad mantiene el orden previo del legajo
	}

	return salida
}

/*
===============================================================================
                       JUSTIFICACIÓN DE LA COMPLEJIDAD TEMPORAL
===============================================================================
Definimos N como la cantidad total de estudiantes a ordenar.

El algoritmo implementa una combinación secuencial de Radix Sort y Counting Sort,
aprovechando las cotas finitas de los datos. Desglosamos su costo:

1. Radix Sort por Legajo: Ejecuta exactamente 6 iteraciones fijas (una por cada
   dígito). En cada iteración llama a un Counting Sort adaptado cuyo costo es
   O(N + K), donde K=10 (los dígitos del 0 al 9). Como la cantidad de dígitos (6)
   y el tamaño del alfabeto (10) son constantes numéricas fijas, el costo de
   esta etapa se reduce asintóticamente a O(N).

2. Counting Sort por Nota: Recorre el arreglo de tamaño N para contar frecuencias,
   luego el arreglo fijo de notas (tamaño 11) y finalmente reubica los elementos.
   Su costo es O(N + R), donde R=11 (rango de notas). Al ser R constante, el costo
   es O(N).

Complejidad Temporal Total (Peor, mejor y caso promedio):
T(N) = O(N) [Legajo] + O(N) [Nota] => **O(N)** (Lineal pura).

Esta es la solución más eficiente posible en la informática. Vence la barrera
comparativa tradicional de O(N log N) (como QuickSort o MergeSort) gracias a que
los datos de ordenamiento no son infinitos ni flotantes aleatorios, sino enteros
densos acotados por el enunciado.
*/
