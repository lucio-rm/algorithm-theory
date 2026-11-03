package extraEm

/*
Primitiva del Hash.

Implementar ContarRepetidos(otro Diccionario[K, V]) int que cuente cuántas claves del hash actual también están en otro.
Indicar complejidad para hash abierto y cerrado.


*/
import (
	TDADiccionario "tdas/diccionario"
	TDALista "tdas/lista"
)

// =========================================================================
//   1. IMPLEMENTACIÓN PARA HASH ABIERTO (Chaining)
// =========================================================================

type parClaveValorHA[K comparable, V any] struct {
	clave K
	valor V
}

type hashAbierto[K comparable, V any] struct {
	tabla    []TDALista.Lista[parClaveValorHA[K, V]]
	cantidad int
	tamanio  int
}

func (hash *hashAbierto[K, V]) ContarRepetidosHA(otro TDADiccionario.Diccionario[K, V]) int {
	contador := 0

	// Recorremos cada casillero físico del arreglo del Hash Abierto
	for i := 0; i < hash.tamanio; i++ {
		lista := hash.tabla[i]

		// Si el casillero no está vacío (la lista fue instanciada)
		if lista != nil {
			// Usamos el iterador interno de la lista de la cátedra
			// Recordar: La lista guarda estructuras 'parClaveValorHA', no claves sueltas
			lista.Iterar(func(par parClaveValorHA[K, V]) bool {
				if otro.Pertenece(par.clave) {
					contador++
				}
				return true // true para que el iterador de la lista siga avanzando
			})
		}
	}

	return contador
}

/*
===============================================================================
               JUSTIFICACIÓN DE LA COMPLEJIDAD (HASH ABIERTO)
===============================================================================
Definimos M como el tamaño del arreglo físico (hash.tamanio) y N como la cantidad
de elementos reales (hash.cantidad). En una tabla con factor de carga controlado,
M guarda una relación proporcional con N.

La complejidad temporal en el caso promedio es O(N). El algoritmo recorre de manera
secuencial las M posiciones del arreglo de la tabla y, para cada lista de colisión,
itera a través de sus nodos. Al finalizar los bucles, se habrán procesado exactamente
los N elementos válidos del diccionario. Por cada uno, se ejecuta 'otro.Pertenece()',
operación que toma tiempo constante O(1) en el caso promedio del TDA Diccionario.
Multiplicar N elementos por un costo individual de O(1) resulta en un orden lineal O(N).
*/

// =========================================================================
//   2. IMPLEMENTACIÓN PARA HASH CERRADO (Probing)
// =========================================================================

const (
	VACIO   = "VACIO"
	OCUPADO = "OCUPADO"
	BORRADO = "BORRADO"
)

type parClaveValorHC[K comparable, V any] struct {
	clave  K
	valor  V
	estado string
}

type hashCerrado[K comparable, V any] struct {
	tabla    []parClaveValorHC[K, V]
	cantidad int
	tamanio  int
}

func (hash *hashCerrado[K, V]) ContarRepetidosHC(otro TDADiccionario.Diccionario[K, V]) int {
	contador := 0

	// Recorremos indexadamente la tabla física del hash cerrado hasta su capacidad total
	for i := 0; i < hash.tamanio; i++ {
		// FILTRO OBLIGATORIO: Ignoramos las celdas en estado VACIO o BORRADO
		if hash.tabla[i].estado == OCUPADO {
			// Si la clave de la celda ocupada está en el otro diccionario, sumamos
			if otro.Pertenece(hash.tabla[i].clave) {
				contador++
			}
		}
	}

	return contador
}

/*
===============================================================================
               JUSTIFICACIÓN DE LA COMPLEJIDAD (HASH CERRADO)
===============================================================================
Definimos M como el tamaño total de la tabla (hash.tamanio).

La complejidad temporal en el caso promedio y peor caso es O(M). Al no contar con
listas enlazadas de colisión, el algoritmo está obligado a evaluar secuencialmente
cada uno de los M casilleros físicos del arreglo para inspeccionar su bandera de
estado. Para las celdas que cumplen la condición de estar en estado OCUPADO, se
realiza la consulta 'otro.Pertenece()' de costo constante O(1) promedio.
Dado que bajo las invariantes de un Hash Cerrado óptimo el factor de carga nunca
supera el 70% (por lo que M es proporcional a la cantidad de elementos reales N),
asintóticamente el comportamiento del orden temporal es lineal: O(N).
*/
