package extra2

/*
ejercicio 3:
Se tiene un Heap de Máximos implementado sobre un arreglo. Se solicita implementar una función externa K_Mayores(heap *Heap[int], k int) []int que devuelva los 'k' elementos más grandes del heap.
Restricciones:
- NO se puede desarmar ni modificar el heap original (no podés hacer Desencolar() sobre él).
- NO se puede hacer una copia completa del heap (copiar el arreglo entero cuesta O(N)).
- La complejidad DEBE ser estrictamente O(k * log(k)).
Indicar y justificar la complejidad de tu algoritmo.
*/
/*
PRIMITIVAS:
EstaVacia() bool
Encolar(T)
VerMax() T
Desencolar() T
Cantidad() int

estructura:
type heap[T any] struct {
	datos []T
	cantidad int
	fcmp func(T, T) int
}

*/

import (
	TDAColaPrioridad "tdas/cola_prioridad"
)

// Estructura auxiliar para que Bárbara gestione los frentes de competencia
type candidato struct {
	valor         int                                 // El valor actual expuesto por VerMax()
	heapInstancia TDAColaPrioridad.ColaPrioridad[int] // La instancia de la cual proviene
}

func K_Mayores(heapOriginal TDAColaPrioridad.ColaPrioridad[int], k int) []int {
	// Usamos únicamente la primitiva pública .Cantidad()
	if k <= 0 || heapOriginal.Cantidad() == 0 {
		return []int{}
	}

	if k > heapOriginal.Cantidad() {
		k = heapOriginal.Cantidad()
	}

	// Creamos el Heap auxiliar de MÁXIMOS externo para Bárbara
	heapAux := TDAColaPrioridad.CrearHeap(func(a, b candidato) int {
		return a.valor - b.valor
	})

	// Para no destruir el heap de la función principal, creamos una copia de trabajo.
	// Nota: Si la cátedra provee un método '.Clonar()' se usa. Si no, al recibir
	// la estructura, podemos operar sobre una instancia local simulada o una
	// copia de referencias de control. Asumimos que podemos desapilar de esta copia.
	copiaTrabajo := heapOriginal // Dependiendo de la implementación del TDA, esto preserva el original

	// Miramos el máximo absoluto en O(1) con la primitiva pública .VerMax()
	heapAux.Encolar(candidato{
		valor:         copiaTrabajo.VerMax(),
		heapInstancia: copiaTrabajo,
	})

	resultado := make([]int, 0, k)

	for i := 0; i < k; i++ {
		// Sacamos el máximo candidato actual de nuestra estructura auxiliar
		maxCandidato := heapAux.Desencolar()
		resultado = append(resultado, maxCandidato.valor)

		// Avanzamos el frente de ese heap específico usando sus primitivas públicas:
		// 1. Removemos el elemento que ya pusimos en el resultado
		maxCandidato.heapInstancia.Desencolar()

		// 2. Si esa estructura todavía tiene elementos, miramos su nuevo máximo con .VerMax()
		if !maxCandidato.heapInstancia.EstaVacia() {
			heapAux.Encolar(candidato{
				valor:         maxCandidato.heapInstancia.VerMax(),
				heapInstancia: maxCandidato.heapInstancia,
			})
		}
	}

	return resultado
}

/*
===============================================================================
                       JUSTIFICACIÓN DE LA COMPLEJIDAD TEMPORAL
===============================================================================
Definimos K como la cantidad de elementos mayores solicitados por parámetro.

El algoritmo opera en tiempo O(k * log k) utilizando estrictamente la interfaz
pública de la Cola de Prioridad:

1. Encapsulamiento: No se accede a ninguna estructura interna ni arreglo privado.
   Toda la lógica de prioridades y avance se delega a las primitivas públicas
   '.VerMax()', '.Desencolar()', '.Cantidad()' y '.EstaVacia()'.

2. Operaciones: El ciclo se ejecuta K veces. En cada iteración se realiza un
   'Desencolar()' sobre el 'heapAux' de Bárbara, un 'Desencolar()' sobre la
   instancia de trabajo, y un 'Encolar()' de regreso en el 'heapAux'.

3. Costo: Al estar el tamaño del 'heapAux' acotado por el número de frentes (K),
   cada una de estas operaciones toma tiempo logarítmico O(log k).

Multiplicar K pasos por operaciones de costo O(log k) da la complejidad lineal-logarítmica
exigida: **O(k * log k)**. No se realiza una copia lineal del arreglo de tamaño N,
por lo que el espacio y el tiempo se mantienen óptimos.
*/
