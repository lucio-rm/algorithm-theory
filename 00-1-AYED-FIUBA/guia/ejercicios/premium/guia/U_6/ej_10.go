package u6

/*

pag 30 - 6.10: -
(⋆⋆⋆⋆) Se tienen k arreglos de enteros previamente ordenados y se quiere obtener un arreglo ordenado que contenga a todos los elementos de los k arreglos. Sabiendo que cada arreglo tiene tamaño h, definimos como n a la sumatoria de la cantidad de elementos de todos los arreglos, es decir, n=kxh. Escribir en Go una función func KMerge (arr [][]int) que reciba los k arreglos y devuelva uno nuevo con los n elementos ordenados entre sí. La función debe ser de orden O(n log k). Justificar el orden del algoritmo propuesto.

*/
import "tdas/cola_prioridad"

type elementoK struct {
	valor      int
	arregloIdx int // De cuál de los K arreglos vino
	posicion   int // En qué índice de ese arreglo estaba
}

func KMerge(arr [][]int) []int {
	k := len(arr)
	if k == 0 {
		return nil
	}

	// 1. Calculamos el N total (o h, como dice el enunciado n = k * h)
	n := 0
	for _, subArr := range arr {
		n += len(subArr)
	}

	// 2. Función de comparación para un MIN-HEAP
	cmpMin := func(a, b elementoK) int {
		return b.valor - a.valor
	}

	// 3. Creamos el heap y metemos el PRIMER elemento de cada uno de los K arreglos
	heap := cola_prioridad.CrearHeap[elementoK](cmpMin)
	for i := 0; i < k; i++ {
		if len(arr[i]) > 0 {
			heap.Encolar(elementoK{
				valor:      arr[i][0],
				arregloIdx: i,
				posicion:   0,
			})
		}
	}

	// 4. Armamos el arreglo final extrayendo el mínimo y metiendo el sucesor
	resultado := make([]int, 0, n)

	for !heap.EstaVacia() {
		// Saco al absoluto menor de los K actuales (Cuesta O(log k))
		minimo := heap.Desencolar()
		resultado = append(resultado, minimo.valor)

		// Buscamos a su reemplazo en el mismo arreglo del que provino
		siguientePos := minimo.posicion + 1
		if siguientePos < len(arr[minimo.arregloIdx]) {
			// Lo encolamos (Cuesta O(log k))
			heap.Encolar(elementoK{
				valor:      arr[minimo.arregloIdx][siguientePos],
				arregloIdx: minimo.arregloIdx,
				posicion:   siguientePos,
			})
		}
	}

	return resultado
}

/*
Justificación de la Complejidad
Inicialización: Insertar el primer elemento de los k arreglos en el heap cuesta O(k log k).

Ciclo Principal: El ciclo while (!heap.EstaVacia()) se ejecuta exactamente n veces (una por cada elemento total).

Adentro del ciclo, hacemos un Desencolar y un Encolar. Como el heap nunca supera el tamaño k, estas operaciones cuestan exactamente O(log k).

Multiplicando el ciclo por el costo interno: O(n log k).Complejidad total: O(k log k + n log k).

Como asintóticamente k <= n, el término dominante es O(n log k).

*/
