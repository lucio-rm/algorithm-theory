package literalmenteP1R1

/*

Implementar una primitiva para el Hash 'AgregarTodos(otro Diccionario[K, V])' que le agregue a 'otro' todos los elementos que haya en el hash. Si hay un elemento que ya estaba en 'otro', simplemente ignorarlo (no reemplazar el dato). Implementar tanto para el hash abierto como para el hash cerrado. Si no se implementa para alguno, elejercicio no estará aprobable. Indicar y justificar la complejidad de la primitiva para ambos casos.
Desconocemos la implementación de 'otro' pero sus primitivas principales son O(1)


En el pizarrón escrito : NO USAR ITERADOR INTERNO
*/

// Asumimos las interfaces/estructuras del TDA Diccionario de la cátedra
type Diccionario[K comparable, V any] interface {
	Pertenece(clave K) bool
	Guardar(clave K, dato V)
}

// =========================================================================
//  1. IMPLEMENTACIÓN PARA HASH ABIERTO (Lista de adyacencia / Chaining)
//
// =========================================================================
type nodoHashAbierto[K comparable, V any] struct {
	clave     K
	dato      V
	siguiente *nodoHashAbierto[K, V]
}

type hashAbierto[K comparable, V any] struct {
	tabla    []*nodoHashAbierto[K, V] // Arreglo de punteros a listas enlazadas
	tamanio  int
	cantidad int
}

func (hash *hashAbierto[K, V]) AgregarTodos(otro Diccionario[K, V]) {
	// Recorremos cada casillero físico del arreglo del Hash Abierto
	for i := 0; i < hash.tamanio; i++ {
		actual := hash.tabla[i]

		// Recorremos secuencialmente la lista enlazada de colisiones de este casillero
		for actual != nil {
			// Si la clave NO pertenece al otro diccionario, la agregamos sin pisar datos
			if !otro.Pertenece(actual.clave) {
				otro.Guardar(actual.clave, actual.dato)
			}
			actual = actual.siguiente
		}
	}
}

/*
===============================================================================
               JUSTIFICACIÓN DE LA COMPLEJIDAD (HASH ABIERTO)
===============================================================================
Definimos M como el tamaño de la tabla (hash.tamanio) y N como la cantidad de
elementos reales (hash.cantidad). En una tabla bien diseñada con un factor de
carga controlado, M es proporcional a N.

La complejidad temporal en el caso promedio es O(N). El algoritmo recorre todas
las M celdas del arreglo y, para aquellas celdas con colisiones, transita sus
listas enlazadas. En total, se visitan exactamente los N elementos válidos del
hash. Por cada elemento se ejecutan 'Pertenece' y 'Guardar' sobre la estructura
'otro', las cuales toman tiempo constante O(1) en el caso promedio. Multiplicar
N elementos por costo O(1) resulta en un orden lineal O(N).
*/

// =========================================================================
//  2. IMPLEMENTACIÓN PARA HASH CERRADO (Direccionamiento Abierto / Probing)
//
// =========================================================================
const (
	VACIO   = "VACIO"
	OCUPADO = "OCUPADO"
	BORRADO = "BORRADO"
)

type celdaHashCerrado[K comparable, V any] struct {
	clave  K
	dato   V
	estado string
}

type hashCerrado[K comparable, V any] struct {
	tabla    []celdaHashCerrado[K, V]
	tamanio  int
	cantidad int
}

func (hash *hashCerrado[K, V]) AgregarTodos(otro Diccionario[K, V]) {
	// Recorremos linealmente el arreglo físico de la tabla del Hash Cerrado
	for i := 0; i < hash.tamanio; i++ {
		// FILTRO CRUCIAL: Evaluamos solo los casilleros que tengan datos reales activos
		if hash.tabla[i].estado == OCUPADO {
			if !otro.Pertenece(hash.tabla[i].clave) {
				otro.Guardar(hash.tabla[i].clave, hash.tabla[i].dato)
			}
		}
	}
}

/*
===============================================================================
               JUSTIFICACIÓN DE LA COMPLEJIDAD (HASH CERRADO)
===============================================================================
Definimos M como el tamaño total de la tabla (hash.tamanio).

La complejidad temporal en el caso promedio y peor caso es O(M). Al no poseer
listas enlazadas, el algoritmo realiza obligatoriamente una iteración completa
sobre las M posiciones físicas de la tabla para chequear sus banderas de estado.
Para los casilleros en estado OCUPADO, realiza operaciones 'Pertenece' y 'Guardar'
de costo O(1) promedio sobre el diccionario de destino. Como en un Hash Cerrado
óptimo el factor de carga nunca supera el 70%, el tamaño M guarda una proporción
directa con la cantidad de elementos reales N (M ≈ N), por lo que asintóticamente
el comportamiento del algoritmo se clasifica como lineal O(N).
*/
