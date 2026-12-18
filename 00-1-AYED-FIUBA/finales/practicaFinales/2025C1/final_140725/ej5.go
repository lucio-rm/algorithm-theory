package final140725

/*
Implementar la *primitiva* Interseccion (otro *abb[K, V]) Lista[K] para el ABB que nos devuelva una lista ordenada con la intersección entre el árbol y el recibido por parámetro, *que estén ocupando el mismo lugar en el árbol.
Indicar y justificar la complejidad del algoritmo implementado.
En el ejemplo a continuación, la intersección sería [4, 10, 18, 20].


ejemplo:
		10
	   /  \
	  5   18
	 / \   \
	4  7   20

		10
	   /  \
	  7   18
	 /   /  \
	4   14  20
	 \
	  5

*/

/*
PLANTEO:
El enunciado tiene una clave vital: "que estén ocupando el mismo lugar en el árbol".
Esto nos da pie a hacer dos recorridos paralelos simultáneamente.
Como nos piden que la lista resultante esté ORDENADA, el recorrido de árboles binarios que visita los elementos de menor a mayor es el In-Order (Izquierdo, Raíz, Derecho).
Recorremos a la vez, si ambos nodos existen y la comparación da 0 (son iguales), agregamos a la lista.
*/

import TDALista "tdas/lista"

type nodoAbb[K comparable, V any] struct {
	clave     K
	dato      V
	izquierdo *nodoAbb[K, V]
	derecho   *nodoAbb[K, V]
}

type abb[K comparable, V any] struct {
	raiz     *nodoAbb[K, V]
	cantidad int
	cmp      func(K, K) int // Siempre usar el cmp del struct
}

func (arbol *abb[K, V]) Interseccion(otro *abb[K, V]) TDALista.Lista[K] {
	lista := TDALista.CrearListaEnlazada[K]()
	interseccionRec(arbol.raiz, otro.raiz, lista, arbol.cmp)
	return lista
}

// Función auxiliar recursiva
func interseccionRec[K comparable, V any](nodoA, nodoB *nodoAbb[K, V], lista TDALista.Lista[K], cmp func(K, K) int) {
	// Si en "el mismo lugar" no hay nodo en alguno de los dos árboles, cortamos rama.
	if nodoA == nil || nodoB == nil {
		return
	}

	// 1. Visitamos hijos izquierdos (menores)
	interseccionRec(nodoA.izquierdo, nodoB.izquierdo, lista, cmp)

	// 2. Comparamos la raíz actual con la función cmp (NUNCA con == en genéricos)
	if cmp(nodoA.clave, nodoB.clave) == 0 {
		lista.InsertarUltimo(nodoA.clave)
	}

	// 3. Visitamos hijos derechos (mayores)
	interseccionRec(nodoA.derecho, nodoB.derecho, lista, cmp)
}

/*
COMPLEJIDAD:
Temporal: O(min(N, M)), siendo N y M las cantidades de nodos de ambos árboles. En el peor caso (árboles idénticos en forma) recorremos todos los nodos. Las comprobaciones `cmp` y el `InsertarUltimo` de una lista enlazada son O(1).
Espacial: O(min(H1, H2)) por la profundidad de las llamadas recursivas en el call stack, donde H es la altura de los árboles. (Adicionalmente O(K) de memoria para la Lista, siendo K la cantidad de elementos en común, pero es estrictamente el output pedido).
*/
