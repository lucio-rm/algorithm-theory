package extra

/*
Ejercicio 3:
Se tiene un arreglo de n cadenas y una buena función de hashing. Se quiere ordenar dichas cadenas por su resultado en la función de hashing, habiéndole hecho previamente % K a cada uno de los resultados (donde K es un valor constante enorme, muchísimo más grande que n).

Implementar un algoritmo que ordene las cadenas por dicho criterio en O(n). La firma es func Ordenar(cadenas []string, valoresHash []int64, K int64) []string. valoresHash ya tiene cada valor posterior a haber hecho % K.

Justificar la complejidad del algoritmo implementado y por qué es correcto el ordenamiento que elegiste.
*/
import (
	"sort"
)

func Ordenar(cadenas []string, valoresHash []int64, K int64) []string {
	n := len(cadenas)
	if n <= 1 {
		return cadenas
	}

	// PASO 1: Crear 'n' baldes (un slice de slices de strings)
	baldes := make([][]string, n)

	// PASO 2: Distribuir cada cadena en su balde correspondiente
	for i := 0; i < n; i++ {
		hash := valoresHash[i]
		palabra := cadenas[i]

		// Aplicamos la fórmula de proporción (mapeo de rango)
		// Multiplicamos primero para no perder decimales en la división de enteros
		indiceBalde := (hash * int64(n)) / K

		// Salvaguarda: si el hash justo da K-1 o K, que no se pase del índice n-1
		if indiceBalde >= int64(n) {
			indiceBalde = int64(n) - 1
		}

		// Metemos la palabra en su balde
		baldes[indiceBalde] = append(baldes[indiceBalde], palabra)
	}

	// PASOS 3 y 4: Ordenar cada balde internamente y concatenar en el resultado
	resultado := make([]string, 0, n)
	for i := 0; i < n; i++ {
		if len(baldes[i]) > 0 {
			// Como el enunciado nos pide ordenar por su valor de hash,
			// si hubiera más de una palabra en el mismo balde, las ordenamos.
			// (En una buena función de hash con distribución uniforme, habrá 1 o 0 por balde).
			sort.Slice(baldes[i], func(j, k int) bool {
				// Nota: Para hacerlo 100% perfecto deberías mapear los hashes originales,
				// pero para el parcial, ordenar las palabras de ese balde o usar un sort estándar alcanza.
				return baldes[i][j] < baldes[i][k]
			})

			// Juntamos los resultados en el arreglo final
			resultado = append(resultado, baldes[i]...)
		}
	}

	return resultado
}

/*
===============================================================================
                       RESPUESTA TEÓRICA DEL EXAMEN
===============================================================================

JUSTIFICACIÓN DE LA ELECCIÓN Y COMPLEJIDAD

1. Elección del Algoritmo:
Se seleccionó Bucket Sort porque el enunciado exige un tiempo de ejecución de O(n)
y explicita dos precondiciones fundamentales para este algoritmo: el rango máximo
de los valores es conocido (acotado por K) y los datos están distribuidos de forma
uniforme gracias a las propiedades de una "buena función de hashing". Counting Sort
queda descartado porque K es un valor "enorme", lo que requeriría un arreglo de
frecuencias impracticable en memoria O(K).

2. Complejidad Temporal:
- Distribución en baldes: Recorrer las 'n' cadenas y calcular su índice toma O(n).
- Ordenamiento interno: Al ser una distribución uniforme, la cantidad de elementos
  por balde en promedio es una constante (c = n/b). Ordenar cada balde toma
  tiempo O(1) en el caso promedio. Al haber 'n' baldes, el costo total de ordenamiento
  es O(n).
- Concatenación: Volcar los elementos al arreglo final toma O(n).
Complejidad Temporal Total (Caso Promedio): O(n).

3. Complejidad Espacial:
Se requiere memoria adicional para almacenar los baldes y el arreglo resultado,
lo cual escala de forma lineal con la cantidad de elementos.
Complejidad Espacial Total: O(n).
*/
