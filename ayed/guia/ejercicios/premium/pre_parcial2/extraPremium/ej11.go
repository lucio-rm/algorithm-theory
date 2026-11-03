package extraPremium

/*
ejercicio 11: K-Merge (Arrays Ordenados)
Nos pasan como parametro un arreglo que contiene K arreglos de enteros. Cada uno de estos K arreglos ya se encuentra ordenado de menor a mayor.
En total, entre todos los K arreglos, hay N elementos.
Implementar una funcion MergeKArreglos(arreglos [][]int) []int que devuelva un unico slice de tamaño N con todos los elementos ordenados de menor a mayor.
Restriccion estricta: Se debe resolver utilizando un Heap en tiempo O(N * log K). Justificar minuciosamente la complejidad temporal y espacial.
*/

/*
planteo:
Tu logica estaba muy encaminada, pero hay un problema grave con tu codigo: ¿Como sabes de que arreglo vino el elemento que desencolaste?
Si sacas el 5 del Heap, y ese 5 venia del arreglo 2... tenes que meter en el heap el SIGUIENTE elemento del arreglo 2. En tu codigo original solo metias el primer elemento de cada arreglo y despues sacabas todo, pero nunca avanzabas por los arreglos.

La forma de resolver esto es que el Heap no guarde solo un 'int', sino un struct (o un tipo personalizado) que guarde 3 cosas:
1. El valor (para que el heap lo ordene).
2. El indice del arreglo del que vino (para saber a que arreglo pedirle el siguiente).
3. El indice del elemento dentro de ese arreglo (para saber cual es el siguiente).

La "trampa" de este ejercicio es querer meter los N elementos de una en el heap (te daria O(N log N) y desaprobas). El heap NUNCA debe tener mas de K elementos al mismo tiempo.
*/

import TDAHeap "tdas/cola_prioridad"

type ElemMerge struct {
	valor int
	lista int // indice de que lista viene (de 0 a k-1)
	pos   int // posicion dentro de esa lista especifica
}

func MergeKArreglos(arreglos [][]int) []int {
	// 1. Calculo el total de elementos (N) para no hacer appends lentos
	totalElementos := 0
	for _, arr := range arreglos {
		totalElementos += len(arr)
	}

	devuelvo := make([]int, 0, totalElementos)

	// Heap de minimos
	cmpMin := func(a, b ElemMerge) int {
		return b.valor - a.valor
	}
	heap := TDAHeap.CrearHeap[ElemMerge](cmpMin)

	// 2. Meto el PRIMER elemento de cada uno de los K arreglos
	for i := 0; i < len(arreglos); i++ {
		if len(arreglos[i]) > 0 {
			heap.Encolar(ElemMerge{valor: arreglos[i][0], lista: i, pos: 0})
		}
	}

	// 3. El ciclo magico: Saco el menor, lo guardo, y meto a su "hermano"
	for !heap.EstaVacia() {
		menor := heap.Desencolar()
		devuelvo = append(devuelvo, menor.valor)

		// Busco al siguiente elemento de la misma lista de donde salio 'menor'
		sigPos := menor.pos + 1
		if sigPos < len(arreglos[menor.lista]) {
			nuevoElem := ElemMerge{
				valor: arreglos[menor.lista][sigPos],
				lista: menor.lista,
				pos:   sigPos,
			}
			heap.Encolar(nuevoElem)
		}
	}

	return devuelvo
}

/*
Complejidad:
Temporal: O(N * log K).
Explicacion:
1. El primer ciclo for itera K veces (una por cada arreglo) y hace un Encolar. Encolar en un heap de tamaño K cuesta O(log K). Por ende, el armado inicial cuesta O(K * log K).
2. El segundo ciclo while se ejecuta exactamente N veces (una vez por cada elemento total). En cada iteracion hace un Desencolar y, a lo sumo, un Encolar. Como el heap NUNCA supera el tamaño K, estas operaciones cuestan O(log K). Por lo tanto, este ciclo cuesta O(N * log K).
3. Sumando todo: O(K log K) + O(N log K). Como N siempre es mayor o igual a K, la complejidad asintotica final es O(N * log K).
Espacial: O(K) para mantener el Heap auxiliar y O(N) para el arreglo de retorno.
*/
