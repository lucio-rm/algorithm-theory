package u6

import "tdas/cola_prioridad"

/*


pag 30 - 6.13: -
(⋆⋆⋆⋆) Dado un arreglo de enteros y un número K, se desea que todos los elementos del arreglo sean mayores a K. Aquellos números que sean menores o iguales a K deberían combinarse de la siguiente forma: buscar los dos números más chicos del vector, sacarlos y generar uno nuevo de la forma Nuevo número = número-más-chico + 2 x segundo-más-chico. Por ejemplo, si K=10 y los números más chicos del arreglo son 3 y 4: 3+2*4=11 Los números combinados pueden volver a ser combinados con otros en caso de ser necesario (en el ejemplo no lo es), aplicando la misma lógica hasta que el número resultante sea mayor a K.

Implementar una función que reciba un arreglo de enteros, su largo y un número K, y devuelva una lista con los elementos que quedarían luego de aplicar las modificaciones. El arreglo original debe quedar en el estado original. El orden de la lista no es importante. En caso de no poderse combinar todos los elementos para que todos los elementos sea mayores a K, devolver nil. Determinar y justificar la complejidad del algoritmo implementado. Ejemplo: Entrada: [11, 14, 8, 19, 42, 3, 1, 9]; K=13 [11, 14, 8, 19, 42, 3, 1, 9] (1,3) -> 1+ 2*3 = 7


*/

/*
arreglo de enteros - num k
todos elem de arr > k

elem <= k , combinarse:
buscar los dos mas chicos (n1, n2)
para hacer uno nuevo:
n1 + 2*n2 <--- funcion aux.
y eso se hace hasta que sea > k

func(arr int, largo int, k int) []lista
la lista es despues de aplicar la func

si no cambia nada, o no son mayores de k, devuelva nil

- orden no importante.
*/

/*
 */ /*
 */ /*
 */ /*
 */ /*
 */ /*
 */ /*
 */ /*
 */ /*
 */ /*
 */ /*
 */ /*
 */ /*
 */ /*
 */ /*
 */ /*
 */ /*
 */ /*
 */ /*
 */ /*
 */ /*
 */ /*
 */ /*
 */ /*
 */ /*
 */ /*
 */ /*
 */ /*
 */ /*
 */ /*
 */ /*
 */ /*
 */ /*
 */

/*
heapify del arreglo (MIN-HEAP)
desencolo 2 veces, (los dos mas chicos).
y de ahi hqago la operacion y me fijo si son <= k.
si eso da true, appendeo a la lista que voy a devolver. y pruebo con otros dos.
si da false, la lista va a ser igual que el arreglo.

si da true, apendeo el resultado y los num tambnien? o los num no?

no entendi igual el ejemplo del enunciado, cualquiera.

*/

func SuperarK(arr []int, k int) []int {
	// 1. Definimos la función para un Min-Heap
	// (Asumo que tu TDA llama "VerMax" al elemento de mayor prioridad.
	// Al hacer b - a, el más chico gana prioridad y queda en la cima)
	cmpMin := func(a, b int) int {
		return b - a
	}

	// 2. O(N) - Creamos el heap con los elementos (CrearHeapArr ya hace una copia interna)
	heap := cola_prioridad.CrearHeapArr(arr, cmpMin)

	// 3. Condición: Mientras el más chico de todos siga siendo <= K
	for !heap.EstaVacia() && heap.VerMax() <= k {
		// Verificamos si tenemos al menos 2 elementos para combinar
		if heap.Cantidad() < 2 {
			return nil // Imposible cumplir la condición, devolvemos nil
		}

		// Sacamos los dos más chicos
		min1 := heap.Desencolar()
		min2 := heap.Desencolar()

		// Los combinamos y volvemos a encolar
		nuevoElemento := min1 + (2 * min2)
		heap.Encolar(nuevoElemento)
	}

	// 4. Si salimos del ciclo, es porque todos los elementos del heap son > K
	// Los pasamos a un slice para devolverlos
	resultado := make([]int, 0, heap.Cantidad())
	for !heap.EstaVacia() {
		resultado = append(resultado, heap.Desencolar())
	}

	return resultado
}

/*
Justificación de la Complejidad (Lo que tenés que escribir en la hoja)
Crear el Heap: La llamada a CrearHeapArr cuesta O(N) porque aplica el algoritmo de heapify.

El ciclo de combinaciones: En el peor de los casos, tenemos que combinar todo hasta que quede 1 solo elemento. En cada paso, sacamos 2 elementos y metemos 1, es decir, el tamaño total del heap disminuye en 1. Esto significa que el ciclo se ejecutará como máximo N-1 veces.

Costo interno del ciclo: Adentro hacemos 2 Desencolar y 1 Encolar. Cada una de estas operaciones cuesta O(log N).

Costo de la etapa de combinación: N times O(log N) = O(N log N).

Vaciado final: Extraer los elementos restantes cuesta como máximo O(N log N).Complejidad final: O(N) + O(N log N) ---> O(N log N).

*/
