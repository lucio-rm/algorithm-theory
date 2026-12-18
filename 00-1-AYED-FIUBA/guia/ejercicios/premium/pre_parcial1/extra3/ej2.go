package extra3

/*
Quien les escribe este parcialito, sueño algún día con tener una biblio teca llena de vinilos con los grandes álbumes que han marcado su vida, y como es un poco obsesivo, desea que estén bien ordenados.
Quiere que estén discriminados primero por género, luego por banda, y dentro de cada banda que estén ordenados por año de lanzamiento.
Considerar que guarda música del 1900 en adelante y que una banda no lanza más de 2 o 3 vinilos en un mismo año. Considerar que se quiere ordenar el género y nombre de banda por orden alfabético y los años del más viejo al más nuevo. Diseñar un algoritmo de ordenamiento que ayude a nuestro ayudande.

Indicar y justificar la complejidad del algoritmo.
Si bien no hay que programar nada, se deja a modo de ejemplo cómo se vería el struct vinilo:

	type Vinilo struct {
		genero string
		banda string
		año int
	}
*/
type Vinilo struct {
	genero string
	banda  string
	año    int
}

// OrdenarVinilos aplica Radix Sort completo sin librerías externas
func OrdenarVinilos(vinilos []Vinilo) []Vinilo {
	if len(vinilos) <= 1 {
		return vinilos
	}

	// PASO 1: Ordenar por Año (Counting Sort - Estable) -> O(N)
	resultado := countingSortAnio(vinilos)

	// PASO 2: Ordenar por Banda (Merge Sort - Estable) -> O(N log N)
	resultado = mergeSort(resultado, "banda")

	// PASO 3: Ordenar por Género (Merge Sort - Estable) -> O(N log N)
	resultado = mergeSort(resultado, "genero")

	return resultado
}

// countingSortAnio ordena de forma estable por año (Rango: 1900 a 2026)
func countingSortAnio(arr []Vinilo) []Vinilo {
	n := len(arr)
	minAnio := 1900
	maxAnio := 2026
	rango := maxAnio - minAnio + 1

	frecuencias := make([]int, rango)
	for _, v := range arr {
		frecuencias[v.año-minAnio]++
	}

	sumasAcumuladas := make([]int, rango)
	for i := 1; i < rango; i++ {
		sumasAcumuladas[i] = sumasAcumuladas[i-1] + frecuencias[i-1]
	}

	resultado := make([]Vinilo, n)
	for _, v := range arr {
		pos := sumasAcumuladas[v.año-minAnio]
		resultado[pos] = v
		sumasAcumuladas[v.año-minAnio]++
	}

	return resultado
}

// mergeSort implementa el algoritmo de División y Conquista de forma estable
func mergeSort(arr []Vinilo, criterio string) []Vinilo {
	if len(arr) <= 1 {
		return arr
	}

	medio := len(arr) / 2
	izquierda := mergeSort(arr[:medio], criterio)
	derecha := mergeSort(arr[medio:], criterio)

	return merge(izquierda, derecha, criterio)
}

// merge junta dos mitades manteniendo estrictamente el orden previo (Estabilidad)
func merge(izq, der []Vinilo, criterio string) []Vinilo {
	resultado := make([]Vinilo, 0, len(izq)+len(der))
	i, j := 0, 0

	for i < len(izq) && j < len(der) {
		cumpleCriterio := false

		if criterio == "banda" {
			// El '<=' garantiza que si las bandas son iguales,
			// se elija el de la izquierda, manteniendo el orden del año previo (Estabilidad)
			cumpleCriterio = izq[i].banda <= der[j].banda
		} else if criterio == "genero" {
			// El '<=' garantiza mantener el orden previo de Banda/Año en caso de igual Género
			cumpleCriterio = izq[i].genero <= der[j].genero
		}

		if cumpleCriterio {
			resultado = append(resultado, izq[i])
			i++
		} else {
			resultado = append(resultado, der[j])
			j++
		}
	}

	// Vaciamos los elementos restantes
	resultado = append(resultado, izq[i:]...)
	resultado = append(resultado, der[j:]...)

	return resultado
}

/*
===============================================================================
                       JUSTIFICACIÓN DE LA COMPLEJIDAD TEMPORAL
===============================================================================

Definimos N como la cantidad total de vinilos en el arreglo de entrada.

El algoritmo total se compone de tres fases de ordenamiento ejecutadas de forma
secuencial (una detrás de la otra). Analizamos el costo de cada una:

1. Fase 1 (Año - Counting Sort):
   - El costo de este paso responde a la ecuación O(N + K), donde K es el rango
     de años posibles (2026 - 1900 = 126).
   - Dado que K es un valor numérico fijo y acotado independiente de N, se
     comporta como una constante asintótica y se desprecia.
   - Costo de la Fase 1 = O(N).

2. Fase 2 (Banda - Merge Sort):
   - Merge Sort divide el arreglo sistemáticamente por la mitad, generando un
     árbol de recursión de altura log_2(N).
   - En cada nivel del árbol, la función 'merge' recorre y compara los elementos
     de forma lineal, con un costo total de O(N) por nivel.
   - Aplicando el Teorema Maestro (A=2, B=2, C=1 -> log_2(2) == 1), la complejidad
     temporal para el peor, mejor y caso promedio es siempre:
   - Costo de la Fase 2 = O(N log N).

3. Fase 3 (Género - Merge Sort):
   - Se ejecuta el mismo algoritmo de Merge Sort sobre el arreglo ya ordenado
     por el paso anterior. Su costo matemático es idéntico:
   - Costo de la Fase 3 = O(N log N).

COMPLEJIDAD TEMPORAL TOTAL (Peor, mejor y caso promedio):
T(N) = Costo_Fase1 + Costo_Fase2 + Costo_Fase3
T(N) = O(N) + O(N log N) + O(N log N)

Por principio de dominancia asintótica en la notación Big-O, el término lineal O(N)
es absorbido por los términos de mayor crecimiento O(N log N).

Resultando en una complejidad temporal final de: **O(N log N)**.
*/
