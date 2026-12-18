package extra2

/*

Ejercicio 2

Implementar un algoritmo que ordene un arreglo con puntos (valores (x,y)) que se encuentran dentro del cuadrado centrado en el origen, de lado 2 (es decir, ∣∣x∣∣≤1 y ∣∣y∣∣≤1), sabiendo que la distribución de los puntos es uniforme en dicho dominio
. El criterio para ordenar es primero por coordenada x y, en caso de igualdad, desempatar por coordenada y
. En ambos casos, de menor a mayor. Tener en cuenta que los números pueden tener "infinitos" decimales
. El algoritmo debe ejecutar en tiempo lineal a la cantidad de elementos del arreglo a ordenar
. Justificar la complejidad del algoritmo propuesto


*/

import (
	"sort"
)

type Punto struct {
	X float64
	Y float64
}

func OrdenarPuntos(puntos []Punto) []Punto {
	n := len(puntos)
	if n <= 1 {
		return puntos
	}

	// PASO 1: Crear 'n' baldes. Cada balde va a guardar una lista de Puntos.
	baldes := make([][]Punto, n)

	// PASO 2: Distribuir los puntos en los baldes según su coordenada X
	for _, p := range puntos {
		// Llevamos la X de [-1, 1] a [0, 2] sumándole 1
		xPositiva := p.X + 1.0

		// Aplicamos la fórmula de proporción: (valor * cantBaldes) / RangoTotal
		// El rango total es 2 (porque de -1 a 1 hay 2 de distancia)
		indiceBalde := int((xPositiva * float64(n)) / 2.0)

		// Salvaguarda por si justo viene un X = 1.0 (para que no se pase del índice n-1)
		if indiceBalde >= n {
			indiceBalde = n - 1
		}

		baldes[indiceBalde] = append(baldes[indiceBalde], p)
	}

	// PASOS 3 y 4: Ordenar cada balde internamente y concatenar todo
	resultado := make([]Punto, 0, n)
	for i := 0; i < n; i++ {
		if len(baldes[i]) > 0 {
			// Ordenamos el contenido del balde actual.
			// Criterio: Primero por X de menor a mayor. Si empatan, por Y de menor a mayor.
			sort.Slice(baldes[i], func(j, k int) bool {
				if baldes[i][j].X == baldes[i][k].X {
					return baldes[i][j].Y < baldes[i][k].Y // Desempate por Y
				}
				return baldes[i][j].X < baldes[i][k].X // Orden principal por X
			})

			// Volcamos los puntos ordenados de este balde al resultado final
			resultado = append(resultado, baldes[i]...)
		}
	}

	return resultado
}

/*
===============================================================================
                       RESPUESTA TEÓRICA DEL EXAMEN
===============================================================================

JUSTIFICACIÓN DE LA COMPLEJIDAD

1. Elección del Algoritmo:
Se implementó el algoritmo Bucket Sort. Los ordenamientos comparativos tradicionales
tienen una cota inferior de O(N log N), pero el enunciado exige un tiempo lineal O(N).
Esto es posible gracias a que se cumplen las dos precondiciones de Bucket Sort:
el dominio/rango está perfectamente acotado (X va de -1 a 1) y el enunciado afirma
explícitamente que la distribución de los puntos en dicho espacio es uniforme.

2. Complejidad Temporal (Caso Promedio):
- Distribución: Mapear cada uno de los N puntos a su respectivo balde toma tiempo O(N)
  mediante un cálculo matemático constante O(1).
- Ordenamiento interno: Debido a la distribución uniforme, el número de elementos
  que caen en cada balde es, en promedio, una constante (c = N / de baldes).
  Aplicar un ordenamiento interno (como QuickSort/InsertionSort) sobre una cantidad
  constante de elementos toma tiempo O(1) por balde. Al haber N baldes, el costo
  total de ordenamiento es O(N).
- Concatenación: Vaciar los baldes en el arreglo final toma tiempo O(N).
Complejidad Temporal Total en el caso promedio: O(N) (Lineal).

*Nota sobre el Peor Caso:* En el peor caso teórico (si todos los puntos tuvieran
exactamente la misma coordenada X y cayeran en el mismo balde), el algoritmo
dependería del ordenamiento interno, resultando en O(N log N) u O(N²). Sin embargo,
por la hipótesis de distribución uniforme del enunciado, asumimos el caso promedio.

3. Complejidad Espacial:
Se requiere un espacio de memoria adicional de O(N) para almacenar las estructuras
de los baldes y el arreglo de resultado final, el cual escala proporcionalmente
con la cantidad de puntos de la entrada.
*/
